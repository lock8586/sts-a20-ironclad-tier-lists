"""STS-70, the games behind the ad-hoc study "remove Strike or Clumsy?" (removal_study.py builds the page).

The published games were played greedily by one public network, and a game is its seed plus its actions, so both choices
can be tried from the very same position: replay a published game up to a card removal where the deck holds Clumsy and a
Strike, remove the Strike in one copy and Clumsy in another, and let the same network finish both.

    # 1. every such removal (needs sts-trace, polars; CPU only)
    python removal_games.py find --data data --index index --out work/sites
    # 2. play both choices out (also needs torch and python/ of the Apotheosis repo at v1.2.0; GPU)
    python removal_games.py run --data data --sites work/sites --ckpt pi3c10.pt --out work/pairs --per-act 10000

`run` can be stopped at any time; started again it skips the situations already played.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import polars as pl

SELECT = 111  # sts_env.layout.SELECT_CARD_BASE: action 111 + row = pick that card
CARDS = ("Clumsy", "Strike")


def base(name: str) -> str:
    return re.sub(r"\+\d*$", "", name)


# ---- find ----

def find(a) -> None:
    from sts_trace import Trace
    from sts_trace import describe as D
    from sts_trace import narrate as N
    from sts_trace.replay import replay

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for p in sorted(x.name for x in Path(a.data).glob("p*") if x.is_dir())[a.first:a.last]:
        if (out / f"{p}.parquet").exists():
            continue
        t0 = time.time()
        had = pl.scan_parquet(f"{a.index}/deck_changes/{p}.parquet").filter((pl.col("card") == "Clumsy") & (pl.col("delta") > 0))
        removed = pl.scan_parquet(f"{a.index}/card_selects/{p}.parquet").filter((pl.col("purpose") == "REMOVE") & (pl.col("floor") > 0))
        gids = had.select("gid").unique().join(removed.select("gid").unique(), on="gid").collect()["gid"]
        tr = Trace(f"{a.data}/{p}")
        games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
        games = games.with_columns((int(p[1:]) * 10000 + pl.col("i").cast(pl.Int64)).alias("gid"))
        games = games.filter(pl.col("gid").is_in(gids.cast(pl.Int64).implode()))
        kinds = tr.manifest["enums"]["decision_kind"]
        screens = [kinds.index("GRID_SELECT"), kinds.index("DECK_SELECT")]
        dec = tr.decisions(["game", "t", "kind", "act", "floor", "in_combat", "action", "hp", "max_hp", "gold"])
        dec = dec.filter(pl.col("game").is_in(games["game"].implode())).sort(["game", "t"])
        want = (dec["kind"].is_in(screens) & ~dec["in_combat"]).to_numpy()
        rep = replay(tr, games=games["game"].to_list(), rows=want, tables=N.TABLES, num_threads=a.threads)
        info = {g: (i, s, w) for g, i, s, w in games.select("game", "gid", "seed", "heart_killed").iter_rows()}
        found = []
        rows = dec.filter(want)
        for i, (game, t, act, floor, action, hp, mhp, gold) in enumerate(
                rows.select("game", "t", "act", "floor", "action", "hp", "max_hp", "gold").iter_rows()):
            v = N.View(rep.tables, i)
            if N.enum("select_purpose", v.at("select_purpose")) != "REMOVE":
                continue
            source = N.enum("select_source_kind", v.at("select_source_kind"))
            if source == "RELIC" or floor == 0:  # Empty Cage removes two at once; Neow comes before any curse
                continue
            legal = {}  # card name -> action
            for act_id in np.flatnonzero(rep.tables["mask"][i]):
                k = act_id - SELECT
                if 0 <= k < len(v.cards):
                    name = v.card(v.cards[k])
                    if base(name) in CARDS:
                        legal.setdefault(name, int(act_id))
            strike = "Strike" if "Strike" in legal else next((n for n in sorted(legal) if base(n) == "Strike"), None)
            if "Clumsy" not in legal or not strike:
                continue
            deck = v.deck()
            boss = D._at(rep.tables, i, "act_boss_id")
            gid, seed, won = info[game]
            chose = next((n for n, x in legal.items() if x == action), None)
            found.append(dict(
                gid=gid, seed=seed, part=p, t=t, act=act, floor=floor, source=source, hp=hp, max_hp=mhp, gold=gold,
                boss=N.display("encounter", N.raw_name("encounter", boss)) if boss > 0 else None,
                deck=sorted(deck.elements()), relics=v.relics(),
                a_clumsy=legal["Clumsy"], a_strike=legal[strike], strike=strike, orig=action,
                chose=base(chose) if chose else "other", orig_win=won))
        if found:
            pl.DataFrame(found, infer_schema_length=None).write_parquet(out / f"{p}.parquet")
        print(f"{p}: {games.height} games, {len(found)} situations, {time.time() - t0:.0f} s", flush=True)


# ---- run ----

def order(sites: pl.DataFrame, per_act: int) -> pl.DataFrame:
    """A fixed random sample, per_act situations of each act, in an order where any first part has the acts in balance."""
    s = sites.with_columns(pl.struct("gid", "t").hash(seed=70).alias("key")).sort("key")
    s = s.with_columns(pl.int_range(pl.len()).over("act").alias("rank"))
    return s.filter(pl.col("rank") < per_act).sort("rank", "act")


def run(a) -> None:
    import sts_env
    import torch
    from sts_env._native import EnvEpisode
    from sts_train.eval import load_checkpoint
    from sts_train.models import masked_logits

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sites = order(pl.read_parquet(f"{a.sites}/*.parquet"), a.per_act)
    done = set()
    for f in out.glob("*.parquet"):
        done |= set(pl.read_parquet(f, columns=["gid", "t"]).iter_rows())
    todo = [r for r in sites.iter_rows(named=True) if (r["gid"], r["t"]) not in done]
    print(f"{sites.height} situations sampled, {len(done)} already played, {len(todo)} to play", flush=True)
    if not todo:
        return

    # the published actions of the games needed (the replay up to the removal)
    logs = {}
    for p in sorted({r["part"] for r in todo}):
        g = pl.scan_parquet(f"{a.data}/{p}/games.parquet").filter(pl.col("seed").is_in([r["seed"] for r in todo if r["part"] == p]))
        for seed, acts in g.select("seed", "actions").collect().iter_rows():
            logs[seed] = np.asarray(acts, dtype=np.int32)

    config = json.loads((Path(a.data) / "p00" / "manifest.json").read_text())["env_config"]
    device = torch.device(a.device)
    agent, tables, _, _ = load_checkpoint(a.ckpt, device)
    if hasattr(agent, "amp"):
        agent.amp = False
    agent.buckets = a.buckets
    names = list(dict.fromkeys(tables + ["mask"]))

    def jobs():
        for r in todo:
            ep = EnvEpisode(config, int(r["seed"]))
            for x in logs[r["seed"]][:r["t"]]:
                ep.step(int(x))
            twin = ep.copy()
            for arm, e, action in ((0, ep, r["a_strike"]), (1, twin, r["a_clumsy"])):
                e.step(int(action))
                yield r, arm, e

    n = min(a.envs, 2 * len(todo))
    env = sts_env.VecEnv(n, a.threads, seed=0, config=config)
    s = env.schema()
    ring = env.alloc_ring(2)
    env.reset(0)
    sc = {c: s.col("scalars", c) for c in ("hp", "act", "floor")}
    ec = {c: s.col("ep_stats", c) for c in ("heart_killed", "act", "floor")}
    queue = jobs()
    slot: list = [None] * n
    results: dict = {}  # (gid, t) -> {arm: result}
    buffer: list[dict] = []
    finished = 0
    t0 = last = time.time()

    def load(i: int, ring_slot: int) -> None:
        job = next(queue, None)
        slot[i] = None
        if job is None:
            return
        r, arm, ep = job
        env.load_episode(i, ep)
        obs = ep.observation()
        for k in names:
            ring[k][ring_slot][i] = obs[k][0]
        row = ring["scalars"][ring_slot][i]
        slot[i] = dict(r=r, arm=arm, act_hp=None, hp=int(row[sc["hp"]]), steps=0)

    def flush() -> None:
        if buffer:
            pl.DataFrame(buffer, infer_schema_length=None).write_parquet(out / f"{int(time.time() * 1000)}.parquet")
            buffer.clear()

    for i in range(n):
        load(i, 0)
    step = 0
    with torch.no_grad():
        while any(x is not None for x in slot):
            si, so = step % 2, (step + 1) % 2
            obs = {k: torch.from_numpy(ring[k][si]).to(device, non_blocking=True) for k in names}
            action = masked_logits(agent(obs)[0], obs["mask"]).argmax(-1).to(torch.int32).cpu().numpy()
            env.step(action, so)
            ended = (ring["terminated"][so] | ring["truncated"][so]).astype(bool)
            scal = ring["scalars"][so]
            for i, x in enumerate(slot):
                if x is None:
                    continue
                x["steps"] += 1
                if not ended[i]:
                    act = int(scal[i, sc["act"]])
                    if x["act_hp"] is None:
                        if act > x["r"]["act"]:
                            x["act_hp"] = x["hp"]  # the last HP seen in the removal's act: after its boss, before the heal
                        else:
                            x["hp"] = int(scal[i, sc["hp"]])
                    continue
                st = ring["ep_stats"][so, i]
                win = bool(st[ec["heart_killed"]])
                act_hp = x["act_hp"]
                if act_hp is None:  # the run ended in the removal's act: dead = 0 HP, a Heart kill = the last HP seen
                    act_hp = x["hp"] if win else 0
                key = (x["r"]["gid"], x["r"]["t"])
                pair = results.setdefault(key, {})
                pair[x["arm"]] = dict(win=win, act_hp=act_hp, end_act=int(st[ec["act"]]), end_floor=int(st[ec["floor"]]), steps=x["steps"])
                if len(pair) == 2:
                    r = x["r"]
                    buffer.append(dict(gid=r["gid"], t=r["t"], act=r["act"],
                                       **{f"{k}_{c.lower()}": v for c, arm in (("Strike", 0), ("Clumsy", 1)) for k, v in results[key][arm].items()}))
                    del results[key]
                    finished += 1
                load(i, so)
            step += 1
            now = time.time()
            if len(buffer) >= 500:
                flush()
            if now - last > 60:
                last = now
                live = sum(x is not None for x in slot)
                print(f"  {now - t0:6.0f} s  {finished} of {len(todo)} situations  {step * live / (now - t0):,.0f} dec/s", flush=True)
                flush()
    flush()
    print(f"done: {finished} situations in {time.time() - t0:.0f} s", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find")
    f.add_argument("--data", default="data")
    f.add_argument("--index", default="index")
    f.add_argument("--out", default="work/sites")
    f.add_argument("--threads", type=int, default=3)
    f.add_argument("--first", type=int, default=0)
    f.add_argument("--last", type=int, default=None)
    r = sub.add_parser("run")
    r.add_argument("--data", default="data")
    r.add_argument("--sites", default="work/sites")
    r.add_argument("--out", default="work/pairs")
    r.add_argument("--ckpt", default="pi3c10.pt")
    r.add_argument("--per-act", type=int, default=10000)
    r.add_argument("--envs", type=int, default=768)
    r.add_argument("--buckets", type=int, default=8)
    r.add_argument("--threads", type=int, default=4)
    r.add_argument("--device", default="cuda")
    a = ap.parse_args()
    {"find": find, "run": run}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
