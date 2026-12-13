"""STS-81: sums behind the enemy guides (needs duckdb + numpy, about 1.5 GB per worker).

An encounter is (act, room, encounter name). HP lost = HP going in minus the lowest HP in the fight, as a share of max HP;
a death counts as all the HP it went in with (the table's `damage` stops at the last HP seen). The card / relic /
potion comparisons use the net loss instead (HP going in minus HP at the first screen after the fight), so that healing
during and right after a fight counts: by the lowest point, Reaper and the like look bad.

  base    per encounter x HP band x floor: fights, deaths, HP lost, turns, potions used, net HP lost
  items   per encounter x (HP band, floor group, deck size group): fights / deaths / net HP lost for runs HOLDING each card,
          relic or potion when the fight started, and the same totals for every fight (so "without it" is the rest)
  drunk   potions drunk in each encounter          via     which event started each event-room fight
  games   games in the data

    python encounter_extract.py --index index --out work --workers 2
Each group of 20 parts writes work/eNNN.pkl; encounter_guides.py adds them up. Finished chunks are skipped on a rerun."""
from __future__ import annotations

import argparse
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

BASE = r"regexp_replace({}, '\+[0-9]*$', '')"
CHUNK = 20
HP_CUTS = (35, 60, 85)                 # % of max HP: under 35, 35-59, 60-84, 85+
FLOOR_GROUP = 3                        # floors per stratum
DECK_CUTS = (16, 21, 26, 31)           # deck size groups
N_HP, N_FG, N_DK = 4, 20, 5
STRATA = N_HP * N_FG * N_DK


def files(index: str, t: str, parts) -> str:
    return "[" + ",".join(f"'{index}/{t}/p{p:02d}.parquet'" for p in parts) + "]"


def vocab(index: str) -> dict:
    import duckdb  # (only needed to extract, not to build the pages)

    con = duckdb.connect()
    some = range(0, 500, 25)
    q = lambda s: [r[0] for r in con.execute(s).fetchall()]
    cards = q(f"SELECT DISTINCT {BASE.format('card')} FROM read_parquet({files(index, 'deck_changes', some)}) ORDER BY 1")
    relics = q(f"SELECT DISTINCT relic FROM read_parquet({files(index, 'relics', some)}) ORDER BY 1")
    potions = q(f"""SELECT DISTINCT p FROM (SELECT unnest(potions) AS p FROM read_parquet({files(index, 'potions_held', some)}))
        WHERE p IS NOT NULL ORDER BY 1""")
    encs = [tuple(r) for r in con.execute(f"""SELECT DISTINCT act, room, encounter FROM read_parquet({files(index, 'fights', some)})
        ORDER BY 1, 2, 3""").fetchall()]
    return dict(cards=cards, relics=relics, potions=potions, encs=encs)


def tally(d: dict, found: list, keys: int) -> None:
    for r in found:
        k = r[:keys]
        v = [x or 0 for x in r[keys:]]
        d[k] = [a + b for a, b in zip(d[k], v)] if k in d else v


def chunk(job: tuple) -> int:
    index, out, c, parts, V = job
    done = Path(out) / f"e{c:03d}.pkl"
    if done.exists():
        return c
    NY = len(V["cards"]) + len(V["relics"]) + len(V["potions"])
    tot = dict(base={}, drunk={}, via={}, games=0,
               all=np.zeros((len(V["encs"]) * STRATA, 3)), held=np.zeros((len(V["encs"]) * STRATA, NY, 3), np.float32))
    for p in parts:
        part(index, p, V, tot)
    keep = np.nonzero(tot["all"][:, 0])[0]
    rows = {k: [(*key, *v) for key, v in tot[k].items()] for k in ("base", "drunk", "via")}
    with open(f"{done}.tmp", "wb") as fh:
        pickle.dump(dict(V, games=tot["games"], keys=keep, all=tot["all"][keep], held=tot["held"][keep], **rows), fh, protocol=4)
    os.replace(f"{done}.tmp", done)
    return c


def part(index: str, p: int, V: dict, tot: dict) -> None:
    import duckdb

    con = duckdb.connect()
    con.execute("SET threads TO 1")
    con.execute("SET memory_limit = '1200MB'")
    for t in ("games", "relics", "fights", "events", "deck_changes", "potions_held", "potion_use_detail"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/p{p:02d}.parquet')")
    cards, relics, potions = V["cards"], V["relics"], V["potions"]
    NC, NR = len(cards), len(relics)
    con.execute("CREATE TEMP TABLE v (y INTEGER, item VARCHAR, kind VARCHAR)")
    con.executemany("INSERT INTO v VALUES (?, ?, ?)", [(i, n, "card") for i, n in enumerate(cards)]
                    + [(NC + i, n, "relic") for i, n in enumerate(relics)]
                    + [(NC + NR + i, n, "potion") for i, n in enumerate(potions)])
    con.execute("CREATE TEMP TABLE enc (e INTEGER, act INTEGER, room VARCHAR, encounter VARCHAR)")
    con.executemany("INSERT INTO enc VALUES (?, ?, ?, ?)", [(i, *k) for i, k in enumerate(V["encs"])])
    con.execute(f"""CREATE TEMP TABLE f AS SELECT row_number() OVER (ORDER BY f.gid, f.fid) - 1 AS sid, f.gid, f.fid,
        f.floor, enc.e, {" + ".join(f"(f.hp_in * 100 >= {c} * f.max_hp)::INT" for c in HP_CUTS)} AS band,
        f.died::INT AS died,
        (CASE WHEN f.died THEN f.hp_in ELSE greatest(f.damage, 0) END) * 1.0 / greatest(f.max_hp, 1) AS lost,
        (CASE WHEN f.died THEN f.hp_in ELSE f.hp_in - coalesce(f.hp_after, g.hp) END) * 1.0 / greatest(f.max_hp, 1) AS net,
        f.turns, f.potions_used
        FROM fights f JOIN games g USING (gid) LEFT JOIN enc ON enc.act = f.act AND enc.room = f.room AND enc.encounter = f.encounter""")
    assert con.execute("SELECT count(*) FROM f WHERE e IS NULL").fetchone()[0] == 0, "encounter not in the vocabulary"
    tot["games"] += con.execute("SELECT count(*) FROM games").fetchone()[0]

    tally(tot["base"], con.execute("""SELECT e, band, floor, count(*), sum(died), sum(lost), sum(lost * lost), sum(turns),
        sum(potions_used), count(*) FILTER (potions_used > 0), sum(net), sum(net * net) FROM f GROUP BY ALL""").fetchall(), 3)
    tally(tot["drunk"], con.execute("""SELECT f.e, u.potion, count(*), count(DISTINCT (u.gid, u.fid)) FROM potion_use_detail u
        JOIN f ON f.gid = u.gid AND f.fid = u.fid WHERE u.in_combat AND u.verb = 'use' AND u.potion IS NOT NULL GROUP BY ALL""").fetchall(), 2)
    tally(tot["via"], con.execute("""SELECT f.e, ev.event, count(*) FROM f JOIN (SELECT DISTINCT gid, floor, event FROM events) ev
        USING (gid, floor) GROUP BY ALL""").fetchall(), 2)

    # what the run held going in: cards gained up to this floor (a floor's own reward lands on the next), relics from
    # earlier floors, potions in the slots at the fight's first decision
    deck = con.execute(f"""SELECT f.sid, v.y, sum(d.delta) AS n FROM f
        JOIN (SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta FROM deck_changes GROUP BY ALL) d
          ON d.gid = f.gid AND d.floor <= f.floor
        JOIN v ON v.item = d.item AND v.kind = 'card' GROUP BY f.sid, v.y HAVING sum(d.delta) > 0""").fetchnumpy()
    other = con.execute("""SELECT f.sid, v.y FROM f JOIN relics r ON r.gid = f.gid AND r.first_floor < f.floor
        JOIN v ON v.item = r.relic AND v.kind = 'relic'
        UNION ALL
        SELECT DISTINCT f.sid, v.y FROM f JOIN (SELECT gid, fid, unnest(potions) AS potion FROM potions_held
            WHERE screen = 'fight') h ON h.gid = f.gid AND h.fid = f.fid
        JOIN v ON v.item = h.potion AND v.kind = 'potion'""").fetchnumpy()
    F = con.execute("SELECT e, band, floor, died, net FROM f ORDER BY sid").fetchnumpy()
    n = len(F["e"])
    NY = NC + NR + len(potions)
    H = np.zeros((n, NY), np.float32)
    d_sid, d_y = np.asarray(deck["sid"], np.int64), np.asarray(deck["y"], np.int64)
    H[d_sid, d_y] = 1
    H[np.asarray(other["sid"], np.int64), np.asarray(other["y"], np.int64)] = 1
    size = np.bincount(d_sid, np.asarray(deck["n"], np.float64), n)
    e, band, floor = (np.asarray(F[k], np.int64) for k in ("e", "band", "floor"))
    died, lost = np.asarray(F["died"], np.float32), np.asarray(F["net"], np.float32)
    fg = np.minimum(floor // FLOOR_GROUP, N_FG - 1)
    key = e * STRATA + (band * N_FG + fg) * N_DK + np.searchsorted(DECK_CUTS, size, side="right")
    order = np.argsort(key, kind="stable")
    ks, start = np.unique(key[order], return_index=True)
    for k, a, b in zip(ks, start, [*start[1:], n]):
        at = order[a:b]
        Hs = H[at]
        tot["all"][k] += (len(at), died[at].sum(), lost[at].sum(dtype=np.float64))
        tot["held"][k, :, 0] += Hs.sum(0)
        tot["held"][k, :, 1] += died[at] @ Hs
        tot["held"][k, :, 2] += lost[at] @ Hs
    con.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--index", default="index")
    ap.add_argument("--out", default="work")
    ap.add_argument("--parts", nargs=2, type=int, default=[0, 500])
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    Path(a.out).mkdir(parents=True, exist_ok=True)
    V = vocab(a.index)
    print({k: len(v) for k, v in V.items()}, flush=True)
    parts = list(range(*a.parts))
    jobs = [(a.index, a.out, parts[i] // CHUNK, parts[i:i + CHUNK], V) for i in range(0, len(parts), CHUNK)]
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, c in enumerate(pool.map(chunk, jobs), 1):
            print(f"{i}/{len(jobs)} chunks ({time.time() - t0:.0f} s)", flush=True)
