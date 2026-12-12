"""Sums the guides need that offers.duckdb does not hold, over the parquet index (needs duckdb + numpy, about 1 GB per
worker):

  syn    per reward-screen stratum: offers / Heart wins / takes of card X, split by what the run already HELD (Y = a card,
         relic or potion; potions from index/potions_held, scripts/sts_data/index_potions.py). The offer of X is random whatever the run holds, so 'X among holders of Y' is still a random comparison.
  boss   per act boss: HP lost and deaths in that boss fight, for runs offered X earlier vs offered something else
         (which boss a run meets is random too)
  events per event: cards it added, removed, transformed or upgraded, and how often the run held the card at the time
  picks  how often each card was upgraded at a campfire / removed in a shop, and runs that ever had it

    python extract.py --index index --db offers/offers.duckdb --out work --parts 0 500 --workers 2
Each group of 20 parts writes work/cNNN.pkl; card_guides.py adds them up. Finished chunks are skipped on a rerun.
"""
from __future__ import annotations

import argparse
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import duckdb
import numpy as np

BASE = r"regexp_replace({}, '\+[0-9]*$', '')"
CHUNK, BATCH = 20, 2  # parts per output file, parts read at once (memory)
ACT4 = ("Shield and Spear", "The Heart")


def vocab(db: str, index: str) -> tuple[list[str], list[str], list[str]]:
    """(cards offered as rewards, relics, potions)."""
    con = duckdb.connect(db, read_only=True)
    cards = [r[0] for r in con.execute("""SELECT item FROM offer_totals WHERE source = 'reward' AND kind = 'card'
        AND room IN ('MONSTER', 'ELITE', 'BOSS') GROUP BY item HAVING sum(offers) >= 3000 ORDER BY item""").fetchall()]
    con.close()
    files = ",".join(f"'{index}/relics/p{p:02d}.parquet'" for p in range(5))
    relics = [r[0] for r in duckdb.connect().execute(f"SELECT DISTINCT relic FROM read_parquet([{files}]) ORDER BY 1").fetchall()]
    files = ",".join(f"'{index}/potions_held/p{p:02d}.parquet'" for p in range(5))
    potions = [r[0] for r in duckdb.connect().execute(f"""SELECT DISTINCT potion FROM (SELECT unnest(potions) AS potion
        FROM read_parquet([{files}])) WHERE potion IS NOT NULL ORDER BY 1""").fetchall()]
    return cards, relics, potions


def add(tot: dict, key, **vals) -> None:
    t = tot.get(key)
    if t is None:
        tot[key] = {k: np.array(v, dtype=np.float32) for k, v in vals.items()}
    else:
        for k, v in vals.items():
            t[k] += v


def chunk(job: tuple) -> int:
    index, out, c, parts, cards, relics, potions = job
    done = Path(out) / f"c{c:03d}.pkl"
    if done.exists():
        return c
    syn: dict = {}
    boss: dict = {}
    rows: dict = {k: {} for k in ("did", "trans", "held", "visits", "picks", "had")}
    for i in range(0, len(parts), BATCH):
        batch(index, out, c, parts[i:i + BATCH], cards, relics, potions, syn, boss, rows)
    with open(f"{done}.tmp", "wb") as fh:
        pickle.dump(dict(cards=cards, relics=relics, potions=potions, syn=syn, boss=boss,
                         **{k: [(*key, *v) for key, v in d.items()] for k, d in rows.items()}), fh, protocol=4)
    os.replace(f"{done}.tmp", done)
    return c


def tally(d: dict, found: list, keys: int) -> None:
    """Adds query rows (keys..., counts...) into d."""
    for r in found:
        k = r[:keys]
        v = [x or 0 for x in r[keys:]]
        d[k] = [a + b for a, b in zip(d[k], v)] if k in d else v


def batch(index, out, c, parts, cards, relics, potions, syn: dict, boss: dict, rows: dict) -> None:
    con = duckdb.connect()
    con.execute("SET threads TO 2")
    con.execute("SET memory_limit = '900MB'")
    con.execute(f"SET temp_directory = '{out}/tmp{c}'")
    files = lambda t: "[" + ",".join(f"'{index}/{t}/p{p:02d}.parquet'" for p in parts) + "]"
    for t in ("games", "card_rewards", "deck_changes", "relics", "fights", "events", "card_selects", "potions_held"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet({files(t)})")
    con.execute("CREATE TEMP TABLE v (y INTEGER, item VARCHAR, kind VARCHAR)")
    names = [(y, n, k) for y, (n, k) in enumerate([(n, "card") for n in cards] + [(n, "relic") for n in relics]
                                                  + [(n, "potion") for n in potions])]
    con.executemany("INSERT INTO v VALUES (?, ?, ?)", names)
    NX, NY = len(cards), len(names)

    # ---- reward screens ----
    con.execute("""CREATE TEMP TABLE sc AS SELECT row_number() OVER () - 1 AS sid, r.gid, r.floor, r.act, r.room, r.choice,
        r.offered, len(r.offered) AS n_offered, g.heart_killed::INT AS win
        FROM card_rewards r JOIN games g USING (gid) WHERE r.room IN ('MONSTER', 'ELITE', 'BOSS')""")
    S = con.execute("""SELECT gid, floor, act, win, CASE room WHEN 'MONSTER' THEN 0 WHEN 'ELITE' THEN 1 ELSE 2 END AS room,
        least(greatest(n_offered, 2), 4) AS nb FROM sc ORDER BY sid""").fetchnumpy()
    n = len(S["gid"])
    S = {k: np.asarray(v, dtype=np.int64) for k, v in S.items()}
    f = con.execute(f"""SELECT sid, v.y AS x, bool_or(raw <> card) AS up, bool_or(card = {BASE.format("choice")}) AS taken
        FROM (SELECT sid, choice, raw, {BASE.format("raw")} AS card FROM (SELECT sid, choice, unnest(offered) AS raw FROM sc))
        JOIN v ON v.item = card AND v.kind = 'card' GROUP BY sid, v.y ORDER BY sid""").fetchnumpy()
    of_sid, of_x = np.asarray(f["sid"], np.int64), np.asarray(f["x"], np.int64)
    of_up, of_take = np.asarray(f["up"], bool), np.asarray(f["taken"], bool)
    # held before this screen: cards gained up to this floor (a floor's own reward lands on the next), relics from earlier,
    # potions in the slots when the floor's first card reward screen was up
    h = con.execute(f"""SELECT sc.sid, v.y FROM sc
        JOIN (SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta FROM deck_changes GROUP BY ALL) d
          ON d.gid = sc.gid AND d.floor <= sc.floor
        JOIN v ON v.item = d.item AND v.kind = 'card' GROUP BY sc.sid, v.y HAVING sum(d.delta) > 0
        UNION ALL
        SELECT sc.sid, v.y FROM sc JOIN relics r ON r.gid = sc.gid AND r.first_floor < sc.floor
        JOIN v ON v.item = r.relic AND v.kind = 'relic'
        UNION ALL
        SELECT sc.sid, v.y FROM sc JOIN (SELECT gid, floor, unnest(potions) AS potion FROM potions_held
            WHERE screen = 'reward') p ON p.gid = sc.gid AND p.floor = sc.floor
        JOIN v ON v.item = p.potion AND v.kind = 'potion'""").fetchnumpy()
    H = np.zeros((n, NY), dtype=np.float32)
    H[np.asarray(h["sid"], np.int64), np.asarray(h["y"], np.int64)] = 1
    del h

    key = ((((S["act"] * 4 + S["room"]) * 16 + S["floor"] // 8) * 8 + S["nb"]) * 2 + S["gid"] % 2)
    pos = np.empty(n, np.int64)
    for k in np.unique(key):
        sel = np.nonzero(key == k)[0]
        pos.fill(-1)
        pos[sel] = np.arange(len(sel))
        m = pos[of_sid] >= 0
        row, x = pos[of_sid[m]], of_x[m]
        X = np.zeros((len(sel), NX), np.float32)
        X[row, x] = 1
        T = np.zeros_like(X)
        T[row[of_take[m]], x[of_take[m]]] = 1
        U = np.zeros_like(X)
        U[row[of_up[m]], x[of_up[m]]] = 1
        Hs = H[sel]
        y = S["win"][sel].astype(np.float32)
        i = sel[0]
        sk = (int(S["act"][i]), int(S["room"][i]), int(S["floor"][i] // 8), int(S["nb"][i]), int(S["gid"][i] % 2))
        add(syn, sk, n=len(sel), s=y.sum(dtype=np.float64), nh=Hs.sum(0, dtype=np.float64), sh=y @ Hs,
            nx=X.sum(0, dtype=np.float64), sx=y @ X, tx=T.sum(0, dtype=np.float64),
            nxh=X.T @ Hs, sxh=(X * y[:, None]).T @ Hs, txh=T.T @ Hs,
            nu=U.sum(0, dtype=np.float64), su=y @ U, tu=(T * U).sum(0, dtype=np.float64))
    del H

    # ---- act bosses: HP lost in the fight (death = all of it) against what the run had been offered before ----
    con.execute(f"""CREATE TEMP TABLE bf AS SELECT f.gid, f.floor, f.encounter, CASE WHEN f.encounter IN {ACT4} THEN 4 ELSE f.act END AS act,
        CASE WHEN f.died THEN f.hp_in ELSE f.hp_in - coalesce(f.hp_after, g.hp) END AS lost, f.died::INT AS died
        FROM fights f JOIN games g USING (gid) WHERE f.room = 'BOSS' OR f.encounter IN {ACT4}""")
    for (act, enc) in con.execute("SELECT DISTINCT act, encounter FROM bf ORDER BY 1, 2").fetchall():
        acts = "s.act <= 3" if act == 4 else f"s.act = {act}"
        r = con.execute(f"""SELECT s.sid, b.lost, b.died FROM sc s JOIN bf b ON b.gid = s.gid AND b.encounter = ?
            AND b.floor > s.floor WHERE {acts} ORDER BY s.sid""", [enc]).fetchnumpy()
        sid = np.asarray(r["sid"], np.int64)
        lost, died = np.asarray(r["lost"], np.float64), np.asarray(r["died"], np.float64)
        skey = (S["act"][sid] * 4 + S["room"][sid]) * 16 + S["floor"][sid] // 8
        for k in np.unique(skey):
            sel = np.nonzero(skey == k)[0]
            pos.fill(-1)
            pos[sid[sel]] = np.arange(len(sel))
            m = pos[of_sid] >= 0
            row, x = pos[of_sid[m]], of_x[m]
            nx = np.bincount(x, minlength=NX)
            yl, yd = lost[sel], died[sel]
            add(boss, (int(act), enc, int(k)), n=len(sel), s=yl.sum(), q=(yl * yl).sum(), d=yd.sum(), nx=nx,
                sx=np.bincount(x, yl[row], NX), dx=np.bincount(x, yd[row], NX),
                tx=np.bincount(x, of_take[m].astype(np.float64), NX))

    # ---- events: what each one did to each card (changes made on floor F are seen on floor F+1) ----
    con.execute("CREATE TEMP TABLE ev AS SELECT DISTINCT gid, floor, event FROM events")
    con.execute(f"""CREATE TEMP TABLE dk AS SELECT gid, floor, {BASE.format("card")} AS item, sum(delta) AS net,
        sum(delta) FILTER (card <> {BASE.format("card")}) AS plus FROM deck_changes GROUP BY ALL""")
    # (the ordinary card reward after an event's fight is not the event giving a card: taken off the gains)
    con.execute(f"""CREATE TEMP TABLE won AS SELECT r.gid, r.floor, {BASE.format("r.choice")} AS item, count(*) AS n
        FROM card_rewards r JOIN (SELECT DISTINCT gid, floor FROM fights) f ON f.gid = r.gid AND f.floor = r.floor GROUP BY ALL""")
    did = con.execute("""SELECT ev.event, d.item,
          sum(greatest(d.net - coalesce(w.n, 0), 0))::BIGINT AS gained, sum(greatest(-d.net, 0))::BIGINT AS lost,
          count(*) FILTER (d.net = 0 AND d.plus > 0) AS upgraded
        FROM ev JOIN dk d ON d.gid = ev.gid AND d.floor = ev.floor + 1
        LEFT JOIN won w ON w.gid = ev.gid AND w.floor = ev.floor AND w.item = d.item GROUP BY ALL""").fetchall()
    trans = con.execute(f"""SELECT ev.event, {BASE.format("c.card")} AS item, count(*) FROM ev
        JOIN card_selects c ON c.gid = ev.gid AND c.floor = ev.floor AND c.source IN ('EVENT', 'NEOW')
          AND (c.purpose = 'TRANSFORM' OR (ev.event = 'Augmenter' AND c.purpose = 'CHOOSE'))  -- (its transform grid)
        GROUP BY ALL""").fetchall()
    held = con.execute("""SELECT event, item, count(*) FROM (
          SELECT ev.gid, ev.floor, ev.event, d.item FROM ev JOIN dk d ON d.gid = ev.gid AND d.floor <= ev.floor
          GROUP BY ALL HAVING sum(d.net) > 0) GROUP BY ALL""").fetchall()
    visits = con.execute("SELECT event, count(*) FROM ev GROUP BY 1").fetchall()

    # ---- campfire upgrades, shop removals, runs that ever had the card ----
    picks = con.execute(f"""SELECT source, purpose, {BASE.format("card")} AS item, count(*) FROM card_selects
        WHERE (source = 'CAMPFIRE' AND purpose = 'UPGRADE') OR (source = 'SHOP' AND purpose = 'REMOVE') GROUP BY ALL""").fetchall()
    had = con.execute("SELECT item, count(*) FROM (SELECT DISTINCT gid, item FROM dk WHERE net > 0) GROUP BY 1").fetchall()

    for name, found, keys in (("did", did, 2), ("trans", trans, 2), ("held", held, 2), ("visits", visits, 1),
                              ("picks", picks, 3), ("had", had, 1)):
        tally(rows[name], found, keys)
    con.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--index", default="index")
    ap.add_argument("--db", default="offers/offers.duckdb")
    ap.add_argument("--out", default="work")
    ap.add_argument("--parts", nargs=2, type=int, default=[0, 500])
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    Path(a.out).mkdir(parents=True, exist_ok=True)
    cards, relics, potions = vocab(a.db, a.index)
    parts = list(range(*a.parts))
    jobs = [(a.index, a.out, parts[i] // CHUNK, parts[i:i + CHUNK], cards, relics, potions) for i in range(0, len(parts), CHUNK)]
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, c in enumerate(pool.map(chunk, jobs), 1):
            print(f"{i}/{len(jobs)} chunks ({time.time() - t0:.0f} s)", flush=True)
