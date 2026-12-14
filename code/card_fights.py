"""STS-98: what each card does in each fight, by experiment instead of by correlation.

A position is the choice that enters a fight in a published game, with the card in the deck. From it, the same deck
fights every encounter of the same kind (act and hallway-early, hallway-late, elite or boss), once as it is and once
with one copy of the card removed; the public network plays the fight. Needs the patched engine (elite_pilot_patch.py),
python/ of the Apotheosis repo and, for `find` only, sts-trace on PYTHONPATH.

    python card_fights.py find --data data --index index --out work          # where the published games are
    python card_fights.py run --work work --ckpt pi3c10.pt --out runs/0 --share 0/3     # on the GPU; resumable
    python card_fights.py report --work work --runs runs --out card_fights.json
"""
from __future__ import annotations

import argparse
import json
import time
from collections import Counter
from pathlib import Path

import numpy as np
import polars as pl

CURSES = ("Ascender's Bane", "Clumsy", "Curse of the Bell", "Decay", "Doubt", "Injury", "Necronomicurse", "Normality",
          "Pain", "Parasite", "Pride", "Regret", "Shame", "Writhe")
# the early hallway fights of each act; every other hallway fight is a late one
EARLY = {1: ("Cultist", "Jaw Worm", "2 Louse", "Small Slimes"),
         2: ("Spheric Guardian", "Chosen", "Shell Parasite", "3 Byrds", "2 Thieves"),
         3: ("3 Darklings", "Orb Walker", "3 Shapes")}
BASE = r"\+[0-9]*$"
# where the engine's key for an encounter is not the name in the index
ENGINE_KEY = {"Bronze Automaton": "Automaton", "The Champ": "Champ", "The Collector": "Collector"}


def group_of(act: int, room: str, encounter: str) -> str:
    if room == "MONSTER":
        return f"{act}-early" if encounter in EARLY.get(act, ()) else f"{act}-late"
    return f"{act}-{room.lower()}"


def manifest(path: Path) -> dict:
    return json.loads(path.read_text())


def fight_kinds(kinds: list) -> set:
    return {kinds.index(k) for k in ("COMBAT_TURN", "HAND_SELECT", "GRID_SELECT", "CARD_CHOICE")}


# ---- find ----

def card_ids() -> dict:
    """The game's card name -> the engine's card id."""
    from sts_trace import narrate
    out = {}
    for i in range(1, 2000):
        try:
            raw = narrate.raw_name("card", i)
        except (IndexError, KeyError, ValueError):
            break
        out.setdefault(narrate.display("card", raw), raw)
    return out


def find(a) -> None:
    from sts_trace import Trace

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "manifest.json").write_text((Path(a.data) / "p00" / "manifest.json").read_text())
    kinds = manifest(out / "manifest.json")["enums"]["decision_kind"]
    ids = card_ids()
    held_count: Counter = Counter()  # (group, card)
    members: dict[str, set] = {}
    found, logs = [], []
    cards: list[str] = []
    for n in range(a.parts):
        p = f"p{n:02d}"
        fights = pl.read_parquet(f"{a.index}/fights/{p}.parquet",
                                 columns=["gid", "floor", "act", "room", "encounter", "hp_after"])
        fights = fights.with_columns(pl.col("room", "encounter").cast(pl.String), pl.col("floor", "act").cast(pl.Int32),
                                     pl.col("gid").cast(pl.Int64)).filter(pl.col("room") != "EVENT")
        kind_of = fights.select("act", "room", "encounter").unique()
        kind_of = kind_of.with_columns(group=pl.Series([group_of(*r) for r in kind_of.iter_rows()]))
        fights = fights.join(kind_of, on=["act", "room", "encounter"])
        for g, e in kind_of.select("group", "encounter").iter_rows():
            members.setdefault(g, set()).add(e)
        dc = pl.read_parquet(f"{a.index}/deck_changes/{p}.parquet")
        dc = dc.with_columns(pl.col("card").cast(pl.String).str.replace(BASE, ""), pl.col("floor").cast(pl.Int32),
                             pl.col("gid").cast(pl.Int64)).filter(~pl.col("card").is_in(CURSES))
        if not cards:
            cards = sorted(set(dc["card"].unique().to_list()))
            missing = [c for c in cards if c not in ids]
            assert not missing, f"no engine id for {missing}"
        # a floor's own reward lands on the next floor, so changes up to and including this floor are the deck before it
        dc = dc.sort("gid", "card", "floor").with_columns(copies=pl.col("delta").cum_sum().over("gid", "card"))
        picked = []
        for g in sorted(members):
            need = {c: a.n - held_count[g, c] for c in cards if held_count[g, c] < a.n}
            if not need:
                continue
            here = fights.filter(pl.col("group") == g).select("gid", "floor", "encounter", "hp_after").sort("floor")
            here = here.with_columns(key=pl.struct("gid", "floor").hash(seed=98))
            wanted = dc.filter(pl.col("card").is_in(list(need))).rename({"floor": "at"}).sort("at")
            # the deck's copies of each wanted card at each fight of this kind
            held = here.join(wanted.select("gid", "card").unique(), on="gid").sort("floor")
            held = held.join_asof(wanted, left_on="floor", right_on="at", by=["gid", "card"], strategy="backward")
            held = held.filter(pl.col("copies") > 0).sort("card", "key")
            take = pl.concat([x.head(need[c]) for (c,), x in held.group_by("card", maintain_order=True)]) if held.height else held
            if not take.height:
                continue
            held_count.update({(g, c): k for c, k in take.group_by("card").len().iter_rows()})
            picked.append(take.group_by("gid", "floor", "encounter", "hp_after").agg(pl.col("card").sort().alias("cards"))
                          .with_columns(group=pl.lit(g)))
        if picked:
            sites = pl.concat(picked)
            tr = Trace(f"{a.data}/{p}")
            games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
            games = games.select("game", (n * 10000 + pl.col("i").cast(pl.Int64)).alias("gid"), "seed")
            dec = tr.decisions(["game", "t", "kind", "floor"]).with_columns(pl.col("floor").cast(pl.Int32))
            first = dec.filter(pl.col("kind").is_in(list(fight_kinds(kinds)))).group_by("game", "floor").agg(pl.col("t").min())
            sites = sites.join(games, on="gid").join(first, on=["game", "floor"])
            found.append(sites.select("gid", "seed", "t", "floor", "group", "encounter", "hp_after", "cards"))
            last = sites.group_by("seed").agg(pl.col("t").max())
            log = pl.scan_parquet(f"{a.data}/{p}/games.parquet").filter(pl.col("seed").is_in(last["seed"].to_list()))
            log = log.select("seed", "actions").collect().join(last, on="seed")
            logs.append(log.select("seed", pl.col("actions").list.head(pl.col("t"))))
        full = sum(v >= a.n for v in held_count.values())
        print(f"{p}: {sum(held_count.values()):,} card positions; {full} of {len(members) * len(cards)} full", flush=True)
    sites = pl.concat(found).sort("group", "gid", "floor")
    sites.write_parquet(out / "sites.parquet")
    pl.concat(logs).group_by("seed").agg(pl.col("actions").sort_by(pl.col("actions").list.len()).last()).write_parquet(
        out / "logs.parquet", compression="zstd")
    meta = {"members": {g: sorted(v) for g, v in members.items()}, "ids": {c: ids[c] for c in cards}}
    (out / "meta.json").write_text(json.dumps(meta, indent=1))
    fights_n = sum(len(members[g]) * (1 + len(c)) for g, c in sites.select("group", "cards").iter_rows())
    print(f"{sites.height:,} positions, {sum(held_count.values()):,} card positions, {fights_n:,} fights to play")


# ---- run ----

def force(e, group: str, encounter: str) -> None:
    act, kind = group.split("-")
    encounter = ENGINE_KEY.get(encounter, encounter)
    if act == "4":
        return
    if kind == "boss":
        e.set_act_boss(encounter)
    elif kind == "elite":
        e.set_next_elites([encounter])
    else:
        e.set_next_monsters([encounter])


def run(a) -> None:
    import sts_env
    import torch
    from sts_env._native import EnvEpisode
    from sts_train.eval import load_checkpoint
    from sts_train.models import masked_logits

    work, out = Path(a.work), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    meta = json.loads((work / "meta.json").read_text())
    ids, members = meta["ids"], meta["members"]
    part, parts = (int(x) for x in a.share.split("/"))
    sites = pl.read_parquet(work / "sites.parquet")
    sites = sites.filter(pl.struct("gid", "floor").hash(seed=5) % parts == part).sort(pl.struct("gid", "floor").hash(seed=6))
    logs = {s: np.asarray(x, dtype=np.int32) for s, x in pl.read_parquet(work / "logs.parquet")
            .filter(pl.col("seed").is_in(sites["seed"].unique().to_list())).iter_rows()}
    done = set()
    for f in out.glob("*.parquet"):
        done |= set(pl.read_parquet(f, columns=["gid", "floor", "encounter", "cut"]).iter_rows())
    man = manifest(work / "manifest.json")
    config, kinds = man["env_config"], man["enums"]["decision_kind"]
    in_fight = fight_kinds(kinds)
    device = torch.device("cuda")
    agent, tables, _, _ = load_checkpoint(a.ckpt, device)
    if hasattr(agent, "amp"):
        agent.amp = False
    agent.buckets = a.buckets
    names = list(dict.fromkeys(tables + ["mask"]))
    env = sts_env.VecEnv(a.envs, a.threads, seed=0, config=config)
    s = env.schema()
    ring = env.alloc_ring(2)
    env.reset(0)
    sc = {c: s.col("scalars", c) for c in ("decision_kind", "hp", "max_hp", "floor", "turn")}
    heart = s.col("ep_stats", "heart_killed")
    bad: Counter = Counter()

    def jobs():
        for r in sites.iter_rows(named=True):
            arms = [(e, c) for e in members[r["group"]] for c in ["", *r["cards"]]]
            if r["gid"] % a.check_every == 0:
                arms.append(("asis", ""))  # nothing forced: should end as the published game did
            arms = [x for x in arms if (r["gid"], r["floor"], *x) not in done]
            if not arms:
                continue
            log = logs[r["seed"]]
            ep = EnvEpisode(config, int(r["seed"]))
            try:
                for x in log[: r["t"] - 1]:
                    ep.step(int(x))
            except (ValueError, RuntimeError) as err:
                bad[f"replay {type(err).__name__}"] += 1
                continue
            row = ep.observation()["scalars"][0]
            if int(row[sc["floor"]]) != r["floor"] - 1 or int(row[sc["decision_kind"]]) == kinds.index("COMBAT_TURN"):
                bad["replay"] += 1
                continue
            deck = [c["id"] for c in ep.deck()]
            for encounter, cut in arms:
                e = ep.copy()
                try:
                    if cut:
                        e.remove_card(deck.index(ids[cut]))
                        e.settle()
                    if encounter != "asis":
                        force(e, r["group"], encounter)
                    e.step(int(log[r["t"] - 1]))
                    row = e.observation()["scalars"][0]
                    if int(row[sc["decision_kind"]]) not in in_fight:
                        bad["no fight"] += 1
                        continue
                except (ValueError, RuntimeError) as err:
                    bad[f"{r['group']} {encounter} {cut}: {str(err)[:60]}"] += 1
                    continue
                yield dict(gid=r["gid"], floor=r["floor"], group=r["group"], encounter=encounter, cut=cut,
                           orig=r["encounter"], hp_after=r["hp_after"], at=int(row[sc["floor"]]),
                           hp_in=int(row[sc["hp"]]), max_hp=int(row[sc["max_hp"]]), hp=int(row[sc["hp"]]), turns=0), e

    queue = jobs()
    slot: list = [None] * a.envs
    buffer: list[dict] = []
    finished = 0
    t0 = last = time.time()

    def load(i: int, ring_slot: int) -> None:
        job = next(queue, None)
        slot[i] = None
        if job is None:
            return
        slot[i], ep = job
        env.load_episode(i, ep)
        obs = ep.observation()
        for name in names:
            ring[name][ring_slot][i] = obs[name][0]

    def flush() -> None:
        if buffer:
            tmp = out / "writing.tmp"
            pl.DataFrame(buffer).write_parquet(tmp, compression="zstd")
            tmp.rename(out / f"{int(time.time() * 1000)}.parquet")  # never a half-written file to copy back
            buffer.clear()

    for i in range(a.envs):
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
            kind, hp, floor, turn = (scal[:, sc[c]].tolist() for c in ("decision_kind", "hp", "floor", "turn"))
            for i, x in enumerate(slot):
                if x is None:
                    continue
                # a new floor without leaving the fight kinds is Act 3's second boss: the first one is over
                if not ended[i] and int(kind[i]) in in_fight and int(floor[i]) == x["at"]:
                    x["hp"], x["turns"] = int(hp[i]), int(turn[i])
                    continue
                if ended[i]:
                    won = bool(ring["ep_stats"][so, i][heart])
                    out_hp, died = (x["hp"], False) if won else (0, True)
                else:
                    out_hp, died = int(hp[i]), False
                buffer.append(dict(x, hp=out_hp, died=died))
                finished += 1
                load(i, so)
            step += 1
            if len(buffer) >= 20000:
                flush()
            if time.time() - last > 60:
                last = time.time()
                flush()
                print(f"  {last - t0:6.0f} s  {finished:,} fights  {finished / (last - t0):,.0f}/s  {sum(bad.values())} problems",
                      flush=True)
    flush()
    print(f"done: {finished:,} fights in {time.time() - t0:.0f} s; problems: {dict(bad.most_common(20))}", flush=True)


# ---- report ----

def mean_se(x: np.ndarray) -> list:
    return [round(float(x.mean()), 4), round(float(x.std(ddof=1) / len(x) ** .5), 4)]


def report(a) -> None:
    meta = json.loads((Path(a.work) / "meta.json").read_text())
    runs = pl.scan_parquet(f"{a.runs}/**/*.parquet").collect()
    runs = runs.with_columns(lost=100 * (pl.col("hp_in") - pl.col("hp")) / pl.col("max_hp"),
                             dead=100 * pl.col("died").cast(pl.Float64))
    sites = pl.read_parquet(Path(a.work) / "sites.parquet")
    asis = runs.filter((pl.col("encounter") == "asis") & pl.col("hp_after").is_not_null())  # none after the Heart
    check = {g: {"n": x.height, "same_hp": round((x["hp"] == x["hp_after"]).mean(), 4),
                 "mean_hp_diff": round((x["hp"] - x["hp_after"]).mean(), 3)}
             for (g,), x in asis.group_by("group")}
    out: dict = {"fights": runs.height, "check": dict(sorted(check.items())), "cards": {}}
    for g, encounters in sorted(meta["members"].items()):
        r = runs.filter((pl.col("group") == g) & (pl.col("encounter") != "asis"))
        base = r.filter(pl.col("cut") == "").select("gid", "floor", "encounter", "lost", "dead")
        pair = r.filter(pl.col("cut") != "").join(base, on=["gid", "floor", "encounter"], suffix="_with")
        # with the card minus without it: positive = the card costs HP (the guides' sign)
        pair = pair.select("gid", "floor", "cut", "encounter", d=pl.col("lost_with") - pl.col("lost"),
                           k=pl.col("dead_with") - pl.col("dead"))
        for (card,), x in pair.group_by("cut"):
            d = x.pivot(on="encounter", index=["gid", "floor"], values="d").drop_nulls()
            k = x.pivot(on="encounter", index=["gid", "floor"], values="k").drop_nulls()
            if d.height < a.least or any(e not in d.columns for e in encounters):
                continue
            d, k = d.sort("gid", "floor").select(encounters).to_numpy(), k.sort("gid", "floor").select(encounters).to_numpy()
            for i, e in enumerate(encounters):
                v = {"group": g, "n": len(d), "lost": mean_se(d[:, i]), "dead": mean_se(k[:, i])}
                if len(encounters) > 1:
                    v["extra"] = mean_se(d[:, i] - np.delete(d, i, 1).mean(1))
                out["cards"].setdefault(e, {})[card] = v
    Path(a.out).write_text(json.dumps(out))
    print(f"{runs.height:,} fights; {len(out['cards'])} encounters")
    for g, v in out["check"].items():
        print(f"  {g:8s} unforced vs published: n={v['n']:6d} same HP {v['same_hp']:.3f} mean diff {v['mean_hp_diff']:+.2f}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("find")
    f.add_argument("--data", default="data")
    f.add_argument("--index", default="index")
    f.add_argument("--out", default="work")
    f.add_argument("--n", type=int, default=1000, help="positions per card and kind of fight")
    f.add_argument("--parts", type=int, default=60)
    r = sub.add_parser("run")
    r.add_argument("--work", default="work")
    r.add_argument("--ckpt", default="pi3c10.pt")
    r.add_argument("--out", required=True)
    r.add_argument("--share", default="0/1", help="i/n: which of n processes this is")
    r.add_argument("--envs", type=int, default=1024)
    r.add_argument("--buckets", type=int, default=8)
    r.add_argument("--threads", type=int, default=6)
    r.add_argument("--check-every", type=int, default=50, help="replay unforced for every Nth game id")
    g = sub.add_parser("report")
    g.add_argument("--work", default="work")
    g.add_argument("--runs", default="runs")
    g.add_argument("--out", default="card_fights.json")
    g.add_argument("--least", type=int, default=300, help="positions before a card is reported")
    a = ap.parse_args()
    {"find": find, "run": run, "report": report}[a.cmd](a)


if __name__ == "__main__":
    main()
