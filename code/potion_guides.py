"""Writes one markdown guide per potion, plus potions/README.md (the tier list).

    python potion_guides.py --db offers/offers.duckdb --work work/potions --cards <repo>/cards --out potions

Then potion_fights.py adds each page's "Fights where it stands out".

--db from build_offers.py (for the shop figures); --work from potion_extract.py; --cards is the folder of card guides,
whose "while holding this potion" rows are turned around. Needs duckdb + numpy.
"""
from __future__ import annotations

import argparse
import pickle
import re
from collections import defaultdict
from pathlib import Path

import duckdb
import numpy as np

import card_guides
from build_offers import tiers_sql
from guidelib import STARTERS, TIER_ORDER, effect, num, plus, rate, signed, slug, table, tiers
from relic_guides import held_effects

BOSSES = card_guides.BOSSES
MIN_SYN, Z_SYN = 20000, 4.0
ROOM_NAME = ["Normal fight", "Elite", "Boss", "Event fight"]
RARITY = [(65, "common"), (91, "uncommon"), (999, "rare")]  # by the average shop price (about 52 / 78 / 104)
AUTOMATIC = "Fairy in a Bottle"  # it goes off by itself
NOTES = {  # what a reader needs to know to read a page's numbers
    "Smoke Bomb": "Fleeing with it gives up that fight's rewards (no card, gold, relic or potion), and it cannot be used "
                  "against a boss. A run that carries it has a slot taken, and the AI uses it to skip fights, so a drop of "
                  "it does worse than a drop of any other potion.",
    AUTOMATIC: "It revives a run that would have died, at part of its HP. So against the bosses, deaths go down while "
               "\"HP saved\" can read negative: the run survives a fight it would have lost and carries on with little HP.",
}
EXPLAIN = ["**Does it get better or worse with what you already hold?** Numbers are extra Heart wins per 100 runs whose "
           "fight dropped this potion, against a drop of another potion.", "",
           "- **With it:** what the drop is worth to runs already holding that card, relic or potion.",
           "- **Without:** what it is worth to runs not holding it.",
           "- **Better or worse than expected** (\"Difference\" in the table): how far \"With it\" is from what you would expect "
           "if the two did not interact. Plus is a synergy, minus is a clash.", "",
           "\"Expected\" is not the same as \"Without\", because runs that lose more often have more to gain. These are strong "
           "hints, not proof ([how they are picked](../METHOD.md#potion-guides)).", ""]
SE_COLUMN = """sum(n1)::BIGINT AS offered,
       sqrt(sum(pow(n1 * n0 / (n1 + n0), 2) * (y0 + y1) / (n0 + n1) * (1 - (y0 + y1) / (n0 + n1)) * (1 / n1 + 1 / n0)))
         / sum(n1 * n0 / (n1 + n0)) * 100 AS se
"""
HEAD = "[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human"


# ---- potion_extract.py's sums ----

def load(folder: str) -> dict:
    halves = [{}, {}]
    rows = defaultdict(lambda: defaultdict(lambda: 0))
    files = sorted(Path(folder).glob("p*.pkl"))
    if not files:
        raise SystemExit(f"no potion_extract.py output in {folder}")
    for f in files:
        d = pickle.loads(f.read_bytes())
        tot = halves[d["chunk"] % 2]
        for k, v in d["syn"].items():
            if k not in tot:
                tot[k] = {a: np.asarray(b, np.float64).copy() for a, b in v.items()}
            else:
                for a, b in v.items():
                    tot[k][a] += b
        for name, keys in (("got", 2), ("visits", 1), ("events", 2), ("shop", 4), ("uses", 7), ("carried", 2), ("drank", 5)):
            for r in d[name]:
                rows[name][r[:keys]] += np.array(r[keys:], float)
    return dict(cards=d["cards"], relics=d["relics"], potions=d["potions"], halves=halves, files=len(files), rows=rows)


def drop_effects(strata: list[tuple], x: int) -> tuple[float, float, float, float]:
    """strata: (key, sums). -> (extra wins per 100, standard error, drops of x, share of them received)."""
    cells, n, t = [], 0.0, 0.0
    for _, v in strata:
        p = v["s"] / v["n"]
        cells.append((v["o"][x], v["so"][x], v["n"] - v["o"][x], v["s"] - v["so"][x], p * (1 - p)))
        n += v["o"][x]
        t += v["t"][x]
    e, se, _ = effect(cells)
    return 100 * e, 100 * se, n, t / n if n else 0.0


class Data:
    def __init__(self, db: str, folder: str, cards_dir: str):
        W = self.work = load(folder)
        self.potions, self.names = W["potions"], W["cards"] + W["relics"] + W["potions"]
        self.ix = {p: i for i, p in enumerate(self.potions)}
        strata = [(k[0], v) for h in W["halves"] for k, v in h.items()]
        self.drop, self.halves = {}, []
        for label, keep in [("all", lambda k: True)] + [(("act", a), lambda k, a=a: k // 8 == a) for a in (1, 2, 3)] \
                + [(("room", r), lambda k, r=r: (k // 2) % 4 == r) for r in range(4)] \
                + [(("free", f), lambda k, f=f: k % 2 == f) for f in (1, 0)]:
            sub = [(k, v) for k, v in strata if keep(k)]
            rows = {}
            for p, i in self.ix.items():
                e, se, n, kept = drop_effects(sub, i)
                if n:
                    rows[p] = dict(item=p, extra=e, se=se, offered=n, take=kept)
            self.drop[label] = rows
        self.halves = [[drop_effects(list(h.items()), i)[0] for i in range(len(self.potions))] for h in W["halves"]]
        self.tiers = {k: tiers(list(v.values())) for k, v in self.drop.items() if k == "all" or k[0] == "act"}

        con = duckdb.connect(db, read_only=True)
        with_se = lambda sql: sql.replace("sum(n1)::BIGINT AS offered\n", SE_COLUMN)  # (as card_guides.load_tiers_sql)
        self.shop = {a: {r[0]: dict(extra=r[1], take=r[2], offered=r[3], se=r[4])
                         for r in con.execute(with_se(tiers_sql("shop", "potion", a))).fetchall()} for a in range(5)}

        shelves = W["rows"]["shop"]  # (item, act, gold band, affordable) -> (shelves, bought, price sum)
        self.buys = defaultdict(lambda: np.zeros(3))
        for (p, act, gold, can), v in shelves.items():
            if can:
                for k in ((p, "all"), (p, ("act", act)), (p, ("gold", gold))):
                    self.buys[k] += v
        price = defaultdict(lambda: np.zeros(3))
        for (p, *_), v in shelves.items():
            price[p] += v
        self.price = {p: v[2] / v[0] for p, v in price.items()}
        self.sold = {p: v[1] for p, v in price.items()}
        self.rarity = {p: next(n for top, n in RARITY if self.price[p] < top) for p in self.potions}
        order = {t: i for i, t in enumerate(TIER_ORDER)}
        self.order = sorted(self.potions, key=lambda p: (order[self.tiers["all"][p]], -self.drop["all"][p]["extra"]))
        self.syn = self.synergies()
        self.card_rows = card_rows(cards_dir)
        self.card_pages = {p.stem for p in Path(cards_dir).glob("*.md")}

    def synergies(self) -> dict:
        """The value of getting X, split by what was held. Rows: potions; columns: cards, relics, potions."""
        NP = len(self.potions)

        def wide(v: dict) -> dict:
            out = {k: v[k] for k in ("o", "so", "oh", "soh")}
            out["n"], out["s"] = np.full(NP, v["n"]), np.full(NP, v["s"])
            out["nh"], out["sh"] = np.tile(v["nh"], (NP, 1)), np.tile(v["sh"], (NP, 1))
            return out

        groups = [[wide(v) for v in h.values()] for h in self.work["halves"]]
        full, h0, h1 = held_effects(groups[0] + groups[1]), held_effects(groups[0]), held_effects(groups[1])

        def diff(e):
            with np.errstate(all="ignore"):
                k = e["y"]["loss"] / e["n"]["loss"]  # holders of a strong item lose less, so there is less left to gain
                return e["y"]["extra"] - k * e["n"]["extra"], e["y"]["var"] + k * k * e["n"]["var"]

        d, v = diff(full)
        with np.errstate(all="ignore"):
            clear = ((np.abs(d / np.sqrt(v)) >= Z_SYN) & (diff(h0)[0] * diff(h1)[0] > 0)
                     & (full["y"]["n"] >= MIN_SYN) & (full["n"]["n"] >= MIN_SYN))
        return dict(d=d, dv=v, clear=clear, y=full["y"], n=full["n"])


def card_rows(cards_dir: str) -> dict[str, list[tuple]]:
    """potion -> [(card, difference, the row)] from the card guides' "Better with" / "Worse with" tables."""
    out = defaultdict(list)
    for f in sorted(Path(cards_dir).glob("*.md")):
        lines = f.read_text(encoding="utf-8").split("\n")
        card = lines[0].lstrip("# ")
        for line in lines:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) == 8 and c[1] == "potion":
                potion = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", c[0])
                diff = float(c[4].split()[0])
                out[potion].append((card, diff, [c[2], c[3], c[4], c[5], c[7]]))
    for v in out.values():
        v.sort(key=lambda r: -abs(r[1]))
    return out


# ---- links ----

def link(D: Data, name: str) -> str:
    if name in D.ix:
        return f"[{name}]({slug(name)}.md)"
    if name in D.work["cards"]:
        return f"[{name}](../cards/{slug(name)}.md)" if slug(name) in D.card_pages else name
    return f"[{name}](../relics/{slug(name)}.md)"


def kind_of(D: Data, y: int) -> str:
    nc, nr = len(D.work["cards"]), len(D.work["relics"])
    return "card" if y < nc else "relic" if y < nc + nr else "potion"


def partners(D: Data, potion: str, kind: str, good: bool, most: int) -> list[int]:
    S, x = D.syn, D.ix[potion]
    ys = [y for y in range(len(D.names)) if kind_of(D, y) == kind and S["clear"][x, y] and (S["d"][x, y] > 0) == good
          and D.names[y] not in STARTERS and D.names[y] != "Burning Blood"]
    return sorted(ys, key=lambda y: -abs(S["d"][x, y]))[:most]


def best_partners(D: Data, potion: str, good: bool, most: int) -> list[int]:
    S, x = D.syn, D.ix[potion]
    ys = sum((partners(D, potion, k, good, most) for k in ("card", "relic", "potion")), [])
    return sorted(ys, key=lambda y: -abs(S["d"][x, y]))[:most]


def share(a: float, b: float) -> str:
    return f"{rate(a, b)}%" if a else "0%"


# ---- uses ----

def uses_of(D: Data, potion: str) -> dict:
    """Totals of potion_use_detail for one potion."""
    out = dict(use=0.0, discard=0.0, out=0.0, turn=defaultdict(float), hp=defaultdict(float), fight=defaultdict(float))
    for (p, verb, act, enc, kind, turn, hp), v in D.work["rows"]["uses"].items():
        if p != potion:
            continue
        n = v[0]
        out[verb] += n
        if verb != "use":
            continue
        out["hp"][hp] += n
        if turn < 0:
            out["out"] += n
        else:
            out["turn"]["1" if turn == 1 else "2-3" if turn <= 3 else "4-6" if turn <= 6 else "7 or later"] += n
            out["fight"][enc] += n
    return out


KINDS = ["Normal", "Elite", "Act 1 boss", "Act 2 boss", "Act 3 boss", "Shield and Spear", "The Heart"]
KIND_NAME = {"Normal": "Normal fights", "Elite": "Elite fights", "Act 3 boss": "Act 3 bosses"}


def drink_section(D: Data, potion: str) -> list[str]:
    u, carried = uses_of(D, potion), D.work["rows"]["carried"]
    out = ["## When the AI drinks it", ""]
    if potion == AUTOMATIC:
        out += ["It is never drunk: it goes off by itself when the run would die.", ""]
        total = u["discard"]
        return out + [f"Thrown away to make room {num(total)} times."] + [""]
    rows = [[KIND_NAME.get(k, k), share(carried[potion, k][1], carried[potion, k][0]), num(carried[potion, k][0])]
            for k in KINDS if (potion, k) in carried]
    out += ["How often a fight entered with it in a slot saw it drunk:", "", table(["Fight", "Used it", "n"], rows), ""]
    drunk, gone = u["use"], u["use"] + u["discard"]
    bullets = []
    in_fight = drunk - u["out"]
    if u["turn"]:
        bullets.append("**Turn:** " + ", ".join(f"{t}: {share(u['turn'][t], in_fight)}" for t in ("1", "2-3", "4-6", "7 or later")
                                              if t in u["turn"]) + " (of the times it was drunk in a fight).")
    if u["out"]:
        bullets.append(f"**Outside fights:** {share(u['out'], drunk)} of the times it was drunk.")
    bullets.append(f"**HP when drunk:** under 30% HP {share(u['hp'][0], drunk)}, 30-60% {share(u['hp'][1], drunk)}, "
                   f"60% or more {share(u['hp'][2], drunk)}.")
    top = sorted(u["fight"].items(), key=lambda r: -r[1])[:5]
    if top:
        bullets.append("**Most often in:** " + ", ".join(f"{e} ({share(n, in_fight)})" for e, n in top) + ".")
    bullets.append(f"**Thrown away instead:** {share(u['discard'], gone)} of the times it left a slot by drinking or discarding.")
    return out + [f"- {b}" for b in bullets] + [""]


# ---- sections ----

def lead(D: Data, potion: str) -> list[str]:
    r, tier = D.drop["all"][potion], D.tiers["all"][potion]
    e, se = r["extra"], r["se"]
    head = (f"**Tier {tier}** {D.rarity[potion]} potion, ranked {D.order.index(potion) + 1} of {len(D.order)}. "
            + ("Getting it as a fight drop instead of another potion makes no measurable difference." if abs(e) < 2 * se else
               f"Getting it as a fight drop instead of another potion is worth {plus(e)} Heart wins per 100 runs."))
    bullets = []
    acts = {a: D.drop["act", a][potion] for a in (1, 2, 3)}
    hi, lo = max(acts, key=lambda a: acts[a]["extra"]), min(acts, key=lambda a: acts[a]["extra"])
    if acts[hi]["extra"] - acts[lo]["extra"] > 2 * np.hypot(acts[hi]["se"], acts[lo]["se"]):
        best, worst = f"Act {hi} ({plus(acts[hi]['extra'])})", f"Act {lo} ({plus(acts[lo]['extra'])})"
        bullets.append(f"**Timing:** hurts least when dropped in {best}, most in {worst}." if acts[hi]["extra"] < 0 else
                       f"**Timing:** worth most when dropped in {best}, least in {worst}.")
    can = D.buys[potion, "all"]
    bullets.append(f"**In shops:** the AI buys it {share(can[1], can[0])} of the times it can pay ({D.price[potion]:.0f} gold on "
                   "average).")
    if potion != AUTOMATIC:
        carried = D.work["rows"]["carried"]
        best = max((k for k in KINDS if (potion, k) in carried), key=lambda k: carried[potion, k][1] / carried[potion, k][0])
        bullets.append(f"**Drunk most readily at:** {KIND_NAME.get(best, best).replace('Act', 'the Act')} "
                       f"({share(carried[potion, best][1], carried[potion, best][0])} of fights it was carried into).")
    for good, lab in ((True, "Better if you already have"), (False, "Worth less if you already have")):
        ys = best_partners(D, potion, good, 4)
        if ys:
            bullets.append(f"**{lab}:** " + ", ".join(link(D, D.names[y]) for y in ys) + ".")
    note = [NOTES[potion], ""] if potion in NOTES else []
    return [head, ""] + [f"- {b}" for b in bullets] + [""] + note


def rating_section(D: Data, potion: str) -> list[str]:
    rows = []
    for label, key in [("All acts", "all")] + [(f"Act {a}", ("act", a)) for a in (1, 2, 3)]:
        r = D.drop[key][potion]
        rows.append(["Fight drop", label, D.tiers[key][potion], signed(r["extra"], r["se"]), share(r["take"], 1), num(r["offered"])])
    for a in range(5):
        r = D.shop[a].get(potion)
        if r:
            rows.append(["Shop", f"Act {a}" if a else "All acts", "–", signed(r["extra"], r["se"]), share(r["take"], 1),
                         num(r["offered"])])
    return ["## Rating", "", table(["Offered as", "Act", "Tier", "Wins per 100", "Taken", "n offered"], rows), "",
            "- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. "
            "Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).",
            "- **Shop:** being shown it on a shop shelf, against another potion there, as in the "
            "[images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. "
            "Taken = bought.",
            "- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.", ""]


def when_section(D: Data, potion: str) -> list[str]:
    out = ["## When it is worth most", ""]
    for head, keys in (("Dropped after", [(("room", r), n) for r, n in enumerate(ROOM_NAME)]),
                       ("Potion slots", [(("free", 1), "A slot free"), (("free", 0), "All full")])):
        rows = [[n, signed(D.drop[k][potion]["extra"], D.drop[k][potion]["se"]), f"{100 * D.drop[k][potion]['take']:.0f}%",
                 num(D.drop[k][potion]["offered"])] for k, n in keys if potion in D.drop[k]]
        out += [table([head, "Wins per 100", "Taken", "n offered"], rows), ""]
    return out


def buy_section(D: Data, potion: str) -> list[str]:
    out = ["## When the AI buys it", "", "Shop shelves that had it, where the run could pay.", ""]
    for head, keys in (("Act", [(("act", a), f"Act {a}") for a in (1, 2, 3, 4)]),
                       ("Gold on entering the shop", [(("gold", g), n) for g, n in enumerate(
                           ["under 75", "75-149", "150-224", "225-299", "300 or more"])])):
        rows = [[n, share(D.buys[potion, k][1], D.buys[potion, k][0]), num(D.buys[potion, k][0])] for k, n in keys
                if D.buys[potion, k][0] >= 1000]
        out += [table([head, "Bought it", "n"], rows), ""]
    return out


def synergy_section(D: Data, potion: str) -> list[str]:
    S, x = D.syn, D.ix[potion]
    out = ["## Synergies and anti-synergies", "", "### Getting it, given what you already hold", "",
           *EXPLAIN]
    for good, title in ((True, "Better with"), (False, "Worse with")):
        rows = []
        for kind in ("card", "relic", "potion"):
            for y in partners(D, potion, kind, good, 6):
                rows.append([link(D, D.names[y]), kind, f"{plus(S['y']['extra'][x, y])} ±{2 * S['y']['var'][x, y] ** .5:.2f}",
                             f"{plus(S['y']['extra'][x, y] - S['d'][x, y])}", f"{plus(S['d'][x, y])} ±{2 * S['dv'][x, y] ** .5:.2f}",
                             f"{plus(S['n']['extra'][x, y])} ±{2 * S['n']['var'][x, y] ** .5:.2f}", num(S["y"]["n"][x, y])])
        out += [f"**{title}**", "",
                table(["Already held", "", "Value with it", "Expected", "Difference", "Value without it", "n with it"], rows)
                if rows else "No card, relic or potion passes the bar.", ""]
    out += ["### Cards, while it sits in a slot", "",
            "The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying "
            "this potion at the time, against runs that are not.", ""]
    rows = [[link(D, c), *cells] for c, _, cells in D.card_rows.get(potion, [])[:12]]
    out += [table(["Card", "Value with it", "Expected", "Difference", "Value without it", "n with it"], rows)
            if rows else "No card passes the bar.", ""]
    return out + ["Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and "
                  "replaced, so read potion rows with more caution.", ""]


def boss_section(D: Data, potion: str) -> list[str]:
    cells = defaultdict(dict)  # (act, boss) -> (starting HP, potions drunk, potion or "") -> sums
    for (act, enc, band, k, p), v in D.work["rows"]["drank"].items():
        cells[act, enc][band, k, p] = v
    rows = []
    for act, bosses in BOSSES.items():
        for b in bosses:
            hp, deaths, total = [], [], 0.0
            for (band, k, p), (n1, s1, q1, d1) in cells[act, b].items():
                if p != potion:
                    continue
                n, s, q, d = cells[act, b][band, k, ""]
                hp.append((n1, s1, n - n1, s - s1, max(q / n - (s / n) ** 2, 0)))
                deaths.append((n1, d1, n - n1, d - d1, d / n * (1 - d / n)))
                total += n1
            if total < 1000:
                continue
            h, k_ = effect(hp), effect(deaths)
            rows.append([f"Act {act}: {b}", signed(-h[0], h[1], 2), signed(-100 * k_[0], 100 * k_[1], 2), num(total)])
    out = ["## Against the bosses", ""]
    if not rows:
        return out + ["It goes off by itself and is never recorded as drunk, so there is nothing to compare here." if potion == AUTOMATIC
                      else "Too rarely drunk in a boss fight to measure.", ""]
    return out + [
        "Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting "
        "at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from "
        "zero. The AI chose what to drink and when, so this is weaker evidence than the rating.", "",
        table(["Boss", "HP saved", "Deaths avoided per 100", "n fights"], rows), ""]


def source_section(D: Data, potion: str) -> list[str]:
    got = D.work["rows"]["got"]
    by = {k: got.get((potion, k), np.zeros(1))[0] for k in ("fight", "event", "neow", "cauldron")}
    by["shop"] = D.sold[potion]
    total = sum(by.values())
    names = dict(fight="fight drops", shop="bought in shops", event="events", neow="Neow", cauldron="Cauldron")
    return ["## Where it comes from", "",
            f"Of the {num(total)} times a run got one: " + ", ".join(
                f"{names[k]} {share(by[k], total)}" for k in ("fight", "shop", "event", "neow", "cauldron")) + ".", ""]


def page(D: Data, potion: str) -> str:
    lines = [f"# {potion}", "", HEAD, ""] + lead(D, potion) + rating_section(D, potion) + when_section(D, potion)
    lines += buy_section(D, potion) + drink_section(D, potion) + synergy_section(D, potion) + boss_section(D, potion)
    return "\n".join(lines + source_section(D, potion)).rstrip() + "\n"


def index_page(D: Data) -> str:
    lines = ["# Potion guides: A20 Ironclad", "", "[Main page](../README.md)", "",
             "How good each potion is, from 5,000,000 games played by the Apotheosis AI (it wins 93.7% of them). "
             "These are that AI's results, not a human's.", "",
             "## How to read a guide", "",
             "- **Wins per 100** = extra Heart kills per 100 runs whose fight dropped this potion, against runs whose drop in the "
             "same spot was a different potion. Which potion drops is random, so this is close to an experiment. "
             "[Method](../METHOD.md#potion-guides).",
             "- It is relative to the average potion: below zero means worse than the potion you would otherwise have got, not "
             "worse than an empty slot.",
             "- **Bought** = how often the AI buys it in a shop when it can pay.",
             "- **Fights where it stands out** (on each page) = the enemies the AI drinks it against far more than usual, and "
             "whether it beats holding another potion there.",
             "- **n** is the number of drops behind a number. ± = 2 standard errors, about a 95% range. (Brackets) = that range "
             "includes zero.", "",
             "## Potion tiers", "", "![Potion tiers](../images/potions.jpg)", "",  # (potion_picture.py draws it)
             "## Wins against how often it is bought", ""]
    for t in TIER_ORDER:
        group = [p for p in D.order if D.tiers["all"][p] == t]
        if not group:
            continue
        rows = [[link(D, p), signed(D.drop["all"][p]["extra"], D.drop["all"][p]["se"]),
                 share(D.buys[p, "all"][1], D.buys[p, "all"][0]), num(D.drop["all"][p]["offered"]), D.rarity[p]] for p in group]
        lines += [f"### Tier {t}", "", table(["Potion", "Wins per 100", "Bought", "n offered", "Rarity"], rows), ""]
    lines += ["## By act", "", "The same number for drops in one act.", "",
              table(["Potion", "Act 1", "Act 2", "Act 3"], [[link(D, p)] + [
                  f"{D.tiers['act', a][p]} {signed(D.drop['act', a][p]['extra'], D.drop['act', a][p]['se'])}" for a in (1, 2, 3)]
                  for p in D.order]), ""]
    visits = D.work["rows"]["visits"]
    per = defaultdict(float)
    for (event, _), v in D.work["rows"]["events"].items():
        per[event] += v[0]
    ev = sorted(((100 * v / visits[event,][0], event, visits[event,][0]) for event, v in per.items() if visits[event,][0] >= 1000),
                reverse=True)
    lines += ["## Events that give potions", "",
              "Potions received on an event's floor per 100 visits, event fights included (Neow is the starting bonus). Events "
              "giving fewer than 5 per 100 are left out.", ""]
    lines += [f"- **{event}:** {r:.0f} per 100 visits ({num(n)} visits)" for r, event, n in ev if r >= 5] + [""]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--db", default="offers/offers.duckdb")
    ap.add_argument("--work", default="work/potions")
    ap.add_argument("--cards", default="cards")
    ap.add_argument("--out", default="potions")
    a = ap.parse_args()
    D = Data(a.db, a.work, a.cards)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pages = {"README": index_page(D), **{slug(p): page(D, p) for p in D.potions}}
    assert len(pages) == len(D.potions) + 1, "two potions share a file name"
    for name, text in pages.items():
        (out / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(D.potions)} potion guides + index from {D.work['files']} extract files -> {out}; halves agree "
          f"r = {np.corrcoef(D.halves[0], D.halves[1])[0, 1]:.2f}")


if __name__ == "__main__":
    main()
