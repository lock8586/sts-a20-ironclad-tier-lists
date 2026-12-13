"""STS-71, the 5M-games side of the Snecko Eye study: boss relic screens, with the deck's average cost.

    python snecko_data.py --data data --index index --db apotheosis.duckdb --engine <Apotheosis repo> --out work/screens.parquet

One row per Act 1 / Act 2 boss relic screen of a run that could still be offered Snecko Eye: was it offered, was it
taken, did the run kill the Heart, how far did it get, and the deck's average card cost at that moment.
Which three relics a screen shows is fixed by the seed, so "offered" against "not offered" is a fair comparison.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import duckdb
import polars as pl


def card_costs(a) -> dict[tuple[str, bool], int]:
    """(display name without "+", upgraded) -> cost; X-cost and unplayable cards are left out."""
    import sts_env
    from sts_trace import narrate as N

    config = json.loads((Path(a.data) / "p00" / "manifest.json").read_text())["env_config"]
    env = sts_env.VecEnv(1, 1, seed=0, config=config)
    cols = {c.name: c.offset for c in env.schema().static_tables["card_meta"].columns}
    values = env.static_tables()["card_meta"]
    costs = {}
    for i in range(1, values.shape[0]):
        name = N.name("card", i)
        if not name:
            continue
        for up, col in ((False, "cost"), (True, "cost_upgraded")):
            c = int(values[i, cols[col]])
            costs[(name, up)] = c
    return costs


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--data", default="data")
    ap.add_argument("--db", default="apotheosis.duckdb")
    ap.add_argument("--out", default="work/screens.parquet")
    ap.add_argument("--costs", default="work/costs.json")
    ap.add_argument("--memory", default="4GB")
    ap.add_argument("--threads", type=int, default=3)
    a = ap.parse_args()

    costs = card_costs(a)
    con = duckdb.connect(a.db, read_only=True)
    con.execute(f"SET memory_limit='{a.memory}'")
    con.execute(f"SET threads={a.threads}")
    names = [r[0] for r in con.execute("SELECT DISTINCT card FROM deck_changes").fetchall()]
    table = []
    for n in names:
        m = re.fullmatch(r"(.*?)(\+\d*)?", n)
        key = (m[1], bool(m[2]))
        table.append((n, costs.get(key)))
    missing = [n for n, c in table if c is None]
    print(f"{len(table)} cards, {len(missing)} unknown: {sorted(missing)[:60]}")
    con.execute("CREATE TEMP TABLE cost_df (card VARCHAR, cost SMALLINT)")
    con.executemany("INSERT INTO cost_df VALUES (?, ?)", table)
    con.execute("""CREATE TEMP TABLE result AS
        WITH s AS (
            SELECT gid, act, floor, list_contains(offered, 'Snecko Eye') AS offered,
                   coalesce(choice = 'Snecko Eye', false) AS took
            FROM boss_relics WHERE act IN (1, 2)),
        first_offer AS (SELECT gid, min(act) AS first_act FROM s WHERE offered GROUP BY gid),
        neow AS (SELECT DISTINCT gid FROM relics WHERE relic = 'Snecko Eye' AND first_floor <= 1),
        e AS (
            SELECT s.* FROM s LEFT JOIN first_offer f USING (gid)
            WHERE (f.first_act IS NULL OR f.first_act >= s.act) AND s.gid NOT IN (SELECT gid FROM neow)),
        d AS (
            SELECT e.gid, e.act, sum(c.delta * k.cost) FILTER (k.cost >= 0) AS total,
                   sum(c.delta) FILTER (k.cost >= 0) AS cards, sum(c.delta) AS deck
            FROM e JOIN deck_changes c ON c.gid = e.gid AND c.floor <= e.floor
            JOIN cost_df k ON k.card = c.card
            GROUP BY e.gid, e.act)
        SELECT e.gid, e.act, e.offered, e.took, d.total * 1.0 / d.cards AS cost, d.deck,
               g.heart_killed AS win, g.act AS end_act
        FROM e JOIN d USING (gid, act) JOIN games g USING (gid)
    """)
    con.execute(f"COPY result TO '{a.out}' (FORMAT parquet)")
    out = pl.read_parquet(a.out)

    # card costs, taken against passed, among the runs offered it: the deck at the screen, and the cards added after it
    bucket = "CASE WHEN k.cost = -1 THEN 'X' WHEN k.cost < 0 THEN 'none' WHEN k.cost >= 3 THEN '3+' ELSE k.cost::VARCHAR END"
    con.execute("""CREATE TEMP TABLE shown AS
        SELECT r.gid, r.act, r.took, b.floor FROM result r JOIN boss_relics b USING (gid, act) WHERE r.offered""")
    deck = con.execute(f"""
        SELECT s.act, s.took, {bucket} AS bucket, sum(c.delta) AS cards
        FROM shown s JOIN deck_changes c ON c.gid = s.gid AND c.floor <= s.floor JOIN cost_df k ON k.card = c.card
        GROUP BY ALL""").fetchall()
    # net gain per card name after the screen, so an upgrade (-1 Bash, +1 Bash+) is not counted as a new card
    added = con.execute(f"""
        WITH g AS (
            SELECT s.gid, s.act, s.took, regexp_replace(c.card, '\\+[0-9]*$', '') AS name, sum(c.delta) AS n
            FROM shown s JOIN deck_changes c ON c.gid = s.gid AND c.floor > s.floor GROUP BY ALL)
        SELECT g.act, g.took, {bucket} AS bucket, sum(g.n) AS cards
        FROM g JOIN cost_df k ON k.card = g.name WHERE g.n > 0 GROUP BY ALL""").fetchall()
    runs = con.execute("SELECT act, took, count(*) FROM shown GROUP BY ALL").fetchall()
    means = out.filter(pl.col("offered")).with_columns(bin=((pl.col("cost") / 0.05).floor() * 0.05).round(2))
    means = means.group_by("act", "took", "bin").len().sort("act", "took", "bin")
    Path(a.costs).write_text(json.dumps(dict(deck=deck, added=added, runs=runs, means=means.rows()), default=int), encoding="utf-8")
    print(out.group_by("act", "offered").agg(pl.len(), pl.col("took").mean(), pl.col("win").mean(), pl.col("cost").mean()).sort("act", "offered"))


if __name__ == "__main__":
    main()
