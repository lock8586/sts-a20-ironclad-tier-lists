"""STS-107: paired differences from probe.py's files: each edited state against the same state unedited.
``python analyze_probe.py <probe folder> probe.json``"""
import json
import sys

import polars as pl

d = pl.read_parquet(sys.argv[1] + "/*.parquet").with_columns(
    pl.when(pl.col("deck") < 20).then(pl.lit("under 20")).when(pl.col("deck") < 28).then(pl.lit("20-27"))
    .otherwise(pl.lit("28+")).alias("band"))
keys = ["part", "game", "kind", "act"]
base = d.filter(pl.col("variant") == "base").select(*keys, pl.col("value").alias("v0"), pl.col("top_skip").alias("s0"))
p = d.join(base, on=keys).with_columns((pl.col("value") - pl.col("v0")).alias("d"),
                                       (pl.col("top_skip") != pl.col("s0")).alias("flip"))
agg = [pl.len().alias("n"), pl.col("v0").mean(), pl.col("value").mean(), pl.col("d").mean(),
       (pl.col("d").std() / pl.len().sqrt()).alias("se"), pl.col("flip").mean(), (pl.col("d") < 0).mean().alias("down"),
       (pl.col("d") > 0).mean().alias("up")]
out = {}
for name, by in (("all", []), ("act", ["act"]), ("band", ["band"])):
    out[name] = p.group_by("kind", "variant", *by).agg(agg).sort("kind", "variant", *by).to_dicts()
# game-level standard error (a game gives up to three screens)
json.dump(out, open(sys.argv[2], "w"))
for r in out["all"]:
    print(r["kind"], r["variant"], r["n"], round(100 * r["v0"], 2), "->", round(100 * r["value"], 2),
          "diff", round(100 * r["d"], 2), "se", round(100 * r["se"], 2), "flips", round(100 * r["flip"], 1))
for k in ("act", "band"):
    for r in out[k]:
        if r["variant"] in ("num+5", "strike+1", "strike+3"):
            print(k, r["kind"], r["variant"], r[k], r["n"], round(100 * r["v0"], 1), round(100 * r["d"], 2), "se", round(100 * r["se"], 2))
