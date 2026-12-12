"""Neow's four options for every game, and the sums the Neow guides need.

    # 1. the options on screen (sts-trace's venv: replays each game's first two decisions; ~10 minutes for 500 parts)
    python -I neow_extract.py options --data data --out work/neow
    # 2. the sums (duckdb + numpy)
    python -I neow_extract.py sums --options work/neow --index index --offers work/offers --out work/neow_sums.pkl

The stored index only has the option that was TAKEN. The other three come back by replaying the game from its seed.
--data is the folder of the raw parts (p00, p01, ...), --index the folder from index_part.py, --offers the per-part
files from `build_offers.py build`.

options/pNN.parquet: gid, a, b, c (the first three options), d (the fourth), drawback (of c), taken (0-3)
"""
from __future__ import annotations

import argparse
import os
import pickle
import time
from pathlib import Path

BASE = r"regexp_replace({}, '\+[0-9]*$', '')"


def options_part(path: Path, out: Path, threads: int) -> None:
    import numpy as np
    import polars as pl
    import sts_env
    from sts_env import layout as L
    from sts_env.replay import replay_games
    from sts_trace import Trace
    from sts_trace import narrate as N
    from sts_trace.replay import with_scenarios

    done = out / f"{path.name}.parquet"
    if done.exists():
        return
    tr = Trace(str(path))
    g = tr.games.filter(pl.col("complete")).sort("game")  # (index_part.py's order, so gid matches the index)
    n = g.height
    acts = g["actions"].list.head(2)
    assert (acts.list.len() == 2).all()
    flat = acts.explode().to_numpy().astype(np.int32)  # "continue", then the choice
    s = sts_env.VecEnv(1, num_threads=1).schema()
    tables = s.alloc_rows(n, list(N.TABLES) + ["scalars", "mask"])
    res = replay_games(with_scenarios(tr.manifest["env_config"], None), g["seed"].to_numpy().astype(np.uint64), flat,
                       2 * np.arange(n + 1, dtype=np.int64), np.tile(np.array([0, 1], np.uint8), n), tables,
                       num_threads=threads)
    assert not np.isin(res["status"], [1, 2, 3, 4]).any()
    opts = tables["options"]
    kind, cid, p0 = (opts[:, :4, s.col("options", c)].astype(np.int64) for c in ("kind", "content_id", "p0"))
    neow = N.ctx().enums["option_kind"].index("NEOW")
    assert (kind == neow).all()
    bonus = {i: N.NEOW[N.raw_name("neow_type", int(i))] for i in np.unique(cid)}
    draw = {i: N.NEOW_DRAWBACK.get(N.raw_name("neow_drawback", int(i)), "") if i > 0 else "" for i in np.unique(p0)}
    assert all(not draw[i] for i in np.unique(p0[:, [0, 1, 3]]))
    cols = {name: pl.Series([bonus[i] for i in cid[:, k]], dtype=pl.String) for k, name in enumerate("abcd")}
    pnum = int(path.name[1:])
    df = pl.DataFrame({"gid": pl.Series(pnum * 10000 + np.arange(n), dtype=pl.Int32), **cols,
                       "drawback": pl.Series([draw[i] for i in p0[:, 2]], dtype=pl.String),
                       "taken": pl.Series(flat[1::2] - L.CHOOSE_OPTION_BASE, dtype=pl.Int8)})
    assert df["taken"].is_between(0, 3).all()
    df.write_parquet(f"{done}.tmp", compression="zstd")
    os.replace(f"{done}.tmp", done)


def options(a) -> None:
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    parts = sorted(p for p in Path(a.data).iterdir() if p.is_dir() and p.name[:1] == "p")[a.parts[0]:a.parts[1]]
    t0 = time.time()
    for k, p in enumerate(parts, 1):
        options_part(p, out, a.threads)
        if not k % 20 or k == len(parts):
            print(f"{k}/{len(parts)} parts ({time.time() - t0:.0f} s)", flush=True)


# ---- sums ----

# the Neow option taken, as one name: the bonus (without its drawback)
TOOK = "CASE n.taken WHEN 0 THEN n.a WHEN 1 THEN n.b WHEN 2 THEN n.c ELSE n.d END"
SCREEN = "act, room, least(floor // 8, 6) AS band, n_offered, (gid % 2)::INT AS half"  # (two halves, to check synergies)


def add(tot: dict, rows: list, keys: int) -> None:
    for r in rows:
        k, v = r[:keys], r[keys:]
        have = tot.get(k)
        tot[k] = [x or 0 for x in v] if have is None else [x + (y or 0) for x, y in zip(have, v)]


def sums(a) -> None:
    import duckdb

    games, fights, cards, screens, check = {}, {}, {}, {}, {}
    parts = sorted(p.stem for p in Path(a.options).glob("p*.parquet"))
    assert parts, f"no option files in {a.options}"
    t0 = time.time()
    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    for i, p in enumerate(parts, 1):
        con.execute(f"""CREATE OR REPLACE TEMP TABLE n AS SELECT n.*, g.heart_killed AS win, g.neow AS label, {TOOK} AS took
            FROM read_parquet('{a.options}/{p}.parquet') n JOIN read_parquet('{a.index}/games/{p}.parquet') g USING (gid)""")
        # the replayed screen must show what the index says was taken
        bad = con.execute("""SELECT count(*) FROM n WHERE label IS NULL OR label <> took ||
            CASE WHEN taken = 2 THEN ' (' || drawback || ')' ELSE '' END""").fetchone()[0]
        rows = con.execute("SELECT count(*) FROM n").fetchone()[0]
        assert not bad and rows, f"{p}: {bad} of {rows} games do not match the index"
        con.execute(f"""CREATE OR REPLACE TEMP TABLE f AS SELECT gid, fid, floor, act, room, encounter,
            (CASE WHEN died THEN hp_in ELSE damage END)::BIGINT AS lost, died FROM read_parquet('{a.index}/fights/{p}.parquet')""")
        add(games, con.execute("""SELECT a, b, c, drawback, taken, count(*), count(*) FILTER (win) FROM n
            GROUP BY ALL""").fetchall(), 5)
        add(fights, con.execute("""SELECT a, b, c, drawback, taken, f.act, encounter, count(*), sum(lost), sum(lost * lost),
            count(*) FILTER (died) FROM f JOIN n USING (gid) WHERE room = 'BOSS' GROUP BY ALL""").fetchall(), 7)
        # balance: the first fight's encounter cannot depend on the choice, so any link to the options is the seed's doing
        add(check, con.execute("""SELECT a, b, c, drawback, encounter, count(*), count(*) FILTER (win)
            FROM (SELECT gid, arg_min(encounter, fid) AS encounter FROM f GROUP BY gid) JOIN n USING (gid)
            GROUP BY ALL""").fetchall(), 5)
        con.execute(f"""CREATE OR REPLACE TEMP TABLE o AS SELECT o.item, {SCREEN}, n.took, o.gid, o.floor, o.win
            FROM read_parquet('{a.offers}/{p}.parquet') o JOIN n USING (gid)
            WHERE source = 'reward' AND kind = 'card' AND room IN ('MONSTER', 'ELITE', 'BOSS')""")
        add(cards, con.execute("""SELECT item, took, act, room, band, n_offered, half, count(*),
            count(*) FILTER (win) FROM o GROUP BY ALL""").fetchall(), 7)
        add(screens, con.execute(f"""SELECT took, {SCREEN}, count(*), count(*) FILTER (win)
            FROM (SELECT r.gid, r.floor, r.act, r.room, len(r.offered) AS n_offered, n.took, n.win
                  FROM read_parquet('{a.index}/card_rewards/{p}.parquet') r JOIN n USING (gid))
            WHERE room IN ('MONSTER', 'ELITE', 'BOSS') GROUP BY ALL""").fetchall(), 6)
        if not i % 20 or i == len(parts):
            print(f"{i}/{len(parts)} parts ({time.time() - t0:.0f} s)", flush=True)
    with open(f"{a.out}.tmp", "wb") as fh:
        pickle.dump(dict(parts=len(parts), games=games, fights=fights, cards=cards, screens=screens, first=check), fh, protocol=4)
    os.replace(f"{a.out}.tmp", a.out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    o = sub.add_parser("options")
    o.add_argument("--data", default="data")
    o.add_argument("--out", default="work/neow")
    o.add_argument("--threads", type=int, default=2)
    o.add_argument("--parts", type=int, nargs=2, default=(0, 500))
    s = sub.add_parser("sums")
    s.add_argument("--options", default="work/neow")
    s.add_argument("--index", default="index")
    s.add_argument("--offers", default="work/offers")
    s.add_argument("--out", default="work/neow_sums.pkl")
    s.add_argument("--threads", type=int, default=2)
    s.add_argument("--memory", default="2GB")
    a = ap.parse_args()
    {"options": options, "sums": sums}[a.cmd](a)


if __name__ == "__main__":
    main()
