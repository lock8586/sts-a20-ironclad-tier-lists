"""STS-88: sums behind the potion guides' "fights where it stands out" (needs duckdb + numpy, under 1.5 GB per worker).

For every encounter (act, room, name) and stratum (HP going in, floor group, deck size group, potion slots filled):
  all    fights, deaths, net HP lost, net HP lost squared
  held   per potion in a slot at the fight's first decision: fights, deaths, net HP lost, fights in which it was drunk
HP lost = HP going in minus HP at the first screen after the fight, as a share of max HP (healing counts).

    python potion_fight_extract.py --index index --out work --workers 2
Each group of 20 parts writes work/fNNN.pkl; potion_fights.py adds them up. Finished chunks are skipped on a rerun."""
from __future__ import annotations

import argparse
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from encounter_extract import BASE, CHUNK, DECK_CUTS, FLOOR_GROUP, HP_CUTS, N_DK, N_FG, N_HP, vocab

N_SLOT = 6                                   # 0..5 slots filled
STRATA = N_HP * N_FG * N_DK * N_SLOT         # in this order: HP band is the outermost


def chunk(job: tuple) -> int:
    index, out, c, parts, V = job
    done = Path(out) / f"f{c:03d}.pkl"
    if done.exists():
        return c
    n = len(V["encs"]) * STRATA
    tot = dict(all=np.zeros((n, 4)), held=np.zeros((n, len(V["potions"]), 4)))
    for p in parts:
        part(index, p, V, tot)
    keep = np.nonzero(tot["all"][:, 0])[0]
    with open(f"{done}.tmp", "wb") as fh:
        pickle.dump(dict(encs=V["encs"], potions=V["potions"], keys=keep, all=tot["all"][keep],
                         held=tot["held"][keep].astype(np.float32)), fh, protocol=4)
    os.replace(f"{done}.tmp", done)
    return c


def part(index: str, p: int, V: dict, tot: dict) -> None:
    import duckdb

    con = duckdb.connect()
    con.execute("SET threads TO 1")
    con.execute("SET memory_limit = '900MB'")
    for t in ("games", "fights", "deck_changes", "potions_held", "potion_use_detail"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/p{p:02d}.parquet')")
    con.execute("CREATE TEMP TABLE enc (e INTEGER, act INTEGER, room VARCHAR, encounter VARCHAR)")
    con.executemany("INSERT INTO enc VALUES (?, ?, ?, ?)", [(i, *k) for i, k in enumerate(V["encs"])])
    con.execute("CREATE TEMP TABLE pv (x INTEGER, potion VARCHAR)")
    con.executemany("INSERT INTO pv VALUES (?, ?)", list(enumerate(V["potions"])))
    con.execute("""CREATE TEMP TABLE h AS SELECT gid, fid, unnest(potions) AS potion FROM potions_held
        WHERE screen = 'fight'""")
    con.execute(f"""CREATE TEMP TABLE f AS WITH deck AS (SELECT gid, floor,
            sum(sum(delta)) OVER (PARTITION BY gid ORDER BY floor) AS size FROM deck_changes GROUP BY gid, floor),
          slots AS (SELECT gid, fid, least(count(potion), {N_SLOT - 1}) AS k FROM h GROUP BY ALL),
          j AS (SELECT f.gid, f.fid, f.floor, enc.e,
              {" + ".join(f"(f.hp_in * 100 >= {c} * f.max_hp)::INT" for c in HP_CUTS)} AS band, f.died::INT AS died,
              (CASE WHEN f.died THEN f.hp_in ELSE f.hp_in - coalesce(f.hp_after, g.hp) END) * 1.0 / greatest(f.max_hp, 1) AS net
            FROM fights f JOIN games g USING (gid) LEFT JOIN enc ON enc.act = f.act AND enc.room = f.room AND enc.encounter = f.encounter)
        SELECT row_number() OVER (ORDER BY j.gid, j.fid) - 1 AS sid, j.*, coalesce(deck.size, 0) AS size,
          coalesce(slots.k, 0) AS slots
        FROM j ASOF LEFT JOIN deck ON deck.gid = j.gid AND j.floor >= deck.floor
        LEFT JOIN slots ON slots.gid = j.gid AND slots.fid = j.fid""")
    assert con.execute("SELECT count(*) FROM f WHERE e IS NULL").fetchone()[0] == 0, "encounter not in the vocabulary"
    F = con.execute("SELECT e, band, floor, size, slots, died, net FROM f ORDER BY sid").fetchnumpy()
    # one row per (fight, potion held), and whether it was drunk in that fight
    h = con.execute("""WITH u AS (SELECT DISTINCT gid, fid, potion FROM potion_use_detail WHERE in_combat AND verb = 'use'),
          d AS (SELECT DISTINCT gid, fid, potion FROM h WHERE potion IS NOT NULL)
        SELECT f.sid, pv.x, (u.gid IS NOT NULL)::INT AS drank FROM d JOIN f ON f.gid = d.gid AND f.fid = d.fid
        JOIN pv ON pv.potion = d.potion LEFT JOIN u ON u.gid = d.gid AND u.fid = d.fid AND u.potion = d.potion""").fetchnumpy()
    con.close()

    e, band, floor, size, slots = (np.asarray(F[k], np.int64) for k in ("e", "band", "floor", "size", "slots"))
    died, net = np.asarray(F["died"], np.float64), np.asarray(F["net"], np.float64)
    fg = np.minimum(floor // FLOOR_GROUP, N_FG - 1)
    key = e * STRATA + ((band * N_FG + fg) * N_DK + np.searchsorted(DECK_CUTS, size, side="right")) * N_SLOT + slots
    n = len(tot["all"])
    for i, w in enumerate((None, died, net, net * net)):
        tot["all"][:, i] += np.bincount(key, w, n)
    sid, x, drank = (np.asarray(h[k], np.int64) for k in ("sid", "x", "drank"))
    NP = len(V["potions"])
    flat = key[sid] * NP + x
    for i, w in enumerate((None, died[sid], net[sid], drank.astype(np.float64))):
        tot["held"][:, :, i] += np.bincount(flat, w, n * NP).reshape(n, NP)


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
