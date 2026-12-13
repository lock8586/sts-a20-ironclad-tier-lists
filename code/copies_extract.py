"""STS-86: what the 2nd, 3rd, 4th and 5th+ copy of each card is worth, for the card guides.

Every combat card reward screen, by how many copies of the offered card the run already held (0-4, 4 = 4 or more), in
all runs and in runs holding one of the BUILD_AROUNDS. Two comparisons, both within act, floor, room, number of cards
offered, HP band and deck size band:

    offered   offered the card against not offered it (the offer is random: the guides' "wins per 100")
    picked    offered and taken against offered and passed (the AI's choice, so not random; STS-80's measure)

    python copies_extract.py cells --index index --out copies/cells      # ~15 min, 4 GB
    python copies_extract.py summary --cells copies/cells --out copies.parquet
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

import duckdb

# Picked before looking at any result: the cards and relics that change what a pile of copies does.
BUILD_AROUND_CARDS = ("Corruption", "Barricade", "Dark Embrace", "Feel No Pain", "Demon Form", "Limit Break",
                      "Rupture", "Evolve", "Fire Breathing", "Juggernaut")
BUILD_AROUND_RELICS = ("Dead Branch", "Runic Pyramid", "Snecko Eye", "Strange Spoon")
BASE = r"regexp_replace({}, '\+[0-9]*$', '')"
STRATA = "act, floor, room, n_offered, hp_band, deck_band"
CHUNK, TOP = 20, 4  # parts read at once; copies held are counted up to 4 ("4 or more")


def connect(a, tmp: Path) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    con.execute(f"SET temp_directory = '{tmp}'")
    con.execute("SET preserve_insertion_order = false")
    return con


def cells(a) -> None:
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cards = ", ".join(f"'{c}'" for c in BUILD_AROUND_CARDS)
    relics = ", ".join(f"'{r}'" for r in BUILD_AROUND_RELICS)
    t0 = time.time()
    for c, lo in enumerate(range(0, a.parts, CHUNK)):
        done = out / f"c{c:03d}.parquet"
        if done.exists():
            continue
        con = connect(a, out / "tmp")
        parts = range(lo, min(lo + CHUNK, a.parts))
        files = lambda t: "[" + ",".join(f"'{a.index}/{t}/p{p:02d}.parquet'" for p in parts) + "]"
        con.execute(f"""CREATE TEMP TABLE sc AS SELECT row_number() OVER () AS sid, r.gid, r.floor, r.act, r.room,
              len(r.offered) AS n_offered, least(floor(r.hp * 4.0 / nullif(r.max_hp, 0)), 3)::INT AS hp_band,
              least(r.deck_size // 5, 8) AS deck_band, r.choice, r.offered, g.heart_killed AS win
            FROM read_parquet({files("card_rewards")}) r
            JOIN (SELECT gid, heart_killed FROM read_parquet({files("games")})) g USING (gid)
            WHERE r.room IN ('MONSTER', 'ELITE', 'BOSS')""")
        con.execute(f"""CREATE TEMP TABLE dc AS SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta
            FROM read_parquet({files("deck_changes")}) GROUP BY ALL""")
        # a floor's own reward lands on the next floor, so copies gained up to and including this floor are held
        con.execute(f"""CREATE TEMP TABLE held AS SELECT sc.sid, d.item, least(sum(d.delta), {TOP})::INT AS k
            FROM sc JOIN dc d ON d.gid = sc.gid AND d.floor <= sc.floor GROUP BY sc.sid, d.item HAVING sum(d.delta) > 0""")
        con.execute(f"""CREATE TEMP TABLE y AS
            SELECT sid, '' AS y FROM sc
            UNION ALL SELECT sid, item FROM held WHERE item IN ({cards})
            UNION ALL SELECT sc.sid, r.relic FROM sc JOIN read_parquet({files("relics")}) r
                ON r.gid = sc.gid AND r.first_floor < sc.floor WHERE r.relic IN ({relics})""")
        con.execute(f"""CREATE TEMP TABLE of AS SELECT sid, {BASE.format("raw")} AS item,
              bool_or({BASE.format("raw")} = {BASE.format("choice")}) AS taken
            FROM (SELECT sid, choice, unnest(offered) AS raw FROM sc) GROUP BY ALL""")
        con.execute("""CREATE TEMP TABLE o AS SELECT of.sid, of.item, of.taken, coalesce(h.k, 0) AS k
            FROM of LEFT JOIN held h ON h.sid = of.sid AND h.item = of.item""")
        strata = ", ".join("sc." + s for s in STRATA.split(", "))
        # kind: 'offer' (by taken), 'held' (screens reached holding k >= 1), 'all' (every screen)
        con.execute(f"""COPY (
              SELECT 'offer' AS kind, y.y, o.item, o.k, o.taken, {strata}, count(*) AS n, count(*) FILTER (sc.win) AS wins
                FROM o JOIN sc USING (sid) JOIN y USING (sid) GROUP BY ALL
              UNION ALL
              SELECT 'held', y.y, h.item, h.k, NULL, {strata}, count(*), count(*) FILTER (sc.win)
                FROM held h JOIN sc USING (sid) JOIN y USING (sid) GROUP BY ALL
              UNION ALL
              SELECT 'all', y.y, NULL, NULL, NULL, {strata}, count(*), count(*) FILTER (sc.win)
                FROM y JOIN sc USING (sid) GROUP BY ALL
            ) TO '{done}.tmp' (FORMAT parquet, COMPRESSION zstd)""")
        con.close()
        Path(f"{done}.tmp").replace(done)
        print(f"chunk {c}: parts {parts.start}-{parts.stop - 1} done ({time.time() - t0:.0f} s)", flush=True)


# The summary goes one item at a time (its sums are small once merged). k = 9 is "any extra copy" (k >= 1).
def summary(a) -> None:
    out = Path(a.out)
    con = connect(a, out.parent / "tmp")
    src = f"'{a.cells}/c*.parquet'"
    S = STRATA
    on = lambda x, z: " AND ".join(f"{x}.{s} IS NOT DISTINCT FROM {z}.{s}" for s in S.split(", "))
    con.execute(f"""CREATE TABLE every AS SELECT y, {S}, sum(n) AS n, sum(wins) AS wins FROM read_parquet({src})
        WHERE kind = 'all' GROUP BY ALL""")
    items = [r[0] for r in con.execute(f"""SELECT item FROM read_parquet({src}) WHERE kind = 'offer' AND y = ''
        GROUP BY item HAVING sum(n) >= 3000 ORDER BY item""").fetchall()]
    con.execute("""CREATE TABLE res (y VARCHAR, item VARCHAR, act INT, k INT, offer DOUBLE, offer_se DOUBLE, offered BIGINT,
        taken_share DOUBLE, loss DOUBLE, pick DOUBLE, pick_se DOUBLE, taken BIGINT, passed BIGINT)""")
    t0 = time.time()
    for i, item in enumerate(items):
        lit = item.replace("'", "''")
        con.execute(f"""CREATE OR REPLACE TEMP TABLE c AS SELECT kind, y, k, taken, {S}, sum(n) AS n, sum(wins) AS wins
            FROM read_parquet({src}) WHERE item = '{lit}' GROUP BY ALL""")
        # offers per stratum and k, split into taken and passed
        con.execute(f"""CREATE OR REPLACE TEMP TABLE o AS SELECT y, k, {S}, sum(n) AS n, sum(wins) AS wins,
              coalesce(sum(n) FILTER (taken), 0) AS n1, coalesce(sum(wins) FILTER (taken), 0) AS y1
            FROM c WHERE kind = 'offer' GROUP BY ALL""")
        # screens reached holding k copies: k = 0 is every screen minus those holding some
        con.execute(f"""CREATE OR REPLACE TEMP TABLE h AS
            SELECT y, k, {S}, n, wins FROM c WHERE kind = 'held'
            UNION ALL
            SELECT e.y, 0, {", ".join("e." + s for s in S.split(", "))}, e.n - coalesce(x.n, 0), e.wins - coalesce(x.wins, 0)
            FROM every e LEFT JOIN (SELECT y, {S}, sum(n) AS n, sum(wins) AS wins FROM c WHERE kind = 'held' GROUP BY ALL) x
              ON x.y = e.y AND {on("x", "e")}""")
        # "without Y" (y = '!Y') = all runs minus the runs holding Y
        for t, cols in (("o", ("n", "wins", "n1", "y1")), ("h", ("n", "wins"))):
            minus = ", ".join(f"a.{c} - coalesce(w.{c}, 0) AS {c}" for c in cols)
            con.execute(f"""INSERT INTO {t} BY NAME
                SELECT '!' || v.y AS y, a.k, {", ".join("a." + s for s in S.split(", "))}, {minus}
                FROM (SELECT DISTINCT y FROM every WHERE y <> '') v
                CROSS JOIN (SELECT * FROM {t} WHERE y = '') a
                LEFT JOIN {t} w ON w.y = v.y AND w.k = a.k AND {on("w", "a")}""")
        con.execute(f"""INSERT INTO res
            WITH j AS (SELECT o.y, o.k, o.act, {", ".join("o." + s for s in S.split(", ") if s != "act")},
                    o.n AS a1, o.wins AS b1, h.n - o.n AS a0, h.wins - o.wins AS b0, o.n1, o.y1, o.n - o.n1 AS n0, o.wins - o.y1 AS y0
                  FROM o JOIN h ON h.y = o.y AND h.k = o.k AND {on("h", "o")} WHERE o.n > 0),
                 t AS (SELECT y, 0 AS a, k AS kk, * EXCLUDE (y, k) FROM j
                       UNION ALL BY NAME SELECT y, act AS a, k AS kk, * EXCLUDE (y, k) FROM j
                       UNION ALL BY NAME SELECT y, 0 AS a, 9 AS kk, * EXCLUDE (y, k) FROM j WHERE k >= 1
                       UNION ALL BY NAME SELECT y, act AS a, 9 AS kk, * EXCLUDE (y, k) FROM j WHERE k >= 1),
                 w AS (SELECT *,
                         CASE WHEN a1 > 0 AND a0 > 0 THEN a1 * a0 / (a1 + a0) END AS wo,
                         (b0 + b1) / nullif(a0 + a1, 0) AS qo,
                         CASE WHEN n1 > 0 AND n0 > 0 THEN n1 * n0 / (n1 + n0) END AS wp,
                         (y0 + y1) / nullif(n0 + n1, 0) AS qp
                       FROM t)
            SELECT y, $item, a, kk,
                100 * sum(wo * (b1 / a1 - b0 / a0)) / sum(wo),
                100 * sqrt(sum(wo * wo * qo * (1 - qo) * (1 / a1 + 1 / a0)) FILTER (wo IS NOT NULL)) / sum(wo),
                coalesce(sum(a1) FILTER (wo IS NOT NULL), 0)::BIGINT,
                sum(n1) / sum(a1),
                sum(wo * (1 - b0 / a0)) / sum(wo),
                100 * sum(wp * (y1 / n1 - y0 / n0)) / sum(wp),
                100 * sqrt(sum(wp * wp * qp * (1 - qp) * (1 / n1 + 1 / n0)) FILTER (wp IS NOT NULL)) / sum(wp),
                coalesce(sum(n1) FILTER (wp IS NOT NULL), 0)::BIGINT,
                coalesce(sum(n0) FILTER (wp IS NOT NULL), 0)::BIGINT
            FROM w GROUP BY y, a, kk""", {"item": item})
        print(f"{i + 1}/{len(items)} {item} ({time.time() - t0:.0f} s)", flush=True)
    con.execute(f"COPY (SELECT * FROM res ORDER BY item, y, act, k) TO '{out}' (FORMAT parquet)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("cells")
    c.add_argument("--index", default="index")
    c.add_argument("--out", default="copies/cells")
    c.add_argument("--parts", type=int, default=500)
    s = sub.add_parser("summary")
    s.add_argument("--cells", default="copies/cells")
    s.add_argument("--out", default="copies.parquet")
    for p in (c, s):
        p.add_argument("--threads", type=int, default=4)
        p.add_argument("--memory", default="4GB")
    a = ap.parse_args()
    {"cells": cells, "summary": summary}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
