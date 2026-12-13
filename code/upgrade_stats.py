"""STS-89: adds up upgrade_extract.py's files into the numbers the pages and the tier list show. Needs numpy."""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

from guidelib import CUTS, effect

CAMPFIRE, EVENT, NEOW = 0, 1, 2
RANDOM = ("War Paint", "Whetstone", "Tiny House", "Shining Light")
MIN_SCREENS = 20000   # campfire screens a card could be picked at, for a tier
MIN_RANDOM = 3000     # upgraded (and not upgraded) random-upgrade cases
MIN_OFFERED = 3000    # upgraded offers
WIDEST = 1.0          # widest ± (2 standard errors, wins per 100) a benefit is shown with


class Upgrades:
    def __init__(self, folder: str):
        folder = Path(folder)
        v = json.loads((folder / "vocab.json").read_text(encoding="utf-8"))
        self.cards, self.relics = v["cards"], v["relics"]
        self.ci = {c: i for i, c in enumerate(self.cards)}
        tot: dict = {}
        smith: dict = {}
        rand, offer, samples = [], [], []
        files = sorted(folder.glob("p*.npz"))
        assert files, f"no upgrade_extract.py output in {folder}"
        for f in files:
            z = np.load(f)
            for k in ("screens", "opt", "pick", "held_opt", "held_pick", "boss_opt", "boss_pick", "rand_used"):
                tot[k] = tot.get(k, 0) + z[k]
            for i, key in enumerate(z["smith_key"].tolist()):
                row = np.stack([z["smith_" + k][i] for k in ("o", "ow", "p", "pw")])
                smith[key] = smith.get(key, 0) + row
            rand.append(z["rand"])
            offer.append(z["offer"])
            samples.append((z["sample_opt"], z["sample_pick"], z["sample_act"]))
        self.tot, self.files = tot, len(files)
        self.smith = smith
        self.rand = grouped(np.concatenate(rand), 5)
        self.offer = grouped(np.concatenate(offer), 5)
        nc = len(self.cards)
        self.opt = np.unpackbits(np.concatenate([s[0] for s in samples]), axis=1)[:, :nc].astype(bool)
        self.pick = np.concatenate([s[1] for s in samples]).astype(np.int64)
        self.act = np.concatenate([s[2] for s in samples])
        self.strength = {0: self._strength(np.ones(len(self.pick), bool)),
                         **{a: self._strength(self.act == a) for a in (1, 2, 3)}}

    # ---- how much the AI wants each upgrade ----

    def _strength(self, rows: np.ndarray, rounds: int = 60) -> np.ndarray:
        """Choice strengths s with P(card picked) = s / sum of s over the cards that could be picked (Plackett-Luce, one
        choice per screen). Fitted by the usual MM steps. Scaled so that the middle card is 1."""
        opt, pick = self.opt[rows], self.pick[rows]
        wins = np.bincount(pick, minlength=len(self.cards)).astype(float)
        s = np.ones(len(self.cards))
        chunk = 200_000
        for _ in range(rounds):
            den = np.zeros(len(self.cards))
            for i in range(0, len(pick), chunk):
                o = opt[i:i + chunk].astype(np.float64)
                den += o.T @ (1 / (o @ s))
            s = np.where(den > 0, (wins + .5) / (den + .5), 0)
            s /= np.median(s[s > 0])
        return s

    def screens(self, card: str, act: int = 0, source: int = CAMPFIRE) -> tuple[int, int]:
        """(screens it could be picked at, times picked)."""
        i = self.ci[card]
        o, p = self.tot["opt"][source][:, i], self.tot["pick"][source][:, i]
        return (int(o.sum()), int(p.sum())) if not act else (int(o[act]), int(p[act]))

    def tiers(self, act: int, cards: list[str]) -> dict[str, tuple[str, int]]:
        """card -> (tier, rank) among the cards with enough screens, by choice strength (log scale, same cuts as the other
        tier lists)."""
        have = [c for c in cards if self.screens(c, act)[0] >= MIN_SCREENS]
        x = np.log([self.strength[act][self.ci[c]] for c in have])
        mean, sd = x.mean(), x.std() or 1.0
        order = sorted(zip(have, x), key=lambda t: -t[1])
        return {c: (next(t for t, cut in CUTS if (v - mean) / sd > cut), i + 1) for i, (c, v) in enumerate(order)}

    def boss(self, card: str, act: int, b: int) -> tuple[int, int]:
        i = self.ci[card]
        return int(self.tot["boss_opt"][act, b, i]), int(self.tot["boss_pick"][act, b, i])

    def held(self, card: str, least: int = 20000) -> list[tuple]:
        """(name, share picked with it, share expected, screens with it) for each card or relic held: expected = the
        share in the same act among screens without it, weighted by how often each act occurs with it."""
        x = self.ci[card]
        ho, hk = self.tot["held_opt"][:, x].astype(float), self.tot["held_pick"][:, x].astype(float)
        o, p = self.tot["opt"][CAMPFIRE][:, x].astype(float), self.tot["pick"][CAMPFIRE][:, x].astype(float)
        with np.errstate(all="ignore"):
            without = np.nan_to_num((p[:, None] - hk) / (o[:, None] - ho))
            n = ho.sum(0)
            share, want = hk.sum(0) / n, (ho * without).sum(0) / n
        names = self.cards + self.relics
        return [(names[y], float(share[y]), float(want[y]), int(n[y])) for y in range(len(names))
                if n[y] >= least and o.sum() - n[y] >= least and names[y] != card]

    # ---- what the upgrade is worth ----

    def random_gain(self, card: str) -> dict | None:
        """Wins per 100 from having this card upgraded by a random upgrade: War Paint / Whetstone / Tiny House / Shining
        Light took it against took other cards, same source, floor band, number of upgradable cards and copies."""
        i = self.ci[card]
        cells, n1t, n0t = [], 0, 0
        sources = {}
        for (src, _fb, _k, _copies, c), (n1, w1, n0, w0) in self.rand.items():
            if c != i:
                continue
            n1t, n0t = n1t + n1, n0t + n0
            sources[src] = sources.get(src, 0) + n1
            if n1 and n0:
                p = (w1 + w0) / (n1 + n0)
                cells.append((n1, w1, n0, w0, p * (1 - p)))
        return result(cells, min(n1t, n0t), MIN_RANDOM, {RANDOM[s]: n for s, n in sources.items()})

    def offered_gain(self, card: str) -> dict | None:
        """Wins per 100 offers of the card arriving upgraded rather than plain (card rewards, Acts 2-4), matched on act,
        room and floor."""
        i = self.ci[card]
        by: dict = {}
        for (c, a, room, floor, up), (n, w, t) in self.offer.items():
            if c == i:
                by.setdefault((a, room, floor), {})[up] = (n, w, t)
        cells, nu, tu, nplain, tplain = [], 0, 0, 0, 0
        for v in by.values():
            u, q = v.get(1, (0, 0, 0)), v.get(0, (0, 0, 0))
            nu, tu, nplain, tplain = nu + u[0], tu + u[2], nplain + q[0], tplain + q[2]
            if u[0] and q[0]:
                p = (u[1] + q[1]) / (u[0] + q[0])
                cells.append((u[0], u[1], q[0], q[1], p * (1 - p)))
        r = result(cells, nu, MIN_OFFERED)
        if r:
            r.update(take_up=tu / nu, take_plain=tplain / nplain)
        return r

    def smith_gain(self, card: str) -> dict | None:
        """Correlation only: at campfires where this card could be upgraded, runs that upgraded it against runs that
        upgraded another card, same act, floor and HP band."""
        i = self.ci[card]
        cells, n = [], 0
        for v in self.smith.values():
            o, ow, p, pw = (int(v[j, i]) for j in range(4))
            if p and o - p:
                q = ow / o
                cells.append((p, pw, o - p, ow - pw, q * (1 - q)))
                n += p
        return result(cells, n, MIN_OFFERED)


def grouped(a: np.ndarray, keys: int) -> dict[tuple, np.ndarray]:
    """Rows of (key columns..., counts...) added up by key."""
    k, inv = np.unique(a[:, :keys], axis=0, return_inverse=True)
    v = np.zeros((len(k), a.shape[1] - keys), np.int64)
    np.add.at(v, inv.ravel(), a[:, keys:])
    return {tuple(x): y for x, y in zip(k.tolist(), v.tolist())}


def result(cells: list, n: int, least: int, extra: dict | None = None) -> dict | None:
    """None = too few runs to show."""
    e, se, _ = effect(cells)
    if n < least or not math.isfinite(se) or 2 * 100 * se > WIDEST:
        return None
    return dict(gain=100 * e, se=100 * se, n=n, sources=extra or {})
