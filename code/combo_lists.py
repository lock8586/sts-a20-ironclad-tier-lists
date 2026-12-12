"""STS-67: card+relic and relic+relic pairs, from the sums the card and relic guides already made (needs duckdb + numpy,
about 2 GB). Nothing is re-read from the games.

    python combo_lists.py --db offers/offers.duckdb --cards <extract.py output> --relics <relic_extract.py output> --out pairs.json

"X offered while already holding Y" is a random comparison (the offer of X is the game's RNG). A pair has two pickup
orders, which are measured separately and then averaged by precision:

    synergy = value of X once you hold Y - value of X without Y (scaled to the runs Y still loses)

both "per time X is taken", in extra Heart wins per 100 runs. `alone` is each half's ordinary tier-list value on the same
scale, so `together` = alone A + alone B + synergy. Only relics offered at random as elite / chest or boss relics are
used (shop relics are bought by choice), and relics are compared only among runs still able to be offered them.
An order counts only if the AI takes X at least MIN_TAKE of the time with and without Y, on MIN_SYN+ offers each way.
Scores are pulled toward zero by their noise (empirical Bayes), and `half0` / `half1` are the same number from two
halves of the games, for checking.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import duckdb
import numpy as np

import card_guides
import relic_guides

MIN_SYN, MIN_TAKE = 20000, .25


def per_take(full: dict, take_y: np.ndarray, take_n: np.ndarray) -> tuple:
    """(synergy per taken copy, its variance, value with Y per taken copy, usable) from a held_effects() result."""
    with np.errstate(all="ignore"):
        k = full["y"]["loss"] / full["n"]["loss"]
        with_y = full["y"]["extra"] / take_y
        d = with_y - k * full["n"]["extra"] / take_n
        v = full["y"]["var"] / take_y ** 2 + k * k * full["n"]["var"] / take_n ** 2
        ok = ((full["y"]["n"] >= MIN_SYN) & (full["n"]["n"] >= MIN_SYN) & (take_y >= MIN_TAKE) & (take_n >= MIN_TAKE)
              & np.isfinite(d) & np.isfinite(v) & (v > 0))
    return d, v, with_y, ok


def card_orders(folder: str):
    """X = a card reward, Y = a held relic."""
    w = card_guides.load_work(folder)
    ests = [card_guides.held_effects(w["syn"], h) for h in ((0, 1), (0,), (1,))]
    t = {k: sum(v[k] for v in w["syn"].values()) for k in ("tx", "nx", "txh", "nxh")}
    with np.errstate(all="ignore"):
        take_y = t["txh"] / t["nxh"]
        take_n = (t["tx"][:, None] - t["txh"]) / (t["nx"][:, None] - t["nxh"])
    res = [per_take(e, take_y, take_n) for e in ests]
    d, v, with_y, ok = res[0]
    names = w["cards"] + w["relics"]
    for i, x in enumerate(w["cards"]):
        for j in range(len(w["cards"]), len(names)):
            if ok[i, j]:
                yield ("card", x), ("relic", names[j]), dict(
                    syn=float(d[i, j]), var=float(v[i, j]), half0=float(res[1][0][i, j]), half1=float(res[2][0][i, j]),
                    n=int(ests[0]["y"]["n"][i, j]), take=float(take_y[i, j]))


def relic_orders(folder: str, lists: dict):
    """X = an elite/chest or boss relic, Y = a held card or relic."""
    w = relic_guides.load(folder)
    names = w["cards"] + w["relics"]
    for source in ("drop", "boss"):
        for pool in sorted(set(w["tier"].values())):
            if (pool == "boss") != (source == "boss") or pool in ("shop", "other"):
                continue
            ids = [r for r in w["relics"] if w["tier"].get(r) == pool]
            groups = [[v for k, v in half.items() if k[:2] == (source, pool)] for half in w["halves"]]
            if not groups[0]:
                continue
            ests = [relic_guides.held_effects(g) for g in (groups[0] + groups[1], groups[0], groups[1])]
            t = {k: sum(s[k] for g in groups for s in g) for k in ("t", "o", "th", "oh")}
            with np.errstate(all="ignore"):
                take_y = t["th"] / t["oh"]
                take_n = (t["t"][:, None] - t["th"]) / (t["o"][:, None] - t["oh"])
            res = [per_take(e, take_y, take_n) for e in ests]
            d, v, with_y, ok = res[0]
            for i, x in enumerate(ids):
                if x not in lists:
                    continue
                for j, y in enumerate(names):
                    if ok[i, j] and y != x:
                        yield ("relic", x), ("card" if j < len(w["cards"]) else "relic", y), dict(
                            syn=float(d[i, j]), var=float(v[i, j]), half0=float(res[1][0][i, j]),
                            half1=float(res[2][0][i, j]), n=int(ests[0]["y"]["n"][i, j]), take=float(take_y[i, j]))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--db", default="offers/offers.duckdb")
    ap.add_argument("--cards", required=True)
    ap.add_argument("--relics", required=True)
    ap.add_argument("--out", default="pairs.json")
    a = ap.parse_args()

    con = duckdb.connect(a.db, read_only=True)
    relics = {**relic_guides.rated(con, "drop"), **relic_guides.rated(con, "boss")}
    if " AS se" not in card_guides.TIERS:
        card_guides.TIERS = card_guides.load_tiers_sql()
    cards = card_guides.lists(con, "reward")
    con.close()
    alone = {("card", n): r["extra"] / r["take"] for n, r in cards.items() if r["take"] >= MIN_TAKE}
    alone.update({("relic", n): r["extra"] / r["take"] for n, r in relics.items() if r["take"] >= MIN_TAKE})

    pairs = defaultdict(list)  # {A, B} -> the orders: (which was held first, estimate)
    for source in (card_orders(a.cards), relic_orders(a.relics, relics)):
        for x, y, est in source:
            # only halves that are rated themselves: cards on the reward list, relics offered at random
            if (x[0] == "card" and x[1] not in cards) or (y[0] == "card" and y[1] not in cards):
                continue
            if (x[0] == "relic" and x[1] not in relics) or (y[0] == "relic" and y[1] not in relics):
                continue
            pairs[tuple(sorted([x, y]))].append((y, est))

    out = []
    for (p, q), orders in pairs.items():
        w = np.array([1 / e["var"] for _, e in orders])
        mean = lambda k: float(sum(wi * e[k] for wi, (_, e) in zip(w, orders)) / w.sum())
        out.append(dict(a=p, b=q, kind="+".join(sorted([p[0], q[0]])), syn=mean("syn"), se=float(w.sum() ** -.5),
                        half0=mean("half0"), half1=mean("half1"), alone_a=alone.get(p), alone_b=alone.get(q),
                        orders=[dict(held=held[1], **e) for held, e in orders]))

    for kind in sorted({r["kind"] for r in out}):
        rows = [r for r in out if r["kind"] == kind]
        s = np.array([r["syn"] for r in rows])
        noise = np.array([r["se"] ** 2 for r in rows])
        # real spread of synergies: what is left after the noise (median-based, so a few big ones do not set it)
        tau2 = max((1.4826 * np.median(np.abs(s - np.median(s)))) ** 2 - np.median(noise), 1e-4)
        for r, v in zip(rows, noise):
            r["score"] = float(r["syn"] * tau2 / (tau2 + v))
            r["clear"] = bool(abs(r["syn"]) >= 4 * r["se"] and r["half0"] * r["half1"] > 0)
        clear = [r for r in rows if r["clear"]]
        print(f"{kind}: {len(rows):,} pairs tested, {len(clear)} clear, real spread {tau2 ** .5:.2f}")
        # held-out check: pick the top and bottom 20 on one half of the games, read them on the other
        for pick, read in (("half0", "half1"), ("half1", "half0")):
            ranked = sorted(rows, key=lambda r: r[pick])
            for label, top in (("top", ranked[-20:]), ("bottom", ranked[:20])):
                print(f"  {label} 20 by {pick}: {np.mean([r[pick] for r in top]):+.2f} there, "
                      f"{np.mean([r[read] for r in top]):+.2f} on the other half")
    Path(a.out).write_text(json.dumps(out), encoding="utf-8")


if __name__ == "__main__":
    main()
