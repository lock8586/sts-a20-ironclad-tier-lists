"""Writes the Neow guides (one page per bonus and per drawback, plus neow/README.md) and the Neow tier-list images.

    python neow_guides.py --sums work/neow_sums.pkl --cards <repo>/cards --out <repo>/neow --images <repo>/images

--sums from neow_extract.py; --cards is the folder of card guides, for links. Needs numpy + pillow (tierdraw.py).

Every Neow screen has four options, each drawn at random from its own group, whatever the run goes on to do:
  card   choose / remove / upgrade / transform / colorless / random rare card
  small  100 gold, Neow's Lament, common relic, max HP +10%, potions
  trade  a larger bonus with a drawback
  swap   the starting relic for a boss relic (always the fourth)
So "offered X" against "offered something else in the same place" is a randomised comparison.
"""
from __future__ import annotations

import argparse
import pickle
from collections import defaultdict
from pathlib import Path

import numpy as np

import tierdraw
from guidelib import STARTERS, TIER_ORDER, effect, num, signed, slug, table, tiers

BOSSES = {1: ("The Guardian", "Hexaghost", "Slime Boss"), 2: ("The Champ", "The Collector", "Bronze Automaton"),
          3: ("Awakened One", "Time Eater", "Donu and Deca"), 4: ("The Heart",)}
MIN_SYN, Z_SYN = 20000, 4.0
SWAP = "swap the starter relic for a boss relic"
GROUPS = {
    "card": ("Card options", ("transform a card", "remove a card", "upgrade a card", "choose a card",
                              "choose a colorless card", "a random rare card")),
    "small": ("Small gifts", ("100 gold", "a random common relic", "max HP +10%", "three potions", "Neow's Lament")),
    "trade": ("Bonuses with a drawback", ("250 gold", "transform two cards", "remove two cards", "a random rare relic",
                                          "choose a rare card", "choose a rare colorless card", "max HP +20%")),
}
GROUP_OF = {b: g for g, (_, bs) in GROUPS.items() for b in bs}
DRAWBACKS = ("lose 10% max HP", "take 30% damage", "lose all gold", "a curse")
SLOT = {"card": 0, "small": 1, "trade": 2}
HEAD = "[All Neow guides](README.md) · A20 Ironclad · played by an AI, not a human"


def title(name: str) -> str:
    return name[0].upper() + name[1:]


def file_of(name: str) -> str:
    if name in DRAWBACKS:
        return "drawback-" + slug(name.replace("%", " percent"))
    return slug(name.replace("%", " percent").replace("+", "plus "))


def link(name: str) -> str:
    return f"[{title(name)}]({file_of(name)}.md)"


class Data:
    def __init__(self, sums: str, cards_dir: str):
        d = pickle.loads(Path(sums).read_bytes())
        self.parts = d["parts"]
        keys = np.array(list(d["games"]), dtype=object)  # a, b, c, drawback, taken
        v = np.array(list(d["games"].values()), float)
        self.a, self.b, self.c, self.dr = (keys[:, i] for i in range(4))
        self.taken = keys[:, 4].astype(int)
        self.n, self.w = v[:, 0], v[:, 1]
        self.games = self.n.sum()
        self.rate = self.w.sum() / self.games
        self.slot = [self.a, self.b, self.c]
        self.cards_dir = {p.stem for p in Path(cards_dir).glob("*.md")}
        self._boss(d["fights"])
        self._cards(d["cards"], d["screens"])

    # ---- the basic comparison ----

    def rows(self, name: str) -> np.ndarray:
        """The screens that offered a bonus (or, for a drawback, showed it)."""
        return (self.dr == name) if name in DRAWBACKS else (self.slot[SLOT[GROUP_OF[name]]] == name)

    def rating(self, name: str, on: np.ndarray | None = None, drawback: str | None = None) -> dict | None:
        """Extra Heart wins per 100 runs offered it, against runs offered something else in the same place, among the
        screens `on`. Trade bonuses are compared within the same drawback, and drawbacks within the same bonus."""
        on = np.ones(len(self.n), bool) if on is None else on
        mine = self.rows(name)
        if name in DRAWBACKS:
            strata = [self.c == b for b in GROUPS["trade"][1]]
        elif GROUP_OF[name] == "trade":
            strata = [self.dr == x for x in DRAWBACKS if drawback in (None, x)]
        else:
            strata = [np.ones(len(self.n), bool)]
        cells = []
        for s in strata:
            x, y = on & s & mine, on & s & ~mine
            n1, n0 = self.n[x].sum(), self.n[y].sum()
            if not n1 or not n0:
                continue
            p = (self.w[x].sum() + self.w[y].sum()) / (n1 + n0)
            cells.append((n1, self.w[x].sum(), n0, self.w[y].sum(), p * (1 - p)))
        e, se, n = effect(cells)
        if not n:
            return None
        k = SLOT["trade"] if name in DRAWBACKS else SLOT[GROUP_OF[name]]
        x = on & mine & (self.dr == drawback if drawback else True)
        return dict(item=name, extra=100 * e, se=100 * se, offered=n, take=self.n[x & (self.taken == k)].sum() / self.n[x].sum())

    def pair(self, bonus: str, drawback: str) -> dict:
        """One trade option, bonus and drawback together, against the other trade options."""
        x = (self.c == bonus) & (self.dr == drawback)
        n1, n0 = self.n[x].sum(), self.n[~x].sum()
        s1, s0 = self.w[x].sum(), self.w[~x].sum()
        e, se, _ = effect([(n1, s1, n0, s0, self.rate * (1 - self.rate))])
        return dict(item=(bonus, drawback), extra=100 * e, se=100 * se, offered=n1, take=self.n[x & (self.taken == 2)].sum() / n1)

    def pairs(self) -> list[dict]:
        return [self.pair(b, d) for b in GROUPS["trade"][1] for d in DRAWBACKS if ((self.c == b) & (self.dr == d)).any()]

    def taken_share(self) -> list[float]:
        return [self.n[self.taken == k].sum() / self.games for k in range(4)]

    # ---- bosses ----

    def _boss(self, fights: dict) -> None:
        keys = list(fights)
        self.fk = np.array(keys, dtype=object)  # a, b, c, drawback, taken, act, encounter
        self.fv = np.array([fights[k] for k in keys], float)  # fights, hp lost, hp lost^2, deaths

    def boss(self, name: str, act: int, enc: str) -> dict | None:
        k, v = self.fk, self.fv
        here = (k[:, 5] == act) & (k[:, 6] == enc)
        k, v = k[here], v[here]
        col = 3 if name in DRAWBACKS else SLOT[GROUP_OF[name]]
        mine = k[:, col] == name
        strata = ([k[:, 2] == b for b in GROUPS["trade"][1]] if name in DRAWBACKS else
                  [k[:, 3] == x for x in DRAWBACKS] if GROUP_OF[name] == "trade" else [np.ones(len(k), bool)])
        hp, dead, total = [], [], 0
        for s in strata:
            x, y = v[s & mine].sum(0), v[s & ~mine].sum(0)
            if not x[0] or not y[0]:
                continue
            tot = x + y
            var = max(tot[2] / tot[0] - (tot[1] / tot[0]) ** 2, 0)
            p = tot[3] / tot[0]
            hp.append((x[0], x[1], y[0], y[1], var))
            dead.append((x[0], x[3], y[0], y[3], p * (1 - p)))
            total += x[0]
        if total < 3000:
            return None
        h, hse, _ = effect(hp)
        d, dse, _ = effect(dead)
        return dict(hp=-h, hp_se=hse, deaths=-100 * d, deaths_se=100 * dse, n=total)

    # ---- cards ----

    def _cards(self, cards: dict, screens: dict) -> None:
        col = {k: i for i, k in enumerate(sorted({k[1:5] for k in screens}))}  # act, room, band, n_offered
        self.took = sorted({k[0] for k in screens})  # (screens: took, act, room, band, n_offered, half)
        self.items = sorted({k[0] for k in cards})
        row, tk = {c: i for i, c in enumerate(self.items)}, {t: i for i, t in enumerate(self.took)}
        S = np.zeros((2, len(self.took), 2, len(col)))  # (screens | wins), took, half, stratum
        O = np.zeros((2, len(self.items), len(self.took), 2, len(col)))
        for (t, *st, half), v in screens.items():
            S[:, tk[t], half, col[tuple(st)]] += v
        for (c, t, *st, half), v in cards.items():
            O[:, row[c], tk[t], half, col[tuple(st)]] += v
        self.S, self.O = S, O
        self.syn = {}

    def _value(self, S: np.ndarray, O: np.ndarray) -> tuple:
        """Value of being offered each card (points), its variance, chance of losing without it, offers. S: (2, strata),
        O: (2, cards, strata)."""
        n1, s1 = O[0], O[1]
        n0, s0 = S[0] - n1, S[1] - s1
        with np.errstate(all="ignore"):
            ok = (n1 > 0) & (n0 > 0)
            w = np.where(ok, n1 * n0 / (n1 + n0), 0)
            p = np.where(ok, (s1 + s0) / (n1 + n0), 0)
            diff = np.where(ok, s1 / n1 - s0 / n0, 0)
            var = np.where(ok, w * w * p * (1 - p) * (1 / n1 + 1 / n0), 0)
            loss = np.where(ok, w * (1 - s0 / n0), 0)
            W = w.sum(1)
            return 100 * (w * diff).sum(1) / W, 1e4 * var.sum(1) / W ** 2, loss.sum(1) / W, np.where(ok, n1, 0).sum(1)

    def card_synergy(self, name: str) -> list[tuple]:
        """(card, difference, value after taking `name`, value otherwise, offers, (errors)) for the clear cases."""
        if name not in self.took:
            return []
        t = self.took.index(name)
        others = [i for i in range(len(self.took)) if i != t]
        diffs = []
        for halves in ((0, 1), (0,), (1,)):
            h = list(halves)
            y = self._value(self.S[:, t, h].sum(1), self.O[:, :, t, h].sum(2))
            n = self._value(self.S[:, others][:, :, h].sum((1, 2)), self.O[:, :, others][:, :, :, h].sum((2, 3)))
            with np.errstate(all="ignore"):
                k = y[2] / n[2]  # a strong bonus leaves fewer losses to save
                diffs.append((y[0] - k * n[0], y[1] + k * k * n[1], y, n))
        d, v, y, n = diffs[0]
        with np.errstate(all="ignore"):
            clear = ((np.abs(d / np.sqrt(v)) >= Z_SYN) & (diffs[1][0] * diffs[2][0] > 0)
                     & (y[3] >= MIN_SYN) & (n[3] >= MIN_SYN))
        out = [(c, d[i], y[0][i], n[0][i], y[3][i], (2 * v[i] ** .5, 2 * y[1][i] ** .5, 2 * n[1][i] ** .5))
               for i, c in enumerate(self.items) if clear[i] and c not in STARTERS]
        return sorted(out, key=lambda r: -abs(r[1]))


# ---- tiers ----

def lists(D: Data) -> dict[str, tuple]:
    """list key -> (heading, rows, tier letters)."""
    out = {}
    for g, (label, names) in GROUPS.items():
        rows = [D.rating(n) for n in names]
        out[g] = (label, rows, tiers(rows))
    rows = [D.rating(x) for x in DRAWBACKS]
    out["drawback"] = ("Drawbacks", rows, tiers(rows))
    rows = D.pairs()
    out["pair"] = ("Every bonus and drawback pair", rows, tiers(rows))
    return out


def pair_name(item: tuple) -> str:
    return f"{title(item[0])} ({item[1]})"


SHORT = {"swap": "", "choose a rare colorless card": "rare colorless", "choose a rare card": "choose rare card",
         "a random rare relic": "rare relic", "a random common relic": "common relic", "choose a colorless card": "colorless card",
         "a random rare card": "random rare", "transform two cards": "transform two", "remove two cards": "remove two",
         "lose 10% max HP": "-10% max HP", "take 30% damage": "30% damage", "lose all gold": "no gold", "a curse": "curse"}


def images(D: Data, L: dict, out: Path) -> None:
    notes = ["Number = extra Heart kills per 100 runs offered it, then how often the AI took it.",
             "Compare only within one image. Tiers are relative to this list.", tierdraw.CREDIT]
    short = lambda n: SHORT.get(n, n)
    for key, (label, rows, _) in L.items():
        if key == "pair":
            chip = lambda r: (short(r["item"][0]), f"{short(r['item'][1])} · {r['extra']:+.2f} · {took(r['take'])}")
        else:
            chip = lambda r: (short(r["item"]), f"{r['extra']:+.2f} ±{2 * r['se']:.2f} · {took(r['take'])}")
        sub = ("Each drawback against the others, on the same bonus" if key == "drawback" else
               "Against the other trade options" if key == "pair" else
               "Against the other options in the same place on the screen")
        tierdraw.draw(str(out / f"neow-{key}.jpg"), f"Neow: {label.lower()}", sub + ". A20 Ironclad.",
                      tierdraw.tiers(rows, chip), notes, chip_w=206)


# ---- pages ----

def took(x: float) -> str:
    return f"{100 * x:.0f}%" if x >= .01 else "under 1%" if x else "never"


def stat(r: dict) -> list[str]:
    return [signed(r["extra"], r["se"]), took(r["take"]), num(r["offered"])]


def lead(D: Data, L: dict, name: str) -> list[str]:
    g = "drawback" if name in DRAWBACKS else GROUP_OF[name]
    label, rows, T = L[g]
    r = next(x for x in rows if x["item"] == name)
    rank = sorted(rows, key=lambda x: -x["extra"]).index(r) + 1
    head = (f"**Tier {T[name]}** among {label.lower()}, ranked {rank} of {len(rows)}. " +
            ("Being offered it makes no measurable difference." if abs(r["extra"]) < 2 * r["se"] else
             f"Being offered it is worth {r['extra']:+.2f} Heart wins per 100 runs compared with the other "
             f"{'drawbacks' if g == 'drawback' else 'options in that place'}."))
    if g == "drawback":
        head += f" The AI takes an option with this drawback {100 * r['take']:.0f}% of the time it sees one."
    elif r["take"] < .01:
        head += (f" The AI almost never takes it ({took(r['take'])}), so this is the cost of one of the four choices "
                 "being something it will not use. It says nothing about how the run goes if you do take it.")
    else:
        head += f" The AI takes it {100 * r['take']:.0f}% of the time."
    return [head, "", table(["Wins per 100", "Taken", "n offered"], [stat(r)]), ""]


def drawback_section(D: Data, name: str) -> list[str]:
    if name in DRAWBACKS:
        rows = [[link(b), *stat(D.pair(b, name))] for b in GROUPS["trade"][1] if ((D.c == b) & (D.dr == name)).any()]
        return ["## By bonus", "", "Each pair against all other trade options.", "",
                table(["Bonus", "Wins per 100", "Taken", "n offered"], rows), ""]
    if GROUP_OF[name] != "trade":
        return []
    rows = []
    for x in DRAWBACKS:
        r = D.rating(name, drawback=x)
        if r:
            p = D.pair(name, x)
            rows.append([link(x), signed(r["extra"], r["se"]), signed(p["extra"], p["se"]), stat(p)[1], num(p["offered"])])
    never = [x for x in DRAWBACKS if not ((D.c == name) & (D.dr == x)).any()]
    return ["## By drawback", "",
            "First number: this bonus against the other bonuses carrying the same drawback. Second: this exact option "
            "against all other trade options.", "",
            table(["Drawback", "Against same drawback", "Against all", "Taken", "n offered"], rows), ""] + \
        ([f"It is never paired with: {', '.join(never)}.", ""] if never else [])


def others_section(D: Data, name: str) -> list[str]:
    """How the value and pick rate move with what else was on the screen."""
    own = "trade" if name in DRAWBACKS else GROUP_OF[name]
    base = D.rating(name)
    out = ["## With what else is on the screen", "",
           "The other places are drawn separately, so each row is its own fair comparison. **Differs** marks rows further "
           "from the overall figure than chance would explain (about 3 standard errors); with this many rows a mark or "
           "two can still be luck.", ""]
    for g, (label, names) in GROUPS.items():
        if g == own:
            continue
        rows = []
        for other in names:
            r = D.rating(name, on=D.rows(other))
            if not r:
                continue
            far = abs(r["extra"] - base["extra"]) > 3 * r["se"] * (1 - r["offered"] / base["offered"]) ** .5
            rows.append([link(other), *stat(r), "yes" if far else ""])
        out += [f"### {label}", "", table(["Also offered", "Wins per 100", "Taken", "n offered", "Differs"], rows), ""]
    return out


def card_section(D: Data, name: str) -> list[str]:
    if name in DRAWBACKS:
        return []
    out = ["## Cards that change after taking it", "",
           "What being offered a card later (as a fight reward) is worth to runs that took this, against runs that took "
           "another Neow option. \"Expected\" is the value in other runs, scaled for how often each group loses. Listed "
           f"only with {num(MIN_SYN)}+ offers in each group, {Z_SYN:.0f} standard errors and the same direction in both "
           "halves of the games. Which option a run takes is the AI's choice, so treat these as leads, not proof.", ""]
    found = D.card_synergy(name)
    if not found:
        return out + ["No card's value changes by enough to tell.", ""]
    for good, label in ((True, "Worth more"), (False, "Worth less")):
        rows = []
        for c, d, with_, without, n, (ed, ew, eo) in [r for r in found if (r[1] > 0) == good][:8]:
            nm = f"[{c}](../cards/{slug(c)}.md)" if slug(c) in D.cards_dir else c
            rows.append([nm, f"{with_:+.2f} ±{ew:.2f}", f"{with_ - d:+.2f}", f"{d:+.2f} ±{ed:.2f}", f"{without:+.2f} ±{eo:.2f}", num(n)])
        out += [f"**{label}**", "",
                table(["Card", "Value after taking it", "Expected", "Difference", "Value in other runs", "n"], rows)
                if rows else "No card passes the bar.", ""]
    return out


def boss_section(D: Data, name: str) -> list[str]:
    rows = []
    for act, bosses in BOSSES.items():
        for b in bosses:
            e = D.boss(name, act, b)
            if e:
                rows.append([f"Act {act}: {b}", signed(e["hp"], e["hp_se"], 1), signed(e["deaths"], e["deaths_se"], 2), num(e["n"])])
    return ["## Against the bosses", "",
            f"Runs offered it against runs offered {'another drawback' if name in DRAWBACKS else 'something else in that place'}, "
            "whether or not they took it. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. "
            "Only runs that reached the fight. Max HP changes and healing make HP lost harder to read; look at deaths too.", "",
            table(["Boss", "HP saved per fight", "Deaths avoided per 100 fights", "n fights"], rows), ""]


def page(D: Data, L: dict, name: str) -> str:
    what = "Drawback: " + name if name in DRAWBACKS else title(name)
    lines = [f"# Neow: {what}", "", HEAD, ""]
    lines += lead(D, L, name) + drawback_section(D, name) + others_section(D, name) + card_section(D, name) + boss_section(D, name)
    return "\n".join(lines).rstrip() + "\n"


def swap_page(D: Data) -> str:
    took_it = D.n[D.taken == 3].sum()
    return "\n".join([
        "# Neow: swap the starter relic for a boss relic", "", HEAD, "",
        f"**No rating.** The swap is the fourth option on every one of the {num(D.games)} screens and could always be chosen. "
        f"The AI {'never took it' if not took_it else f'took it only {num(took_it)} times'}. There is no run to learn from, "
        "and since every run is offered it there is nothing to compare against either.", "",
        "This is a statement about this AI, not proof that the swap is bad.", ""])


def index_page(D: Data, L: dict) -> str:
    share = D.taken_share()
    lines = ["# Neow guides: A20 Ironclad", "", "[Main page](../README.md)", "",
             f"Which of Neow's bonuses is worth seeing, from {num(D.games)} games played by the Apotheosis AI (it wins "
             f"{100 * D.rate:.1f}% of them). These are that AI's results, not a human's.", "",
             "## How to read this", "",
             "Every Neow screen has four options: a **card option**, a **small gift**, a **bonus with a drawback** and the "
             "**boss relic swap**. The first three are drawn at random.", "",
             "- **Wins per 100** = extra Heart kills per 100 runs *offered* it, against runs offered a different option in "
             "the same place. [Method](../METHOD.md).",
             "- **The three groups have separate baselines.** Every screen has one of each, so this data cannot rank a card "
             "option against a small gift by these numbers.",
             "- An option the AI rarely takes scores near the cost of a wasted choice, whether or not taking it would be bad.",
             "- **n** is the number of runs behind a number. ± = 2 standard errors, about a 95% range. (Brackets) = that range "
             "includes zero.", "",
             f"**Where the AI's pick comes from:** bonus with a drawback {100 * share[2]:.0f}%, small gift {100 * share[1]:.0f}%, "
             f"card option {100 * share[0]:.0f}%, boss swap {100 * share[3]:.0f}%.", ""]
    for key, (label, rows, T) in L.items():
        if key == "pair":
            continue
        rows = sorted(rows, key=lambda r: -r["extra"])
        lines += [f"## {label}", "", f"![{label}](../images/neow-{key}.jpg)", "",
                  table([("Drawback" if key == "drawback" else "Option"), "Tier", "Wins per 100", "Taken", "n offered"],
                        [[link(r["item"]), T[r["item"]], *stat(r)] for r in rows]), ""]
    label, rows, T = L["pair"]
    lines += [f"## {label}", "", "Against all other trade options.", "", f"![{label}](../images/neow-pair.jpg)", "",
              table(["Option", "Tier", "Wins per 100", "Taken", "n offered"],
                    [[pair_name(r["item"]), T[r["item"]], *stat(r)] for r in sorted(rows, key=lambda r: -r["extra"])]), "",
              "## Boss relic swap", "", f"[Never taken by this AI]({file_of(SWAP)}.md), so it has no rating.", ""]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--sums", default="work/neow_sums.pkl")
    ap.add_argument("--cards", default="cards")
    ap.add_argument("--out", default="neow")
    ap.add_argument("--images", default="images")
    a = ap.parse_args()
    D = Data(a.sums, a.cards)
    L = lists(D)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pages = {"README": index_page(D, L), file_of(SWAP): swap_page(D),
             **{file_of(n): page(D, L, n) for n in [*GROUP_OF, *DRAWBACKS]}}
    assert len(pages) == len(GROUP_OF) + len(DRAWBACKS) + 2, "two options share a file name"
    for name, text in pages.items():
        (out / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    images(D, L, Path(a.images))
    print(f"{len(pages) - 1} Neow guides + index, {len(L)} images from {D.parts} parts, {num(D.games)} games -> {out}")


if __name__ == "__main__":
    main()
