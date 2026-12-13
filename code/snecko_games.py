"""STS-71, the games behind the ad-hoc study "Snecko Eye: the draw or the random costs?" (snecko_study.py builds it).

A published game is its seed plus its actions, so any position in it can be rebuilt and played on several times. At a
chosen position each copy gets one arm (nothing / +2 draw / Confused / both = Snecko Eye; engine patch in
sts/engine-patches/patch_snecko_study.py) and the same public network plays on.

    python snecko_games.py find --data data --index index --out work/sites --parts 20
    # needs the patched sts_env first on PYTHONPATH, torch and python/ of the Apotheosis repo at v1.2.0
    python snecko_games.py run --data data --sites work/sites --ckpt pi3c10.pt --out work/fights --mode fight --n 10000
    python snecko_games.py run ... --out work/runs --mode run --n 4000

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

ARMS = ("none", "draw", "confuse", "full", "draw_relic")
SKIP = 240


# ---- find ----

def find(a) -> None:
    from sts_trace import Trace

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for p in sorted(x.name for x in Path(a.data).glob("p*") if x.is_dir())[: a.parts]:
        tr = Trace(f"{a.data}/{p}")
        games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
        games = games.select("game", (int(p[1:]) * 10000 + pl.col("i").cast(pl.Int64)).alias("gid"), "seed")
        boss_relic = tr.manifest["enums"]["decision_kind"].index("BOSS_RELIC")
        dec = tr.decisions(["game", "t", "kind", "act", "floor", "in_combat", "action", "hp", "max_hp"])
        dec = dec.join(games, on="game").with_columns(pl.col("act", "floor").cast(pl.Int32))

        fights = pl.read_parquet(f"{a.index}/fights/{p}.parquet", columns=["gid", "floor", "room", "encounter"])
        fights = fights.filter(pl.col("room").cast(pl.String).is_in(["ELITE", "BOSS"])).unique(["gid", "floor"], keep="first")
        fights = fights.with_columns(pl.col("gid").cast(pl.Int64), pl.col("floor").cast(pl.Int32),
                                     pl.col("room", "encounter").cast(pl.String))
        first = dec.filter(pl.col("in_combat")).group_by("gid", "floor").agg(pl.col("t").min().alias("t0"))
        pre = dec.join(first.join(fights, on=["gid", "floor"]).with_columns((pl.col("t0") - 1).alias("t")).drop("floor"),
                       on=["gid", "t"]).filter(~pl.col("in_combat"))
        pre = pre.join(first.join(dec.select("gid", pl.col("t").alias("t0"), pl.col("floor").alias("fight_floor")), on=["gid", "t0"])
                       .select("gid", (pl.col("t0") - 1).alias("t"), "fight_floor"), on=["gid", "t"])

        relic = dec.filter(pl.col("kind") == boss_relic).sort("t").unique(["gid", "act"], keep="first")
        relic = relic.with_columns(room=pl.lit("RELIC"), encounter=pl.lit(None, pl.String), fight_floor=pl.col("floor"))

        cols = ["gid", "seed", "t", "act", "floor", "hp", "max_hp", "action", "room", "encounter", "fight_floor"]
        sites = pl.concat([pre.select(cols), relic.select(cols)])
        if a.took:  # only the boss relic screens where the AI did pick Snecko Eye (screens.parquet of snecko_data.py)
            took = pl.read_parquet(a.took).filter(pl.col("took")).select(pl.col("gid").cast(pl.Int64), pl.col("act").cast(pl.Int32))
            sites = relic.select(cols).join(took, on=["gid", "act"], how="semi")
        # the arms add Snecko Eye (or half of it): leave out positions that already hold it
        held = pl.read_parquet(f"{a.index}/relics/{p}.parquet").filter(pl.col("relic").cast(pl.String) == "Snecko Eye")
        held = held.select(pl.col("gid").cast(pl.Int64), pl.col("first_floor").cast(pl.Int32))
        sites = sites.join(held, on="gid", how="left")
        # a run that picks it at this very screen first holds it on the next floor: not "already held" there
        gap = 0 if a.took else 1
        sites = sites.filter(pl.col("first_floor").is_null() | (pl.col("first_floor") > pl.col("floor") + gap))
        sites = sites.drop("first_floor").with_columns(part=pl.lit(p))
        sites.write_parquet(out / f"{p}.parquet")
        print(f"{p}: {sites.height} positions", flush=True)


# ---- run ----

def kind_of() -> pl.Expr:
    return (pl.when(pl.col("room") == "RELIC").then(pl.format("relic{}", "act"))
            .when(pl.col("encounter") == "The Heart").then(pl.lit("heart"))
            .otherwise(pl.format("{}{}", pl.col("room").str.to_lowercase(), "act")))


def order(sites: pl.DataFrame, mode: str, n: int) -> pl.DataFrame:
    """A fixed random sample, n positions of each kind, in an order where any first part has the kinds in balance."""
    s = sites.with_columns(kind=kind_of())
    if mode == "run":
        s = s.filter(pl.col("kind").is_in(["relic1", "relic2"]))
    else:
        s = s.filter(~pl.col("kind").str.starts_with("relic"))
    s = s.with_columns(pl.struct("gid", "t").hash(seed=71).alias("key")).sort("key")
    s = s.with_columns(pl.int_range(pl.len()).over("kind").alias("rank"))
    return s.filter(pl.col("rank") < n).sort("rank", "kind")


def run(a) -> None:
    import sts_env
    import torch
    from sts_env._native import EnvEpisode
    from sts_train.eval import load_checkpoint
    from sts_train.models import masked_logits

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sites = order(pl.read_parquet(f"{a.sites}/*.parquet"), a.mode, a.n)
    done = set()
    for f in out.glob("*.parquet"):
        done |= set(pl.read_parquet(f, columns=["gid", "t"]).iter_rows())
    todo = [r for r in sites.iter_rows(named=True) if (r["gid"], r["t"]) not in done]
    arms = a.arms.split(",")
    print(f"{sites.height} positions sampled, {len(done)} already played, {len(todo)} to play x {len(arms)} arms", flush=True)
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
    sc = {c: s.col("scalars", c) for c in ("decision_kind", "hp", "act", "floor", "turn", "hand_size")}
    ec = {c: s.col("ep_stats", c) for c in ("heart_killed", "act", "floor")}
    kinds = json.loads((Path(a.data) / "p00" / "manifest.json").read_text())["enums"]["decision_kind"]
    in_fight = {kinds.index(k) for k in ("COMBAT_TURN", "HAND_SELECT", "GRID_SELECT", "CARD_CHOICE")}
    bad = {"replay": 0, "arm": 0}

    def jobs():
        for r in todo:
            ep = EnvEpisode(config, int(r["seed"]))
            for x in logs[r["seed"]][: r["t"]]:
                ep.step(int(x))
            row = ep.observation()["scalars"][0]
            if (int(row[sc["floor"]]), int(row[sc["hp"]])) != (r["floor"], r["hp"]):
                bad["replay"] += 1
                continue
            deck = json.dumps(ep.deck())
            twins = [ep] + [ep.copy() for _ in arms[1:]]
            made = []
            try:
                for arm, e in zip(arms, twins):
                    e.study_snecko(arm)
                    # the published step into the fight; at a boss relic screen, take nothing instead
                    e.step(SKIP if a.mode == "run" else int(r["action"]))
                    made.append((r, arm, e, deck))
            except (ValueError, RuntimeError) as err:
                bad["arm"] += 1
                if bad["arm"] <= 5:
                    print(f"  skipped {r['gid']} t={r['t']}: {err}", flush=True)
                continue
            yield from made

    queue = jobs()
    slot: list = [None] * n
    buffer: list[dict] = []
    finished = 0
    t0 = last = time.time()

    def record(x: dict, **res) -> None:
        r = x["r"]
        buffer.append(dict(gid=r["gid"], t=r["t"], kind=r["kind"], act=r["act"], floor=r["floor"], encounter=r["encounter"],
                           hp_in=r["hp"], max_hp=r["max_hp"], deck=x["deck"], arm=x["arm"], first_hand=x["first_hand"],
                           steps=x["steps"], **res))

    def load(i: int, ring_slot: int) -> None:
        nonlocal finished
        while True:
            job = next(queue, None)
            slot[i] = None
            if job is None:
                return
            r, arm, ep, deck = job
            env.load_episode(i, ep)
            obs = ep.observation()
            for k in names:
                ring[k][ring_slot][i] = obs[k][0]
            row = ring["scalars"][ring_slot][i]
            x = dict(r=r, arm=arm, deck=deck, hp=int(row[sc["hp"]]), turn=0, act_hp=None, steps=0, first_hand=None)
            if a.mode == "fight":
                if int(row[sc["decision_kind"]]) not in in_fight:
                    bad["replay"] += 1
                    continue
                x["first_hand"] = int(row[sc["hand_size"]])
                x["turn"] = int(row[sc["turn"]])
            slot[i] = x
            return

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
                st = ring["ep_stats"][so, i] if ended[i] else None
                win = bool(st[ec["heart_killed"]]) if ended[i] else False
                if a.mode == "fight":
                    over = ended[i] or int(scal[i, sc["decision_kind"]]) not in in_fight or int(scal[i, sc["floor"]]) != x["r"]["fight_floor"]
                    if not over and x["steps"] < 3000:
                        x["hp"] = int(scal[i, sc["hp"]])
                        x["turn"] = int(scal[i, sc["turn"]])
                        continue
                    if ended[i]:
                        died, hp_after = not win, (x["hp"] if win else 0)
                    else:
                        died, hp_after = False, int(scal[i, sc["hp"]])
                    record(x, died=died, stuck=not over, hp_after=hp_after, turns=x["turn"])
                else:
                    if not ended[i]:
                        if x["act_hp"] is None:
                            if int(scal[i, sc["act"]]) > x["r"]["act"] + 1:
                                x["act_hp"] = x["hp"]  # HP after the next act's boss, before its heal
                            else:
                                x["hp"] = int(scal[i, sc["hp"]])
                        continue
                    act_hp = x["act_hp"]
                    if act_hp is None:
                        act_hp = x["hp"] if win else 0
                    record(x, win=win, act_hp=act_hp, end_act=int(st[ec["act"]]), end_floor=int(st[ec["floor"]]))
                finished += 1
                load(i, so)
            step += 1
            now = time.time()
            if len(buffer) >= 2000:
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
    f.add_argument("--out", default="work/sites")
    f.add_argument("--parts", type=int, default=20)
    f.add_argument("--took", help="screens.parquet: keep only the screens where the AI picked Snecko Eye")
    r = sub.add_parser("run")
    r.add_argument("--data", default="data")
    r.add_argument("--sites", default="work/sites")
    r.add_argument("--out", required=True)
    r.add_argument("--mode", choices=("fight", "run"), required=True)
    r.add_argument("--ckpt", default="pi3c10.pt")
    r.add_argument("--n", type=int, default=10000)
    r.add_argument("--arms", default=",".join(ARMS))
    r.add_argument("--envs", type=int, default=512)
    r.add_argument("--buckets", type=int, default=8)
    r.add_argument("--threads", type=int, default=4)
    r.add_argument("--device", default="cuda")
    a = ap.parse_args()
    {"find": find, "run": run}[a.cmd](a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
