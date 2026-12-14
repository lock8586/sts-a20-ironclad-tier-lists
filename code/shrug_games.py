"""STS-80 (CW-12), the controlled half: the same position played on with more or fewer Shrug It Offs.

A position is a combat card reward where the AI took Shrug It Off. Each arm replays the published game up to and
including that pick, then edits the deck so that it holds `extra` more copies than before the reward (0 = as if
skipped, 1 = as published), and the public network plays on with the same seed.

    python shrug_games.py find --data data --index index --out sts80/sites --parts 40
    # needs sts_env, python/ of the Apotheosis repo (v1.2.0) and sts-trace on PYTHONPATH
    python shrug_games.py run --data data --sites sts80/sites --ckpt pi3c10.pt --out sts80/runs

`run` can be stopped at any time; started again it skips the positions already played.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import polars as pl

CARD = "Shrug It Off"
ARMS = (0, 1, 2, 4, 8)
BASE = r"\+[0-9]*$"


# ---- find ----

def find(a) -> None:
    from sts_trace import Trace

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for n in range(a.parts):
        p = f"p{n:02d}"
        rew = pl.read_parquet(f"{a.index}/card_rewards/{p}.parquet", columns=["gid", "floor", "act", "room", "choice"])
        rew = rew.with_columns(pl.col("room", "choice").cast(pl.String))
        rew = rew.filter(pl.col("room").is_in(["MONSTER", "ELITE", "BOSS"]) & (pl.col("choice").str.replace(BASE, "") == CARD))
        dc = pl.read_parquet(f"{a.index}/deck_changes/{p}.parquet").with_columns(pl.col("card").cast(pl.String).str.replace(BASE, ""))
        dc = dc.filter(pl.col("card").is_in([CARD, "Corruption"]))
        # a floor's own reward lands on the next floor, so changes up to and including this floor are the deck before it
        held = rew.select("gid", "floor").unique().join(dc.rename({"floor": "at"}), on="gid").filter(pl.col("at") <= pl.col("floor"))
        held = held.group_by("gid", "floor").agg(
            pl.col("delta").filter(pl.col("card") == CARD).sum().alias("k"),
            (pl.col("delta").filter(pl.col("card") == "Corruption").sum() > 0).alias("corr"))
        sites = rew.join(held, on=["gid", "floor"], how="left").with_columns(pl.col("k").fill_null(0), pl.col("corr").fill_null(False))

        tr = Trace(f"{a.data}/{p}")
        games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
        games = games.select("game", (n * 10000 + pl.col("i").cast(pl.Int64)).alias("gid"), "seed")
        kind = tr.manifest["enums"]["decision_kind"].index("CARD_REWARD")
        dec = tr.decisions(["game", "t", "kind", "floor", "action", "hp", "max_hp"]).filter(pl.col("kind") == kind)
        dec = dec.join(games, on="game").with_columns(pl.col("floor").cast(pl.Int32))
        # the floor's last pick on a card reward screen; `run` checks that this step really adds the card
        dec = dec.filter(pl.col("action") != 240).sort("t").unique(["gid", "floor"], keep="last")
        sites = sites.with_columns(pl.col("gid").cast(pl.Int64), pl.col("floor").cast(pl.Int32), pl.col("act").cast(pl.Int32))
        sites = sites.unique(["gid", "floor"], keep="first").join(dec.select("gid", "floor", "seed", "t", "action", "hp", "max_hp"),
                                                                 on=["gid", "floor"])
        sites = sites.select("gid", "seed", "t", "act", "floor", "room", "hp", "max_hp", "action", "k", "corr").with_columns(part=pl.lit(p))
        sites.write_parquet(out / f"{p}.parquet")
        print(f"{p}: {sites.height} positions, {sites['corr'].sum()} with Corruption", flush=True)


# ---- run ----

def order(sites: pl.DataFrame, n_corr: int, n_plain: int) -> pl.DataFrame:
    """A fixed random sample of each side, in an order where any first part has both sides in proportion."""
    s = sites.with_columns(pl.struct("gid", "t").hash(seed=80).alias("key")).sort("key")
    s = s.with_columns(pl.int_range(pl.len()).over("corr").alias("rank"))
    s = s.filter(pl.col("rank") < pl.when(pl.col("corr")).then(n_corr).otherwise(n_plain))
    return s.with_columns((pl.col("rank") / pl.when(pl.col("corr")).then(n_corr).otherwise(n_plain)).alias("at")).sort("at", "corr")


def edit(ep, extra: int, before: list) -> None:
    """Takes the deck from "as published" (one more copy than `before`) to `extra` more copies than `before`."""
    mine = lambda: [(i, c) for i, c in enumerate(ep.deck()) if c["id"] == CARD]
    new = list(mine())
    for c in before:  # the copy the reward added is the one left after matching off what was there
        for j, (_, d) in enumerate(new):
            if d["upgrades"] == c["upgrades"]:
                new.pop(j)
                break
    assert len(new) == 1, f"reward added {len(new)} copies"
    index, got = new[0]
    if extra == 0:
        ep.remove_card(index)
    else:
        for _ in range(extra - 1):
            ep.add_card(CARD, got["upgrades"])
    ep.settle()


def run(a) -> None:
    import sts_env
    import torch
    from sts_env._native import EnvEpisode
    from sts_train.eval import load_checkpoint
    from sts_train.models import masked_logits

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sites = order(pl.read_parquet(f"{a.sites}/*.parquet"), a.n_corr, a.n_plain)
    done = set()
    for f in out.glob("*.parquet"):
        done |= set(pl.read_parquet(f, columns=["gid", "t", "extra"]).iter_rows())
    arms = [int(x) for x in a.arms.split(",")]
    lo, hi = (int(x) for x in a.share.split(":"))  # which hundredths of the positions this machine plays
    todo = [r for r in sites.iter_rows(named=True)
            if lo <= r["key"] % 100 < hi and any((r["gid"], r["t"], x) not in done for x in arms)]
    print(f"{sites.height} positions sampled, {len(done)} games already played, {len(todo)} to play x {len(arms)} arms", flush=True)
    if not todo:
        return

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

    n = min(a.envs, len(arms) * len(todo))
    env = sts_env.VecEnv(n, a.threads, seed=0, config=config)
    s = env.schema()
    ring = env.alloc_ring(2)
    env.reset(0)
    sc = {c: s.col("scalars", c) for c in ("decision_kind", "hp", "floor", "turn")}
    ec = {c: s.col("ep_stats", c) for c in ("heart_killed", "act", "floor")}
    kinds = json.loads((Path(a.data) / "p00" / "manifest.json").read_text())["enums"]["decision_kind"]
    in_fight = {kinds.index(k) for k in ("COMBAT_TURN", "HAND_SELECT", "GRID_SELECT", "CARD_CHOICE")}
    bad = {"replay": 0, "pick": 0}

    def jobs():
        for r in todo:
            ep = EnvEpisode(config, int(r["seed"]))
            log = logs[r["seed"]]
            for x in log[: r["t"]]:
                ep.step(int(x))
            row = ep.observation()["scalars"][0]
            if (int(row[sc["floor"]]), int(row[sc["hp"]])) != (r["floor"], r["hp"]):
                bad["replay"] += 1
                continue
            before = [c for c in ep.deck() if c["id"] == CARD]
            mine = [x for x in arms if (r["gid"], r["t"], x) not in done]
            twins = [ep] + [ep.copy() for _ in mine[1:]]
            made = []
            try:
                for extra, e in zip(mine, twins):
                    e.step(int(r["action"]))
                    edit(e, extra, before)
                    deck = e.deck()
                    made.append((r, extra, e, len(before), len(deck), any(c["id"] == "Corruption" for c in deck)))
            except (AssertionError, ValueError, RuntimeError) as err:
                bad["pick"] += 1
                if bad["pick"] <= 5:
                    print(f"  skipped {r['gid']} t={r['t']}: {err}", flush=True)
                continue
            yield from made

    queue = jobs()
    slot: list = [None] * n
    buffer: list[dict] = []
    finished = 0
    t0 = last = time.time()

    def load(i: int, ring_slot: int) -> None:
        job = next(queue, None)
        slot[i] = None
        if job is None:
            return
        r, extra, ep, k, deck_size, corr = job
        env.load_episode(i, ep)
        obs = ep.observation()
        for name in names:
            ring[name][ring_slot][i] = obs[name][0]
        slot[i] = dict(r=r, extra=extra, k=k, deck_size=deck_size, corr=corr, steps=0, fight=None, fights=[])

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
            obs = {name: torch.from_numpy(ring[name][si]).to(device, non_blocking=True) for name in names}
            action = masked_logits(agent(obs)[0], obs["mask"]).argmax(-1).to(torch.int32).cpu().numpy()
            env.step(action, so)
            ended = (ring["terminated"][so] | ring["truncated"][so]).astype(bool)
            scal = ring["scalars"][so]
            for i, x in enumerate(slot):
                if x is None:
                    continue
                x["steps"] += 1
                kind, hp = int(scal[i, sc["decision_kind"]]), int(scal[i, sc["hp"]])
                if not ended[i]:
                    if kind in in_fight:
                        if x["fight"] is None:  # [floor, HP going in, HP now, turn]
                            x["fight"] = [int(scal[i, sc["floor"]]), hp, hp, 0]
                        x["fight"][2:] = [hp, int(scal[i, sc["turn"]])]
                    elif x["fight"] is not None:
                        f, x["fight"] = x["fight"], None
                        x["fights"].append([f[0], f[1], hp, f[3]])
                    continue
                st = ring["ep_stats"][so, i]
                win = bool(st[ec["heart_killed"]])
                if x["fight"] is not None:
                    f = x["fight"]
                    x["fights"].append([f[0], f[1], f[2] if win else 0, f[3]])
                r = x["r"]
                buffer.append(dict(gid=r["gid"], t=r["t"], act=r["act"], floor=r["floor"], room=r["room"], hp=r["hp"],
                                   max_hp=r["max_hp"], k=x["k"], corr=r["corr"], extra=x["extra"], deck_size=x["deck_size"],
                                   corr_in_deck=x["corr"], win=win, end_act=int(st[ec["act"]]), end_floor=int(st[ec["floor"]]),
                                   truncated=bool(ring["truncated"][so][i]), steps=x["steps"],
                                   fight_floor=[f[0] for f in x["fights"]], hp_in=[f[1] for f in x["fights"]],
                                   hp_out=[f[2] for f in x["fights"]], turns=[f[3] for f in x["fights"]]))
                finished += 1
                load(i, so)
            step += 1
            now = time.time()
            if len(buffer) >= 1000:
                flush()
            if now - last > 60:
                last = now
                live = sum(x is not None for x in slot)
                print(f"  {now - t0:6.0f} s  {finished} of {len(todo) * len(arms)} games  {step * live / (now - t0):,.0f} dec/s  {bad}", flush=True)
                flush()
    flush()
    print(f"done: {finished} games in {time.time() - t0:.0f} s, {bad}", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find")
    f.add_argument("--data", default="data")
    f.add_argument("--index", default="index")
    f.add_argument("--out", default="sts80/sites")
    f.add_argument("--parts", type=int, default=40)
    r = sub.add_parser("run")
    r.add_argument("--data", default="data")
    r.add_argument("--sites", default="sts80/sites")
    r.add_argument("--out", required=True)
    r.add_argument("--ckpt", default="pi3c10.pt")
    r.add_argument("--n-corr", type=int, default=8000)
    r.add_argument("--n-plain", type=int, default=4000)
    r.add_argument("--arms", default=",".join(map(str, ARMS)))
    r.add_argument("--share", default="0:100", help="lo:hi, to split the run across machines")
    r.add_argument("--envs", type=int, default=512)
    r.add_argument("--buckets", type=int, default=8)
    r.add_argument("--threads", type=int, default=6)
    r.add_argument("--device", default="cuda")
    a = ap.parse_args()
    {"find": find, "run": run}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
