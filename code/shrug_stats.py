"""STS-80: sums of shrug_games.py's games. Every comparison is within a position (all arms played), so it is paired.

    python shrug_stats.py --runs sts80/runs
"""
from __future__ import annotations

import argparse

import polars as pl

NEXT = 6  # fights after the reward over which HP lost is summed


def load(path: str) -> pl.DataFrame:
    g = pl.read_parquet(f"{path}/*.parquet").unique(["gid", "t", "extra"])
    lost = pl.Series("lost", [sum(max(a - b, 0) for a, b in zip(i[:NEXT], o[:NEXT]))
                              for i, o in zip(g["hp_in"].to_list(), g["hp_out"].to_list())])
    turns = pl.Series("turns6", [sum(t[:NEXT]) / max(len(t[:NEXT]), 1) for t in g["turns"].to_list()])
    g = g.with_columns((lost / pl.col("max_hp") * 100).alias("lost"), turns,
                       pl.col("win").cast(pl.Float64) * 100, pl.min_horizontal(pl.col("k"), 3).alias("held"))
    full = g.group_by("gid", "t").len().filter(pl.col("len") == g["extra"].n_unique()).select("gid", "t")
    return g.join(full, on=["gid", "t"])


def table(g: pl.DataFrame, by: list[str], value: str, base: int = 0) -> pl.DataFrame:
    """Mean of `value` per arm, and its paired difference from arm `base` with a 95% range."""
    b = g.filter(pl.col("extra") == base).select("gid", "t", pl.col(value).alias("base"))
    d = g.join(b, on=["gid", "t"]).with_columns((pl.col(value) - pl.col("base")).alias("d"))
    return (d.group_by(*by, "extra").agg(pl.len().alias("n"), pl.col(value).mean().round(2).alias("mean"),
                                          pl.col("d").mean().round(2).alias("diff"),
                                          (1.96 * pl.col("d").std() / pl.len().sqrt()).round(2).alias("ci"))
            .sort(*by, "extra"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--runs", default="sts80/runs")
    a = ap.parse_args()
    g = load(a.runs)
    pl.Config.set_tbl_rows(200)
    pl.Config.set_tbl_hide_dataframe_shape(True)
    print(g.filter(pl.col("extra") == 0).group_by("corr", "held").len().sort("corr", "held"))
    for value, title in (("win", "Heart kill %"), ("lost", f"HP lost over the next {NEXT} fights, % of max HP"),
                         ("turns6", f"turns per fight, next {NEXT} fights")):
        for by in (["corr"], ["corr", "held"], ["corr", "act"]):
            print(f"\n## {title}, by {by}; diff = paired, against 0 extra")
            print(table(g, by, value))
        print(f"\n## {title}: against the published game (1 extra)")
        print(table(g, ["corr"], value, 1))
    print("\ntruncated:", g.group_by("corr", "extra").agg(pl.col("truncated").sum()).sort("corr", "extra"))


if __name__ == "__main__":
    main()
