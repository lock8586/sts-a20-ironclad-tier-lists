"""Sums the relic guides need that offers.duckdb does not hold (needs duckdb + numpy, about 1 GB per worker).

Relics never repeat, so every split here compares screens that OFFERED relic X with screens of the same source where X was
STILL POSSIBLE (not yet seen by the run) and was not offered:

  syn    per stratum (source, rarity pool, act, room, relics seen from that pool, shop gold): screens / Heart wins / takes
         of X, split by what the run already HELD (a card or relic)
  boss   per act boss: HP lost and deaths in that fight after such a screen
  events per event: relics it gave and took away
  shop   shop-only relics where the run could afford them (the "Situational" row, as in shop_relics.py)

    python relic_extract.py --index index --offers offers/offers --db offers/offers.duckdb --out work --parts 0 500
--offers is the folder of per-part files from `build_offers.py build`. Each group of 20 parts writes work/rNNN.pkl;
relic_guides.py adds them up. Finished chunks are skipped on a rerun.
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
CHUNK = 20  # parts per output file
ACT4 = ("Shield and Spear", "The Heart")
SOURCES = ("boss", "drop", "shop")
SEEN_CAP = 15


def vocab(db: str, index: str) -> dict:
    """cards offered as rewards, every relic, and each offered relic's rarity pool (from the merged offer tables)."""
    con = duckdb.connect(db, read_only=True)
    cards = [r[0] for r in con.execute("""SELECT item FROM offer_totals WHERE source = 'reward' AND kind = 'card'
        AND room IN ('MONSTER', 'ELITE', 'BOSS') GROUP BY item HAVING sum(offers) >= 3000 ORDER BY item""").fetchall()]
    # (a part with few sales can put a relic in another pool; the commonest answer wins)
    tier = dict(con.execute("""SELECT item, arg_max(tier, n) FROM (
        SELECT item, tier, sum(offers) AS n FROM relic_offers GROUP BY ALL) GROUP BY item""").fetchall())
    con.close()
    files = ",".join(f"'{index}/relics/p{p:02d}.parquet'" for p in range(10))
    held = [r[0] for r in duckdb.connect().execute(f"SELECT DISTINCT relic FROM read_parquet([{files}])").fetchall()]
    return dict(cards=cards, relics=sorted(set(held) | set(tier)), tier=tier)


def add(tot: dict, key, **vals) -> None:
    t = tot.get(key)
    if t is None:
        tot[key] = {k: np.array(v, dtype=np.float64 if np.ndim(v) < 2 else np.float32) for k, v in vals.items()}
    else:
        for k, v in vals.items():
            t[k] += v


def tally(d: dict, found: list, keys: int) -> None:
    """Adds query rows (keys..., counts...) into d."""
    for r in found:
        k = r[:keys]
        v = [x or 0 for x in r[keys:]]
        d[k] = [a + b for a, b in zip(d[k], v)] if k in d else v


def chunk(job: tuple) -> int:
    index, offers, out, c, parts, V = job
    done = Path(out) / f"r{c:03d}.pkl"
    if done.exists():
        return c
    tot = dict(syn={}, boss={}, **{k: {} for k in ("gave", "took", "held", "visits", "had", "shop")})
    for p in parts:
        part(index, offers, p, V, tot)
    with open(f"{done}.tmp", "wb") as fh:
        rows = {k: [(*key, *v) for key, v in tot[k].items()] for k in ("gave", "took", "held", "visits", "had", "shop")}
        pickle.dump(dict(V, syn=tot["syn"], boss=tot["boss"], chunk=c, **rows), fh, protocol=4)
    os.replace(f"{done}.tmp", done)
    return c


def part(index: str, offers: str, p: int, V: dict, tot: dict) -> None:
    con = duckdb.connect()
    con.execute("SET threads TO 1")
    con.execute("SET memory_limit = '900MB'")
    name = f"p{p:02d}"
    for t in ("games", "relics", "fights", "events", "deck_changes", "shop_items"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/{name}.parquet')")
    con.execute("CREATE TEMP TABLE v (y INTEGER, item VARCHAR, relic BOOLEAN)")
    cards, relics = V["cards"], V["relics"]
    NC, NR = len(cards), len(relics)
    con.executemany("INSERT INTO v VALUES (?, ?, ?)", [(i, n, False) for i, n in enumerate(cards)]
                    + [(NC + i, n, True) for i, n in enumerate(relics)])
    NY = NC + NR

    # ---- relic screens: a drop is one screen; a boss screen / shop shelf is one per game and floor ----
    con.execute(f"""CREATE TEMP TABLE o AS SELECT row_number() OVER () AS oid, * FROM read_parquet('{offers}/{name}.parquet')
        WHERE kind = 'relic'""")
    con.execute("""CREATE TEMP TABLE sc AS SELECT row_number() OVER (ORDER BY source, gid, floor, oid) - 1 AS sid, * FROM (
        SELECT oid, source, gid, floor, act, room, gold, win FROM o WHERE source = 'drop'
        UNION ALL SELECT DISTINCT NULL, source, gid, floor, act, room, gold, win FROM o WHERE source <> 'drop')""")
    S = con.execute("""SELECT source, gid, floor, act, win::INT AS win, coalesce(room, '') AS room,
        coalesce(gold, 0) AS gold FROM sc ORDER BY sid""").fetchnumpy()
    n = len(S["gid"])
    src = np.asarray(S["source"]).astype(str)
    act = np.asarray(S["act"], np.int64)
    room = (np.asarray(S["room"]).astype(str) == "ELITE").astype(np.int64)
    gold = np.minimum(np.asarray(S["gold"], np.int64) // 150, 2)
    win = np.asarray(S["win"], np.float32)
    f = con.execute("""SELECT sc.sid, v.y, o.taken FROM o JOIN sc ON sc.source = o.source AND sc.gid = o.gid
        AND sc.floor = o.floor AND (o.source <> 'drop' OR sc.oid = o.oid) JOIN v ON v.item = o.item AND v.relic""").fetchnumpy()
    of_sid, of_x = np.asarray(f["sid"], np.int64), np.asarray(f["y"], np.int64) - NC
    of_take = np.asarray(f["taken"], bool)
    # seen before this screen (offered anywhere or held): it can not be offered again
    f = con.execute("""SELECT sc.sid, v.y FROM sc JOIN (SELECT gid, item, min(floor) AS floor FROM (
          SELECT gid, item, floor FROM o UNION ALL SELECT gid, relic, first_floor FROM relics) GROUP BY ALL) s
          ON s.gid = sc.gid AND s.floor < sc.floor JOIN v ON v.item = s.item AND v.relic""").fetchnumpy()
    seen_sid, seen_x = np.asarray(f["sid"], np.int64), np.asarray(f["y"], np.int64) - NC
    # held before this screen
    h = con.execute(f"""SELECT sc.sid, v.y FROM sc
        JOIN (SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta FROM deck_changes GROUP BY ALL) d
          ON d.gid = sc.gid AND d.floor <= sc.floor
        JOIN v ON v.item = d.item AND NOT v.relic GROUP BY sc.sid, v.y HAVING sum(d.delta) > 0
        UNION ALL
        SELECT sc.sid, v.y FROM sc JOIN relics r ON r.gid = sc.gid AND r.first_floor < sc.floor
        JOIN v ON v.item = r.relic AND v.relic""").fetchnumpy()
    H = np.zeros((n, NY), dtype=np.float32)
    H[np.asarray(h["sid"], np.int64), np.asarray(h["y"], np.int64)] = 1
    del h

    pools = {t: np.array([i for i, r in enumerate(relics) if V["tier"].get(r) == t]) for t in sorted(set(V["tier"].values()))}
    pos = np.empty(n, np.int64)
    seen_in = {}  # pool -> relics of that pool seen before each screen
    for t, ids in pools.items():
        seen_in[t] = np.minimum(np.bincount(seen_sid[np.isin(seen_x, ids)], minlength=n), SEEN_CAP)

    of_src, seen_src = src[of_sid], src[seen_sid]

    def matrices(source: str, ids: np.ndarray):
        """(the source's screens, then offered, taken, possible: those screens x the relics of a pool)."""
        rows = np.nonzero(src == source)[0]
        col = np.full(NR, -1)
        col[ids] = np.arange(len(ids))
        pos.fill(-1)
        pos[rows] = np.arange(len(rows))
        O = np.zeros((len(rows), len(ids)), np.float32)
        T, P = np.zeros_like(O), np.ones_like(O)
        m = (of_src == source) & (col[of_x] >= 0)
        O[pos[of_sid[m]], col[of_x[m]]] = 1
        T[pos[of_sid[m & of_take]], col[of_x[m & of_take]]] = 1
        m = (seen_src == source) & (col[seen_x] >= 0)
        P[pos[seen_sid[m]], col[seen_x[m]]] = 0
        P = np.maximum(P, O)  # (seen earlier on the same floor's shelf still counts as offered here)
        return rows, O, T, P

    def offered_from(source: str, ids: np.ndarray) -> bool:
        return bool(np.isin(of_x[of_src == source], ids).any())

    for source in SOURCES:
        for t, ids in pools.items():
            if not offered_from(source, ids):
                continue
            rows, Oa, Ta, Pa = matrices(source, ids)
            g = gold[rows] if source == "shop" else np.zeros(len(rows), np.int64)
            key = ((act[rows] * 2 + room[rows]) * 4 + g) * 32 + seen_in[t][rows]
            for k in np.unique(key):
                at = np.nonzero(key == k)[0]
                O, T, P = Oa[at], Ta[at], Pa[at]
                Hs, y = H[rows[at]], win[rows[at]]
                add(tot["syn"], (source, t, int(k)),
                    n=P.sum(0, dtype=np.float64), s=y @ P, o=O.sum(0, dtype=np.float64), so=y @ O,
                    t=T.sum(0, dtype=np.float64),
                    nh=P.T @ Hs, sh=(P * y[:, None]).T @ Hs, oh=O.T @ Hs, soh=(O * y[:, None]).T @ Hs, th=T.T @ Hs)
    del H

    # ---- act bosses: every later boss fight of the run, after each relic screen ----
    con.execute(f"""CREATE TEMP TABLE bf AS SELECT f.gid, f.floor, f.encounter,
        CASE WHEN f.encounter IN {ACT4} THEN 4 ELSE f.act END AS act,
        CASE WHEN f.died THEN f.hp_in ELSE f.hp_in - coalesce(f.hp_after, g.hp) END AS lost, f.died::INT AS died
        FROM fights f JOIN games g USING (gid) WHERE f.room = 'BOSS' OR f.encounter IN {ACT4}""")
    fights = []
    for (fight_act, enc) in con.execute("SELECT DISTINCT act, encounter FROM bf ORDER BY 1, 2").fetchall():
        r = con.execute("""SELECT sc.sid, b.lost, b.died FROM sc JOIN bf b ON b.gid = sc.gid AND b.encounter = ?
            AND b.floor > sc.floor ORDER BY sc.sid""", [enc]).fetchnumpy()
        fights.append((int(fight_act), enc, np.asarray(r["sid"], np.int64), np.asarray(r["lost"], np.float64),
                       np.asarray(r["died"], np.float64)))
    for source in SOURCES:
        for t, ids in pools.items():
            if not offered_from(source, ids):
                continue
            rows, Oa, Ta, Pa = matrices(source, ids)
            row_of = np.full(n, -1)
            row_of[rows] = np.arange(len(rows))
            for fight_act, enc, sid, lost, died in fights:
                m = src[sid] == source
                sids, yl, yd = sid[m], lost[m], died[m]
                key = act[sids] * 32 + seen_in[t][sids]
                for k in np.unique(key):
                    at = np.nonzero(key == k)[0]
                    j = row_of[sids[at]]
                    O, T, P = Oa[j], Ta[j], Pa[j]
                    add(tot["boss"], (source, t, fight_act, enc, int(k)),
                        n=P.sum(0, dtype=np.float64), s=yl[at] @ P, q=(yl[at] ** 2) @ P, d=yd[at] @ P,
                        o=O.sum(0, dtype=np.float64), so=yl[at] @ O, do=yd[at] @ O, t=T.sum(0, dtype=np.float64))

    # ---- events: relics gained (held from the next floor) and lost (last held on the event's floor, run went on) ----
    con.execute("CREATE TEMP TABLE ev AS SELECT DISTINCT gid, floor, event FROM events")
    gave = con.execute("""SELECT ev.event, r.relic, count(*) FROM ev JOIN relics r ON r.gid = ev.gid
        AND (r.first_floor = ev.floor + 1 OR (ev.event = 'Neow' AND r.first_floor <= 1))
        WHERE r.relic <> 'Burning Blood' GROUP BY ALL""").fetchall()
    took = con.execute("""SELECT ev.event, r.relic, count(*) FROM ev JOIN relics r ON r.gid = ev.gid
        AND r.last_floor = ev.floor JOIN games g ON g.gid = ev.gid WHERE g.floor > r.last_floor + 1 GROUP BY ALL""").fetchall()
    held = con.execute("""SELECT ev.event, r.relic, count(*) FROM ev JOIN relics r ON r.gid = ev.gid
        AND r.first_floor <= ev.floor AND r.last_floor >= ev.floor GROUP BY ALL""").fetchall()
    visits = con.execute("SELECT event, count(*) FROM ev GROUP BY 1").fetchall()
    had = con.execute("SELECT relic, count(*) FROM relics GROUP BY 1").fetchall()

    # ---- shop-only relics in shops where the run could afford them (shop_relics.py, as counts that add up) ----
    only = [r for r, t in V["tier"].items() if t == "shop"]
    con.execute("CREATE TEMP TABLE only_ (item VARCHAR)")
    con.executemany("INSERT INTO only_ VALUES (?)", [(x,) for x in only])
    con.execute("""CREATE TEMP TABLE ssc AS SELECT s.*, g.heart_killed::INT AS y,
          row_number() OVER (PARTITION BY s.gid ORDER BY s.floor) - 1 AS k
        FROM (SELECT gid, floor, act, item, bought, affordable, least(gold_on_entry // 50, 12) AS gb FROM shop_items
              WHERE item_type = 'relic' AND item IN (SELECT item FROM only_)) s JOIN games g USING (gid)""")
    shop = con.execute("""WITH had AS (SELECT gid, item, min(floor) AS f FROM ssc GROUP BY ALL),
          t AS (SELECT o.item, c.act, c.floor, c.gb, c.k, c.y, c.item = o.item AS isx, c.bought
                FROM only_ o CROSS JOIN ssc c LEFT JOIN had ON had.gid = c.gid AND had.item = o.item
                WHERE (had.f IS NULL OR c.floor <= had.f) AND c.affordable)
        SELECT item, act, floor, gb, k, count(*) FILTER (isx), sum(y) FILTER (isx), count(*) FILTER (NOT isx),
               sum(y) FILTER (NOT isx), count(*) FILTER (isx AND bought) FROM t GROUP BY ALL""").fetchall()
    # (offers, bought: every shelf, affordable or not)
    for name_, found, keys in (("gave", gave, 2), ("took", took, 2), ("held", held, 2), ("visits", visits, 1),
                               ("had", had, 1), ("shop", shop, 5)):
        tally(tot[name_], found, keys)
    con.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--index", default="index")
    ap.add_argument("--offers", default="offers/offers")
    ap.add_argument("--db", default="offers/offers.duckdb")
    ap.add_argument("--out", default="work")
    ap.add_argument("--parts", nargs=2, type=int, default=[0, 500])
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    Path(a.out).mkdir(parents=True, exist_ok=True)
    V = vocab(a.db, a.index)
    parts = list(range(*a.parts))
    jobs = [(a.index, a.offers, a.out, parts[i] // CHUNK, parts[i:i + CHUNK], V) for i in range(0, len(parts), CHUNK)]
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, c in enumerate(pool.map(chunk, jobs), 1):
            print(f"{i}/{len(jobs)} chunks ({time.time() - t0:.0f} s)", flush=True)
