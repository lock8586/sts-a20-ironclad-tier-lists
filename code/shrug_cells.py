"""STS-80 (CW-12): "with Corruption you cannot have too many Shrug It Offs", the 5M-game half.

Every combat card reward that offered one of SKILLS, taken against skipped, matched on act, floor, room, number of
cards offered, HP band, deck size band, copies of that card already held and whether Corruption was in the deck.

    python shrug_cells.py cells --index index --out sts80/cells      # a few minutes
    python shrug_cells.py report --cells sts80/cells
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import duckdb

SKILLS = ("Shrug It Off", "True Grit", "Armaments", "Flame Barrier", "Ghostly Armor", "Power Through", "Impervious",
          "Battle Trance", "Sentinel", "Second Wind", "Burning Pact", "Disarm", "Shockwave", "Seeing Red")
BASE = r"regexp_replace({}, '\+[0-9]*$', '')"
KEYS = "item, act, floor, room, n_offered, hp_band, deck_band, corr, k"


def cells(a) -> None:
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    names = ", ".join(f"'{s}'" for s in SKILLS)
    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute("SET memory_limit = '6GB'")
    for p in range(a.parts):
        name = f"p{p:02d}"
        done = out / f"{name}.parquet"
        if done.exists():
            continue
        con.execute(f"""CREATE OR REPLACE TEMP TABLE sc AS SELECT row_number() OVER () AS sid, r.gid, r.floor, r.act, r.room,
              len(r.offered) AS n_offered, least(floor(r.hp * 4.0 / nullif(r.max_hp, 0)), 3)::INT AS hp_band,
              least(r.deck_size // 5, 8) AS deck_band, r.choice, r.offered, g.heart_killed AS win
            FROM read_parquet('{a.index}/card_rewards/{name}.parquet') r
            JOIN (SELECT gid, heart_killed FROM read_parquet('{a.index}/games/{name}.parquet')) g USING (gid)
            WHERE r.room IN ('MONSTER', 'ELITE', 'BOSS')""")
        con.execute(f"""CREATE OR REPLACE TEMP TABLE of AS SELECT sid, {BASE.format("raw")} AS item,
              bool_or({BASE.format("raw")} = {BASE.format("choice")}) AS taken
            FROM (SELECT sid, choice, unnest(offered) AS raw FROM sc) WHERE {BASE.format("raw")} IN ({names}) GROUP BY ALL""")
        con.execute(f"""CREATE OR REPLACE TEMP TABLE dc AS SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta
            FROM read_parquet('{a.index}/deck_changes/{name}.parquet')
            WHERE {BASE.format("card")} IN ({names}, 'Corruption') GROUP BY ALL""")
        # a floor's own reward lands on the next floor, so copies gained up to and including this floor are held
        con.execute("""CREATE OR REPLACE TEMP TABLE held AS SELECT sc.sid, d.item, sum(d.delta)::INT AS k
            FROM sc JOIN dc d ON d.gid = sc.gid AND d.floor <= sc.floor
            WHERE sc.sid IN (SELECT sid FROM of) GROUP BY ALL HAVING sum(d.delta) > 0""")
        con.execute(f"""COPY (SELECT o.item, sc.act, sc.floor, sc.room, sc.n_offered, sc.hp_band, sc.deck_band,
              (c.sid IS NOT NULL) AS corr, least(coalesce(h.k, 0), 6) AS k, o.taken,
              count(*) AS n, count(*) FILTER (sc.win) AS y
            FROM of o JOIN sc USING (sid)
            LEFT JOIN held h ON h.sid = o.sid AND h.item = o.item
            LEFT JOIN held c ON c.sid = o.sid AND c.item = 'Corruption'
            GROUP BY ALL) TO '{done}.tmp' (FORMAT parquet)""")
        Path(f"{done}.tmp").replace(done)
        if p % 50 == 0:
            print(name, flush=True)
    print("done", flush=True)


def effect(con, where: str, by: str) -> list:
    """Taken minus skipped, in points of Heart kills: within-cell differences weighted by n1*n0/(n1+n0)."""
    return con.execute(f"""
        WITH c AS (SELECT {KEYS}, sum(n) FILTER (taken) AS n1, sum(y) FILTER (taken) AS y1,
                     sum(n) FILTER (NOT taken) AS n0, sum(y) FILTER (NOT taken) AS y0
                   FROM cells WHERE {where} GROUP BY ALL),
             w AS (SELECT *, n1 * n0 / (n1 + n0) AS w, (y0 + y1) / (n0 + n1) AS q FROM c WHERE n1 > 0 AND n0 > 0)
        SELECT {by}, 100 * sum(w * (y1 / n1 - y0 / n0)) / sum(w) AS extra,
               100 * 1.96 * sqrt(sum(w * w * q * (1 - q) * (1 / n1 + 1 / n0))) / sum(w) AS ci,
               sum(n1)::BIGINT AS taken, sum(n0)::BIGINT AS skipped, 100 * sum(w * y0 / n0) / sum(w) AS base
        FROM w GROUP BY {by} ORDER BY {by}""").fetchall()


def show(title: str, rows: list, least: int = 300) -> None:
    print(f"\n## {title}")
    for *key, extra, ci, n1, n0, base in rows:
        if min(n1, n0) >= least:
            print(f"  {' '.join(str(k) for k in key):32s} {extra:+6.2f} ± {ci:4.2f}   taken {n1:>9,} skipped {n0:>9,}  skipped-side win {base:5.1f}%")


def report(a) -> None:
    con = duckdb.connect()
    con.execute(f"CREATE TABLE cells AS SELECT * FROM read_parquet('{a.cells}/*.parquet')")
    for s, n, t in con.execute("SELECT corr, sum(n), 100.0 * sum(n) FILTER (taken) / sum(n) FROM cells "
                               "WHERE item = 'Shrug It Off' GROUP BY 1 ORDER BY 1").fetchall():
        print(f"Shrug It Off offers, Corruption={s}: {n:,}, taken {t:.1f}%")
    sh = "item = 'Shrug It Off'"
    show("Shrug It Off by Corruption and copies already held (6 = 6+)", effect(con, sh, "corr, k"))
    show("... and by act", effect(con, sh, "corr, act, k"))
    show("Pick rate by copies held", [], 0)
    for r in con.execute(f"SELECT corr, k, 100.0 * sum(n) FILTER (taken) / sum(n), sum(n) FROM cells WHERE {sh} "
                         "GROUP BY 1, 2 ORDER BY 1, 2").fetchall():
        print(f"  corr={r[0]} k={r[1]}: taken {r[2]:.1f}% of {r[3]:,}")
    show("Other skills, Corruption decks vs not (all copies)", effect(con, "true", "item, corr"))
    show("Other skills, Corruption decks, by copies held (3 = 3+)",
         effect(con, "corr", "item, least(k, 3)"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("cells")
    c.add_argument("--index", default="index")
    c.add_argument("--out", default="sts80/cells")
    c.add_argument("--parts", type=int, default=500)
    c.add_argument("--threads", type=int, default=4)
    r = sub.add_parser("report")
    r.add_argument("--cells", default="sts80/cells")
    a = ap.parse_args()
    {"cells": cells, "report": report}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
