"""Sums the potion guides need (needs duckdb + numpy, under 1 GB per worker).

Which potion a fight drops is random, so every comparison is "the drop was X" against "the drop was another potion",
matched on act, kind of fight and whether a potion slot was free:

  syn     drops / Heart wins of X, split by what the run HELD (a card, a relic, a potion in a slot)
  drank   boss fights in which a potion was drunk: HP lost and deaths, by boss, starting HP, number drunk and potion
  got     potions given, by where from          events  potions given on an event's floor, and visits
  shop    potion shelves: act, gold, affordable, bought
  uses    every potion drunk or thrown away: act, fight, turn, HP
  carried fights entered with the potion in a slot, and in how many of them it was drunk

    python potion_extract.py --index index --db offers/offers.duckdb --out work --workers 2
Each group of 20 parts writes work/pNNN.pkl; potion_guides.py adds them up. Finished chunks are skipped on a rerun.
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

from relic_extract import BASE, CHUNK, add, tally, vocab

ROOMS = ("MONSTER", "ELITE", "BOSS", "EVENT")
ACT4 = ("Shield and Spear", "The Heart")
COUNTED = ("got", "visits", "events", "shop", "uses", "carried", "drank")


def potion_names(index: str) -> list[str]:
    files = ",".join(f"'{index}/potion_drops/p{p:02d}.parquet'" for p in range(5))
    return [r[0] for r in duckdb.connect().execute(f"SELECT DISTINCT potion FROM read_parquet([{files}]) ORDER BY 1").fetchall()]


def chunk(job: tuple) -> int:
    index, out, c, parts, V = job
    done = Path(out) / f"p{c:03d}.pkl"
    if done.exists():
        return c
    tot = dict(syn={}, **{k: {} for k in COUNTED})
    for p in parts:
        part(index, p, V, tot)
    with open(f"{done}.tmp", "wb") as fh:
        rows = {k: [(*key, *v) for key, v in tot[k].items()] for k in COUNTED}
        pickle.dump(dict(V, syn=tot["syn"], chunk=c, **rows), fh, protocol=4)
    os.replace(f"{done}.tmp", done)
    return c


def part(index: str, p: int, V: dict, tot: dict) -> None:
    con = duckdb.connect()
    con.execute("SET threads TO 1")
    con.execute("SET memory_limit = '900MB'")
    name = f"p{p:02d}"
    for t in ("games", "relics", "fights", "events", "deck_changes", "shop_items", "potion_drops", "potions_held",
              "potion_use_detail"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/{name}.parquet')")
    cards, relics, potions = V["cards"], V["relics"], V["potions"]
    NC, NR, NP = len(cards), len(relics), len(potions)
    NY = NC + NR + NP
    con.execute("CREATE TEMP TABLE v (y INTEGER, item VARCHAR, kind VARCHAR)")
    con.executemany("INSERT INTO v VALUES (?, ?, ?)", [(i, n, "card") for i, n in enumerate(cards)]
                    + [(NC + i, n, "relic") for i, n in enumerate(relics)]
                    + [(NC + NR + i, n, "potion") for i, n in enumerate(potions)])

    # ---- the random drops: one row per potion a fight's reward screen gave ----
    con.execute(f"""CREATE TEMP TABLE d AS SELECT row_number() OVER (ORDER BY d.gid, d.floor, d.potion) - 1 AS sid, d.gid,
        d.floor, d.act, d.room, d.potion, d.taken, d.potions, (len(d.potions) > len(list_filter(d.potions, lambda x: x IS NOT NULL)))
        AS free, g.heart_killed::INT AS win FROM potion_drops d JOIN games g USING (gid)
        WHERE d.fid IS NOT NULL AND d.room IN {ROOMS}""")
    S = con.execute(f"""SELECT act, list_position({list(ROOMS)}, room) - 1 AS room, free::INT AS free, win,
        taken::INT AS taken, v.y - {NC + NR} AS x FROM d JOIN v ON v.item = d.potion AND v.kind = 'potion' ORDER BY sid""").fetchnumpy()
    n = len(S["x"])
    act, room, free, x = (np.asarray(S[k], np.int64) for k in ("act", "room", "free", "x"))
    win, taken = np.asarray(S["win"], np.float32), np.asarray(S["taken"], np.float32)
    key = (act * 4 + room) * 2 + free
    h = con.execute(f"""SELECT d.sid, v.y FROM d
        JOIN (SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta FROM deck_changes GROUP BY ALL) c
          ON c.gid = d.gid AND c.floor <= d.floor
        JOIN v ON v.item = c.item AND v.kind = 'card' GROUP BY d.sid, v.y HAVING sum(c.delta) > 0
        UNION ALL
        SELECT d.sid, v.y FROM d JOIN relics r ON r.gid = d.gid AND r.first_floor < d.floor
        JOIN v ON v.item = r.relic AND v.kind = 'relic'
        UNION ALL
        SELECT DISTINCT d.sid, v.y FROM (SELECT sid, unnest(potions) AS potion FROM d) d
        JOIN v ON v.item = d.potion AND v.kind = 'potion'""").fetchnumpy()
    H = np.zeros((n, NY), dtype=np.float32)
    H[np.asarray(h["sid"], np.int64), np.asarray(h["y"], np.int64)] = 1
    del h
    for k in np.unique(key):
        at = np.nonzero(key == k)[0]
        O = np.zeros((len(at), NP), np.float32)
        O[np.arange(len(at)), x[at]] = 1
        Hs, y = H[at], win[at]
        add(tot["syn"], (int(k),), n=len(at), s=float(y.sum()), o=O.sum(0, dtype=np.float64), so=y @ O, t=taken[at] @ O,
            nh=Hs.sum(0, dtype=np.float64), sh=y @ Hs, oh=O.T @ Hs, soh=(O * y[:, None]).T @ Hs)
    del H

    # ---- plain counts ----
    got = con.execute("""SELECT potion, CASE WHEN fid IS NOT NULL THEN 'fight' WHEN room = 'NONE' THEN 'neow'
        WHEN room = 'SHOP' THEN 'cauldron' ELSE 'event' END, count(*) FILTER (taken) FROM potion_drops GROUP BY ALL""").fetchall()
    con.execute("CREATE TEMP TABLE ev AS SELECT DISTINCT gid, floor, event FROM events")
    visits = con.execute("SELECT event, count(*) FROM ev GROUP BY 1").fetchall()
    events = con.execute("""SELECT ev.event, d.potion, count(*) FROM ev JOIN potion_drops d USING (gid, floor)
        WHERE d.taken AND d.room <> 'SHOP' GROUP BY ALL""").fetchall()
    shop = con.execute("""SELECT item, act, least(gold_on_entry // 75, 4), affordable::INT, count(*),
        count(*) FILTER (bought), sum(price) FROM shop_items WHERE item_type = 'potion' GROUP BY ALL""").fetchall()
    con.execute(f"""CREATE TEMP TABLE kind AS SELECT gid, fid, floor, turns, CASE WHEN encounter IN {ACT4} THEN encounter
        WHEN room = 'BOSS' THEN 'Act ' || act || ' boss' WHEN room = 'ELITE' THEN 'Elite' ELSE 'Normal' END AS kind,
        encounter FROM fights""")
    uses = con.execute("""SELECT u.potion, u.verb, u.act, coalesce(k.encounter, ''), coalesce(k.kind, ''),
        least(coalesce(u.turn, -1), 7), CASE WHEN u.hp * 10 < u.max_hp * 3 THEN 0 WHEN u.hp * 10 < u.max_hp * 6 THEN 1 ELSE 2 END,
        count(*) FROM potion_use_detail u LEFT JOIN kind k ON u.in_combat AND k.gid = u.gid AND k.fid = u.fid
        WHERE u.potion IS NOT NULL GROUP BY ALL""").fetchall()
    carried = con.execute("""WITH h AS (SELECT DISTINCT gid, fid, unnest(potions) AS potion FROM potions_held WHERE screen = 'fight'),
          u AS (SELECT DISTINCT gid, fid, potion FROM potion_use_detail WHERE in_combat AND verb = 'use')
        SELECT h.potion, k.kind, count(*), count(u.gid) FROM h JOIN kind k ON k.gid = h.gid AND k.fid = h.fid
        LEFT JOIN u ON u.gid = h.gid AND u.fid = h.fid AND u.potion = h.potion WHERE h.potion IS NOT NULL GROUP BY ALL""").fetchall()
    # boss fights where a potion was drunk; the '' rows are all of them, the rest those that drank that potion
    drank = con.execute(f"""WITH j AS (SELECT f.gid, f.fid, f.encounter, CASE WHEN f.encounter IN {ACT4} THEN 4 ELSE f.act END AS act,
            least(f.hp_in * 4 // greatest(f.max_hp, 1), 3) AS band,
            (CASE WHEN f.died THEN f.hp_in ELSE f.hp_in - coalesce(f.hp_after, g.hp) END)::BIGINT AS lost, f.died::BIGINT AS died
          FROM fights f JOIN games g USING (gid) WHERE f.room = 'BOSS' OR f.encounter IN {ACT4}),
          u AS (SELECT gid, fid, potion, count(*) AS c FROM potion_use_detail
                WHERE in_combat AND verb = 'use' AND potion IS NOT NULL GROUP BY ALL),
          b AS (SELECT j.*, k.k FROM j JOIN (SELECT gid, fid, least(sum(c), 3)::INT AS k FROM u GROUP BY ALL) k USING (gid, fid))
        SELECT act, encounter, band, k, '', count(*), sum(lost), sum(lost * lost), sum(died) FROM b GROUP BY ALL
        UNION ALL SELECT act, encounter, band, k, u.potion, count(*), sum(lost), sum(lost * lost), sum(died)
          FROM b JOIN u USING (gid, fid) GROUP BY ALL""").fetchall()
    for name_, found, keys in (("got", got, 2), ("visits", visits, 1), ("events", events, 2), ("shop", shop, 4),
                               ("uses", uses, 7), ("carried", carried, 2), ("drank", drank, 5)):
        tally(tot[name_], found, keys)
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
    V = dict(vocab(a.db, a.index), potions=potion_names(a.index))
    V.pop("tier")
    parts = list(range(*a.parts))
    jobs = [(a.index, a.out, parts[i] // CHUNK, parts[i:i + CHUNK], V) for i in range(0, len(parts), CHUNK)]
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, c in enumerate(pool.map(chunk, jobs), 1):
            print(f"{i}/{len(jobs)} chunks ({time.time() - t0:.0f} s)", flush=True)
