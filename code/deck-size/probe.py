"""STS-107: ask the network about edited states from published games (no new games are played).

Each sampled game is replayed; one card reward screen and one map screen per act are kept (picked at random). Each is
evaluated as it was and with edits:
    num-5 / num+5   only the deck-size number the network is told changes (an impossible state, on purpose)
    strike+1 / +3   real Strikes added to the deck (engine add_card, so relics that act on a new card do)
    strike-1        one plain Strike removed
Card reward screens: probability of skipping (greedy policy, pi3c10). Map screens: win chance (the W head, w_p3c10).

Run:  python probe.py out 100 30 8
(parts, games per part, processes; one file per part, resumable)
"""
import json
import math
import multiprocessing as mp
import os
import random
import sys
from pathlib import Path

sys.path.insert(0, "python")

import numpy as np  # noqa: E402
import polars as pl  # noqa: E402
import sts_env  # noqa: E402
from sts_bridge.net import Net  # noqa: E402
from sts_env._native import EnvEpisode  # noqa: E402

DATA = os.environ.get("STS_DATA", "data")
MODELS = os.environ.get("STS_MODELS", "models")
CARD_REWARD = 10
VARIANTS = ("base", "num-5", "num+5", "strike+1", "strike+3", "strike-1")


def variant(ep, name, col_deck):
    """The observation of `ep` after edit `name`, or None when the edit is not possible."""
    if name.startswith("strike"):
        ep = ep.copy()
        if name == "strike-1":
            plain = [i for i, c in enumerate(ep.deck()) if c["id"] == "Strike_R" and not c["upgrades"] and c["purgeable"]]
            if not plain:
                return None
            ep.remove_card(plain[0])
        else:
            for _ in range(int(name[-1])):
                ep.add_card("Strike_R")
        return ep, ep.observation()
    obs = ep.observation()
    if name.startswith("num"):
        obs = {k: np.array(v) for k, v in obs.items()}
        obs["scalars"][0, col_deck] += int(name[3:])
    return ep, obs


def card_reward(net, ep, col_deck):
    legal = np.flatnonzero(ep.observation()["mask"][0])
    skips, picks = [], []
    for a in legal:
        c = ep.copy()
        n = len(c.inputs())
        c.step(int(a))
        inp = list(c.inputs())[n:]
        if inp and inp[0].startswith("pick"):
            picks.append(int(a))
        elif inp and (inp[0].startswith("skip") or "bowl" in inp[0].lower()):
            skips.append(int(a))
    if not skips or not picks:
        return None
    out = {}
    for name in VARIANTS:
        v = variant(ep, name, col_deck)
        if v is None:
            continue
        obs = v[1]
        logits = np.asarray(net.forward(obs, obs["mask"][0])[0], np.float64).reshape(-1)
        z = logits[picks + skips]
        p = np.exp(z - z.max())
        p /= p.sum()
        out[name] = (float(p[len(picks):].sum()), bool(np.argmax(p) >= len(picks)))
    return out


def map_screen(net, ep, col_deck):
    out = {}
    for name in VARIANTS:
        v = variant(ep, name, col_deck)
        if v is None:
            continue
        obs = v[1]
        z = float(net.forward(obs, obs["mask"][0], stack="macro")[1])
        out[name] = (1 / (1 + math.exp(-z)), False)
    return out


def part(arg):
    d, games, out_dir = arg
    out = Path(out_dir) / f"{d}.parquet"
    if out.exists():
        return d, 0, 0
    cfg = json.loads(Path(f"{DATA}/{d}/manifest.json").read_text())["env_config"]
    schema = sts_env.VecEnv(1, num_threads=1).schema()
    col = {n: schema.col("scalars", n) for n in ("decision_kind", "deck_size", "act", "floor")}
    pi, w = Net.load(f"{MODELS}/pi3c10"), Net.load(f"{MODELS}/w_p3c10")
    g = (pl.read_parquet(f"{DATA}/{d}/games.parquet", columns=["game", "seed", "heart_killed", "complete", "actions"])
         .filter(pl.col("complete")).sort("game").head(games))
    rows, agree, checked = [], 0, 0
    rng = random.Random(int(d[1:]))
    for i, (_, seed, won, _, actions) in enumerate(g.iter_rows()):
        ep = EnvEpisode(cfg, int(seed))
        kept, seen = {}, {}
        for a in actions:
            obs = ep.observation()
            s = obs["scalars"][0]
            kind = None
            if int(s[col["decision_kind"]]) == CARD_REWARD:
                kind = "reward"
            elif w.map_screen(obs, obs["mask"][0]):
                kind = "map"
            if kind:
                key = (kind, int(s[col["act"]]))
                seen[key] = seen.get(key, 0) + 1
                if rng.random() < 1 / seen[key]:  # one screen per kind and act, uniform
                    kept[key] = (ep.copy(), int(s[col["floor"]]), int(s[col["deck_size"]]), int(a))
            ep.step(int(a))
        for (kind, act), (state, floor, deck, played) in kept.items():
            if kind == "reward":
                res = card_reward(pi, state, col["deck_size"])
                o = state.observation()
                logits = np.asarray(pi.forward(o, o["mask"][0])[0]).reshape(-1)
                agree += int(np.argmax(np.where(o["mask"][0], logits, -1e30))) == played
                checked += 1
            else:
                res = map_screen(w, state, col["deck_size"])
            for name, (value, top_skip) in (res or {}).items():
                rows.append((d, i, kind, act, floor, deck, name, value, top_skip, bool(won)))
    pl.DataFrame(rows, orient="row", schema=["part", "game", "kind", "act", "floor", "deck", "variant", "value",
                                             "top_skip", "won"]).write_parquet(out)
    return d, agree, checked


if __name__ == "__main__":
    out_dir, n_parts, games, procs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    parts = sorted(d for d in os.listdir(DATA) if os.path.exists(f"{DATA}/{d}/games.parquet") and os.path.exists(f"{DATA}/{d}/manifest.json"))
    parts = parts[::max(len(parts) // n_parts, 1)][:n_parts]
    with mp.get_context("spawn").Pool(procs) as pool:
        for d, agree, checked in pool.imap_unordered(part, [(d, games, out_dir) for d in parts]):
            print(f"{d}: network's move = recorded move on {agree}/{checked} reward screens", flush=True)
    print("done", flush=True)
