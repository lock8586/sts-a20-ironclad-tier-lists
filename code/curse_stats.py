"""STS-147: adds up the curse_extract.py parts into results.json (small; this is what curse_guides.py reads).

    python curse_stats.py work results.json

Effect = Heart kills per 100 runs against no-curse runs in the same cell (floor x hp quarter x deck band x gold band),
the public method: d(s) = win rate(treated) - win rate(control), weight n1*n0/(n1+n0), SE from the same weights."""
from __future__ import annotations

import json
import pickle
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

MIN_HOLD = 300


def load(work: str) -> dict:
    tabs: dict = {}
    names = None
    items: dict = {}
    for f in sorted(Path(work).glob("p*.pkl")):
        t = pickle.load(open(f, "rb"))
        names = t["names"]
        for k, v in t["item"].items():
            a = items.get(k)
            if a is None:
                items[k] = {kk: (np.array(vv, dtype=np.float64) if kk in ("hn", "hw") else vv) for kk, vv in v.items()}
            else:
                for kk in ("n", "w"):
                    a[kk] += v[kk]
                a["hn"] += v["hn"]
                a["hw"] += v["hw"]
        for k, v in t.items():
            if k in ("item", "names"):
                continue
            d = tabs.setdefault(k, {c: [] for c in v})
            for c, arr in v.items():
                d[c].append(np.asarray(arr))
    for k, d in tabs.items():
        for c in d:
            d[c] = np.concatenate(d[c])
    tabs["item"], tabs["names"] = items, names
    return tabs


def rows(d: dict, keys: list[str], vals: list[str]) -> dict:
    """group-by sum over a column dict"""
    out: dict = defaultdict(lambda: np.zeros(len(vals)))
    cols = [d[k].tolist() for k in keys]
    vs = [d[v].astype(np.float64) for v in vals]
    for i, key in enumerate(zip(*cols)):
        out[key] += np.array([v[i] for v in vs])
    return out


def effect(treated: dict, ctrl: dict, floor_ok=None, ctrl_one=None) -> tuple[float, float, int]:
    """treated {cell: (n, w)}, ctrl {cell: (n, w)} -> (points per 100 runs, SE, runs). cell[0] is the floor."""
    num = den = var = 0.0
    n_all = 0
    for cell, (n1, w1) in treated.items():
        c = ctrl.get(cell)
        if c is None and ctrl_one is not None and cell[0] <= 1:
            c = ctrl_one
        if c is None or c[0] == 0 or n1 == 0:
            continue
        n0, w0 = c
        wt = n1 * n0 / (n1 + n0)
        p = (w0 + w1) / (n0 + n1)
        num += wt * (w1 / n1 - w0 / n0)
        var += wt * wt * p * (1 - p) * (1 / n1 + 1 / n0)
        den += wt
        n_all += int(n1)
    if den == 0:
        return float("nan"), float("nan"), 0
    return 100 * num / den, 100 * var ** 0.5 / den, n_all


def main() -> None:
    work, outp = sys.argv[1], sys.argv[2]
    T = load(work)
    ctrl = {k: tuple(v) for k, v in rows(T["ctrl"], ["floor", "hpq", "deckb", "goldb"], ["n", "w"]).items()}
    # run start (floor 1): every no-curse run
    f2 = [v for k, v in ctrl.items() if k[0] == 2]
    ctrl_one = (sum(v[0] for v in f2), sum(v[1] for v in f2))
    tr = T["tr"]
    curses = sorted(set(tr["curse"].tolist()))
    res: dict = {"ctrl_start": {"n": ctrl_one[0], "w": ctrl_one[1]}, "curses": {}}
    act = lambda f: 1 if f <= 17 else 2 if f <= 34 else 3 if f <= 51 else 4

    def sub(mask) -> dict:
        d = {k: v[mask] for k, v in tr.items()}
        return {k: tuple(v) for k, v in rows(d, ["floor", "hpq", "deckb", "goldb"], ["n", "w"]).items()}

    def tally(mask) -> dict:
        n = float(tr["n"][mask].sum())
        w = float(tr["w"][mask].sum())
        return {"n": n, "wins": w}

    for c in curses:
        m = tr["curse"] == c
        R: dict = {}
        e, se, n = effect(sub(m), ctrl, ctrl_one=ctrl_one)
        R.update(effect=e, se=se, matched=n, **tally(m))
        # by arrival act
        fl = tr["floor"]
        R["by_act"] = {}
        for a in (1, 2, 3, 4):
            ma = m & np.array([act(int(f)) == a for f in fl])
            if tr["n"][ma].sum() >= 200:
                e, se, n = effect(sub(ma), ctrl, ctrl_one=ctrl_one)
                R["by_act"][a] = {"effect": e, "se": se, "n": n}
        # by source
        R["by_src"] = {}
        for s in sorted(set(tr["src"][m].tolist())):
            ms = m & (tr["src"] == s)
            if tr["n"][ms].sum() >= 300:
                e, se, n = effect(sub(ms), ctrl, ctrl_one=ctrl_one)
                R["by_src"][s] = {"effect": e, "se": se, "n": n}
        # removed or kept; removed splits by how
        R["by_rem"] = {}
        for r in sorted(set(tr["rem"][m].tolist())):
            mr = m & (tr["rem"] == r)
            if tr["n"][mr].sum() >= 300:
                e, se, n = effect(sub(mr), ctrl, ctrl_one=ctrl_one)
                R["by_rem"][r] = {"effect": e, "se": se, "n": n}
        # neutralising relic held when it came
        R["by_neut"] = {}
        for k, name in ((0, "none"), (1, "Omamori"), (2, "Darkstone Periapt"), (3, "Blue Candle"), (4, "Medical Kit"), (5, "Peace Pipe")):
            mn = m & (tr["neut"] == k)
            if tr["n"][mn].sum() >= 300:
                e, se, n = effect(sub(mn), ctrl, ctrl_one=ctrl_one)
                R["by_neut"][name] = {"effect": e, "se": se, "n": n}
        res["curses"][c] = R

    # Neow: the curse is drawn at random, so compare curses within the option taken
    nw = rows(T["neow"], ["neow", "curse"], ["n", "w"])
    res["neow"] = {}
    for opt in sorted({k[0] for k in nw}):
        tot_n = sum(v[0] for k, v in nw.items() if k[0] == opt)
        tot_w = sum(v[1] for k, v in nw.items() if k[0] == opt)
        if tot_n < 2000:
            continue
        p = tot_w / tot_n
        res["neow"][opt] = {"n": tot_n, "p": p, "curses": {}}
        for (o, c), (n1, w1) in nw.items():
            if o != opt or n1 < 100:
                continue
            # curse against all the other curses in the same option
            n0, w0 = tot_n - n1, tot_w - w1
            d = 100 * (w1 / n1 - w0 / n0)
            se = 100 * (p * (1 - p) * (1 / n1 + 1 / n0)) ** 0.5
            res["neow"][opt]["curses"][c] = {"n": n1, "effect": d, "se": se, "rate": 100 * w1 / n1}

    # events: takers against decliners in the same cell
    ev = T["event"]
    ek = rows(ev, ["event", "curse", "act", "hpq", "deckb", "goldb"], ["n", "w"])
    events = sorted({k[0] for k in ek if k[1] != "none"})
    res["events"] = {}
    for e_ in events:
        for c in sorted({k[1] for k in ek if k[0] == e_ and k[1] != "none"}):
            tn = {(k[2], k[3], k[4], k[5]): tuple(v) for k, v in ek.items() if k[0] == e_ and k[1] == c}
            dn = {(k[2], k[3], k[4], k[5]): tuple(v) for k, v in ek.items() if k[0] == e_ and k[1] == "none"}
            ntake = sum(v[0] for v in tn.values())
            if ntake < 500:
                continue
            ndecl = sum(v[0] for v in dn.values())
            e, se, n = effect(tn, dn)
            res["events"].setdefault(e_, {})[c] = {"effect": e, "se": se, "took": ntake, "declined": ndecl}
    # what else the event gave with the curse
    gv = rows(T["gave"], ["event", "curse", "kind", "item"], ["n"])
    res["gave"] = defaultdict(list)
    for (e_, c, kind, item), (n,) in sorted(gv.items(), key=lambda kv: -kv[1][0]):
        if n >= 300 and e_ in res["events"] and c in res["events"][e_]:
            took = res["events"][e_][c]["took"]
            if n / took >= 0.2:
                res["gave"][f"{e_}|{c}"].append({"kind": kind, "item": item, "share": n / took})
    res["gave"] = dict(res["gave"])

    # bosses
    bs = rows(T["boss"], ["curse", "encounter"], ["n", "died", "dmg", "w"])
    res["boss"] = {}
    for (c, b), (n, died, dmg, w) in bs.items():
        if n >= 300:
            res["boss"].setdefault(c, {})[b] = {"n": n, "death": 100 * died / n, "dmg": dmg / n}

    # removal
    rm = rows(T["remove"], ["curse", "how"], ["n", "w", "gap"])
    res["remove"] = defaultdict(dict)
    for (c, how), (n, w, gap) in rm.items():
        res["remove"][c][how] = {"n": n, "rate": 100 * w / n, "gap": (gap / n if how != "kept" else None)}
    res["remove"] = dict(res["remove"])
    bl = rows(T["blocked"], ["relic"], ["n", "w", "curse_missing", "w_missing"])
    res["blocked"] = {k[0]: {"n": v[0], "w": v[1], "missing": v[2], "w_missing": v[3]} for k, v in bl.items()}

    # items: held when the curse came, difference of (win with - win without) against the same on no-curse runs
    cards, relics, pots = T["names"]
    names = cards + relics + pots
    kind = ["card"] * len(cards) + ["relic"] * len(relics) + ["potion"] * len(pots)
    items = T["item"]
    res["items"] = {}
    for c in curses:
        out = []
        for j, nm in enumerate(names):
            num = den = 0.0
            for a in (1, 2, 3):
                A, B = items.get((c, a)), items.get(("none", a))
                if not A or not B:
                    continue
                vs = []
                for X in (A, B):
                    hn, hw = X["hn"][j], X["hw"][j]
                    n0, w0 = X["n"] - hn, X["w"] - hw
                    if hn < MIN_HOLD or n0 < MIN_HOLD:
                        vs = None
                        break
                    p1, p0 = hw / hn, w0 / n0
                    vs.append((p1 - p0, p1 * (1 - p1) / hn + p0 * (1 - p0) / n0))
                if vs is None:
                    continue
                d = vs[0][0] - vs[1][0]
                v = vs[0][1] + vs[1][1]
                num += d / v
                den += 1 / v
            if den > 0:
                se = den ** -0.5
                s = 100 * num / den
                if abs(s) / (100 * se) >= 4:
                    out.append({"item": nm, "kind": kind[j], "syn": s, "se": 100 * se})
        res["items"][c] = out
    json.dump(res, open(outp, "w"), indent=1, default=float)
    print("curses", len(curses), "ok")


if __name__ == "__main__":
    main()
