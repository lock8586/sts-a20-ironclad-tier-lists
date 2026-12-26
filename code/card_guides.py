"""Writes one markdown guide per Ironclad card, plus cards/README.md.

    python card_guides.py --db work/offers.duckdb --work work/guides --copies work/copies.parquet --out cards
--db from build_offers.py (build, merge); --work from extract.py; --copies from copies_extract.py (cells, summary). Needs duckdb + numpy. Takes about a minute.
"""
from __future__ import annotations

import argparse
import pickle
import re
from collections import defaultdict
from pathlib import Path

import duckdb
import numpy as np

import copies_section
from build_offers import TIERS
from guidelib import STARTERS, TIER_ORDER, effect, num, plus, rate, signed, slug, table, tiers

W = "source = '{}' AND kind = 'card'"
FIGHT_ROOMS = " AND room IN ('MONSTER', 'ELITE', 'BOSS')"
SITUATIONS = {
    "Deck size": [("14 cards or fewer", "deck_band <= 2"), ("15-19", "deck_band = 3"), ("20-24", "deck_band = 4"),
                  ("25-29", "deck_band = 5"), ("30 or more", "deck_band >= 6")],
    "HP": [("under 50%", "hp_band <= 1"), ("50-74%", "hp_band = 2"), ("75% or more", "hp_band = 3")]}
BOSSES = {1: ["Slime Boss", "The Guardian", "Hexaghost"], 2: ["Bronze Automaton", "The Champ", "The Collector"],
          3: ["Awakened One", "Time Eater", "Donu and Deca"], 4: ["Shield and Spear", "The Heart"]}
MIN_SYN = 20000  # offers of X while holding Y
Z_SYN = 4.0


def lists(con, source: str, where: str = "", only: set | None = None) -> dict[str, dict]:
    """item -> {extra, take, offered, se, tier} for one offer list."""
    w = W.format(source) + (FIGHT_ROOMS if source == "reward" else "") + (f" AND {where}" if where else "")
    rows = [dict(item=r[0], extra=r[1], take=r[2], offered=r[3], se=r[4])
            for r in con.execute(TIERS.format(w=w, least=3000)).fetchall()]
    skip = set()
    if only is not None:  # shop list, as in the tier images: class cards only; bought under 10% of the time = no tier
        rows = [r for r in rows if r["item"] in only]
        skip = {r["item"] for r in rows if r["take"] < .10}
    if len(rows) < 3:
        return {}
    t = {**tiers([r for r in rows if r["item"] not in skip]), **dict.fromkeys(skip, "Skip")}
    return {r["item"]: {**r, "tier": t[r["item"]]} for r in rows}


def load_tiers_sql() -> str:
    """build_offers.TIERS with a standard error column (METHOD.md, step 4)."""
    return TIERS.replace("sum(n1)::BIGINT AS offered\n", """sum(n1)::BIGINT AS offered,
       sqrt(sum(pow(n1 * n0 / (n1 + n0), 2) * (y0 + y1) / (n0 + n1) * (1 - (y0 + y1) / (n0 + n1)) * (1 / n1 + 1 / n0)))
         / sum(n1 * n0 / (n1 + n0)) * 100 AS se
""")


def load_work(folder: str) -> dict:
    """Adds up extract.py's files."""
    syn, boss = {}, {}
    rows = {k: defaultdict(int) for k in ("visits", "had")}
    pairs = {k: defaultdict(lambda: 0) for k in ("trans", "held", "picks")}
    did = defaultdict(lambda: np.zeros(3, np.int64))
    files = sorted(Path(folder).glob("c*.pkl"))
    for f in files:
        d = pickle.loads(f.read_bytes())
        for tot, part in ((syn, d["syn"]), (boss, d["boss"])):
            for k, v in part.items():
                if k not in tot:
                    tot[k] = {a: b.astype(np.float64) for a, b in v.items()}
                else:
                    for a, b in v.items():
                        tot[k][a] += b
        for ev, card, g, lost, up in d["did"]:
            did[ev, card] += (g, lost, up)
        for ev, card, n in d["trans"]:
            pairs["trans"][ev, card] += n
        for ev, card, n in d["held"]:
            pairs["held"][ev, card] += n
        for source, purpose, card, n in d["picks"]:
            pairs["picks"][source, card] += n
        for k in rows:
            for key, n in d[k]:
                rows[k][key] += n
    if not files:
        raise SystemExit(f"no extract.py output in {folder}")
    return dict(cards=d["cards"], relics=d["relics"], potions=d.get("potions", []), syn=syn, boss=boss, did=did, files=len(files), **rows, **pairs)


# ---- synergies ----

def held_effects(syn: dict, halves: tuple) -> dict:
    """Effect of offering X (win points) among runs holding Y and runs not holding it, as NX x NY arrays."""
    acc = None
    keys = {k[:4] for k in syn}
    for key in keys:
        t = None
        for h in halves:
            v = syn.get((*key, h))
            if v is not None:
                t = {a: b.copy() for a, b in v.items()} if t is None else {a: t[a] + v[a] for a in t}
        if t is None:
            continue
        cells = {}
        cells["y"] = (t["nxh"], t["sxh"], t["nh"][None, :] - t["nxh"], t["sh"][None, :] - t["sxh"])
        n1, s1 = t["nx"][:, None] - t["nxh"], t["sx"][:, None] - t["sxh"]
        cells["n"] = (n1, s1, (t["n"] - t["nh"])[None, :] - n1, (t["s"] - t["sh"])[None, :] - s1)
        if acc is None:
            acc = {g: [0.0] * 7 for g in cells}
        for g, (a1, b1, a0, b0) in cells.items():
            with np.errstate(all="ignore"):
                ok = (a1 > 0) & (a0 > 0)
                w = np.where(ok, a1 * a0 / (a1 + a0), 0)
                p = np.where(ok, (b1 + b0) / (a1 + a0), 0)
                diff = np.where(ok, b1 / a1 - b0 / a0, 0)
                var = np.where(ok, w * w * p * (1 - p) * (1 / a1 + 1 / a0), 0)
                loss = np.where(ok, w * (1 - b0 / a0), 0)
            for i, v in enumerate((w * diff, w, var, loss, np.where(ok, a1, 0))):
                acc[g][i] = acc[g][i] + v
    out = {}
    for g, a in acc.items():
        with np.errstate(all="ignore"):
            out[g] = dict(extra=100 * a[0] / a[1], var=1e4 * a[2] / a[1] ** 2, loss=a[3] / a[1], n=a[4])
    return out


def synergies(work: dict) -> dict:
    full, h0, h1 = (held_effects(work["syn"], h) for h in ((0, 1), (0,), (1,)))

    def diff(e):
        with np.errstate(all="ignore"):
            k = e["y"]["loss"] / e["n"]["loss"]  # holders of a strong item lose less, so there is less left to gain
            return e["y"]["extra"] - k * e["n"]["extra"], e["y"]["var"] + k * k * e["n"]["var"]

    d, v = diff(full)
    with np.errstate(all="ignore"):
        z = d / np.sqrt(v)
        clear = (np.abs(z) >= Z_SYN) & (diff(h0)[0] * diff(h1)[0] > 0) & (full["y"]["n"] >= MIN_SYN) & (full["n"]["n"] >= MIN_SYN)
    takes = {k: 0.0 for k in ("tx", "nx", "txh", "nxh")}
    for t in work["syn"].values():
        for k in takes:
            takes[k] = takes[k] + t[k]
    with np.errstate(all="ignore"):
        take_y = takes["txh"] / takes["nxh"]
        take_n = (takes["tx"][:, None] - takes["txh"]) / (takes["nx"][:, None] - takes["nxh"])
    return dict(d=d, dv=v, clear=clear, y=full["y"], n=full["n"], take_y=take_y, take_n=take_n)


def upgraded_offers(work: dict, x: int) -> list:
    """[(label, win points, se, take rate, offers)] for plain and upgraded offers of card x."""
    cells, takes = {"Plain": [], "Upgraded": []}, {"Plain": [0, 0], "Upgraded": [0, 0]}
    for t in work["syn"].values():
        n0, s0 = t["n"] - t["nx"][x], t["s"] - t["sx"][x]
        for lab, n1, s1, tk in (("Plain", t["nx"][x] - t["nu"][x], t["sx"][x] - t["su"][x], t["tx"][x] - t["tu"][x]),
                                ("Upgraded", t["nu"][x], t["su"][x], t["tu"][x])):
            takes[lab][0] += tk
            takes[lab][1] += n1
            if n1 > 0 and n0 > 0:
                p = (s0 + s1) / (n0 + n1)
                cells[lab].append((n1, s1, n0, s0, p * (1 - p)))
    out = []
    for lab, c in cells.items():
        e, se, n = effect(c)
        if n >= 3000:
            out.append((lab, 100 * e, 100 * se, takes[lab][0] / takes[lab][1], n))
    return out


# ---- act bosses ----

def boss_effects(work: dict) -> dict:
    """(act, boss) -> arrays over cards: HP saved and deaths avoided per OFFER (with se), take rate, offers."""
    out = {}
    groups = defaultdict(list)
    for (act, enc, _), t in work["boss"].items():
        groups[act, enc].append(t)
    for key, strata in groups.items():
        acc = [0.0] * 7
        for t in strata:
            n1, n0 = t["nx"], t["n"] - t["nx"]
            with np.errstate(all="ignore"):
                ok = (n1 > 0) & (n0 > 0)
                w = np.where(ok, n1 * n0 / (n1 + n0), 0)
                inv = np.where(ok, 1 / n1 + 1 / n0, 0)
                var_hp = max(t["q"] / t["n"] - (t["s"] / t["n"]) ** 2, 0)
                p = t["d"] / t["n"]
                hp = np.where(ok, t["sx"] / n1 - (t["s"] - t["sx"]) / n0, 0)
                dd = np.where(ok, t["dx"] / n1 - (t["d"] - t["dx"]) / n0, 0)
            for i, v in enumerate((w, w * hp, w * w * var_hp * inv, w * dd, w * w * p * (1 - p) * inv,
                                   np.where(ok, n1, 0), t["tx"])):
                acc[i] = acc[i] + v
        w, hp, vhp, dd, vdd, n1, tx = acc
        with np.errstate(all="ignore"):
            out[key] = dict(hp=-hp / w, hp_se=np.sqrt(vhp) / w, deaths=-100 * dd / w, deaths_se=100 * np.sqrt(vdd) / w,
                            take=tx / n1, n=n1, fights=sum(t["n"] for t in strata))
    return out


# ---- the page ----

class Data:
    def __init__(self, db: str, folder: str, copies: str, links: str | None = None):
        import build_offers
        globals()["TIERS"] = build_offers.TIERS if " AS se" in build_offers.TIERS else load_tiers_sql()
        con = duckdb.connect(db, read_only=True)
        self.reward = {a: lists(con, "reward", f"act = {a}" if a else "") for a in range(5)}
        self.shop = lists(con, "shop", only=set(self.reward[0]))
        self.situ = {g: [(lab, lists(con, "reward", w)) for lab, w in rows] for g, rows in SITUATIONS.items()}
        self.copies = copies_section.Copies(copies)
        self.links = {}  # event name -> its link cell on the published pages (a later publish step adds those links)
        for f in Path(links).glob("*.md") if links else []:
            for m in re.finditer(r"(?m)^\| (\[([^\]]+)\]\(\.\./(?:events|neow)/[^)]+\)) \|", f.read_text(encoding="utf-8")):
                self.links[m[2]] = m[1]
        self.work = load_work(folder)
        self.ci = {c: i for i, c in enumerate(self.work["cards"])}
        self.syn = synergies(self.work)
        self.boss = boss_effects(self.work)
        # cards Ironclad is offered after fights (the guides), best first
        self.cards = sorted((c for c in self.reward[0] if c not in STARTERS),
                            key=lambda c: (TIER_ORDER.index(self.reward[0][c]["tier"]), -self.reward[0][c]["extra"]))


def link(name: str, D: Data) -> str:
    return f"[{name}]({slug(name)}.md)" if name in D.reward[0] or name in STARTERS else name


def held_names(D: Data) -> list[str]:
    """The Y axis of the synergy arrays, in extract.py's order."""
    return D.work["cards"] + D.work["relics"] + D.work["potions"]


def held_link(D: Data, y: int) -> str:
    """y: index into held_names (what a run holds) -> a link to its guide ."""
    name, cards = held_names(D)[y], len(D.work["cards"])
    if y < cards:
        return link(name, D)
    return f"[{name}](../{'relics' if y < cards + len(D.work['relics']) else 'potions'}/{slug(name)}.md)"


def partners(D: Data, card: str, kind: str, good: bool, most: int) -> list[int]:
    S, x = D.syn, D.ci[card]
    names = held_names(D)
    start = 0
    for k in ("card", "relic", "potion"):
        n = len(D.work[k + "s"])
        if k == kind:
            break
        start += n
    ys = [y for y in range(start, start + n)
          if S["clear"][x, y] and (S["d"][x, y] > 0) == good and names[y] != card and names[y] not in STARTERS]
    return sorted(ys, key=lambda y: -abs(S["d"][x, y]))[:most]


def explain(item: str, anchor: str, held: str = "card or relic") -> list[str]:
    """How to read the "Better with" / "Worse with" tables. The bar a case has to pass is in METHOD.md."""
    return [f"**Does it get better or worse with what you already hold?** Numbers are extra Heart wins per 100 runs offered "
            f"this {item}.", "",
            f"- **With it:** what being offered this {item} is worth to runs already holding that {held}.",
            "- **Without:** what it is worth to runs not holding it.",
            "- **Better or worse than expected** (\"Difference\" in the table): how far \"With it\" is from what you would "
            "expect if the two did not interact. Plus is a synergy, minus is a clash.", "",
            "\"Expected\" is not the same as \"Without\", because runs that lose more often have more to gain. These are strong "
            f"hints, not proof ([how they are picked](../METHOD.md#{anchor})).", ""]


def synergy_section(D: Data, card: str) -> list[str]:
    S, x = D.syn, D.ci[card]
    out = ["## Synergies and anti-synergies", "",
           *explain("card", "card-guides", "card, relic or potion"),
           "A potion counts as held if it was in a slot when the card was offered. Potions get used up and replaced, and which "
           "ones a run still has depends on how the AI has been playing, so read potion rows with more caution.", ""]
    for good, title in ((True, "Better with"), (False, "Worse with")):
        rows = []
        for kind in ("card", "relic", "potion"):
            for y in partners(D, card, kind, good, 6):
                rows.append([held_link(D, y), kind, f"{plus(S['y']['extra'][x, y])} ±{2 * S['y']['var'][x, y] ** .5:.2f}",
                             f"{plus(S['y']['extra'][x, y] - S['d'][x, y])}", f"{plus(S['d'][x, y])} ±{2 * S['dv'][x, y] ** .5:.2f}",
                             f"{plus(S['n']['extra'][x, y])} ±{2 * S['n']['var'][x, y] ** .5:.2f}",
                             f"{100 * S['take_y'][x, y]:.0f}% / {100 * S['take_n'][x, y]:.0f}%", num(S["y"]["n"][x, y])])
        out += [f"### {title}", ""]
        out += [table(["Already held", "", "Value with it", "Expected", "Difference", "Value without it", "Taken with / without", "n with it"], rows)
                if rows else "No card, relic or potion passes the bar.", ""]
    out += ["Potions are not covered: the tables these guides are built from do not record which potions a run was holding.", ""]
    return out


def boss_section(D: Data, card: str) -> list[str]:
    x = D.ci[card]
    rows = []
    for act, bosses in BOSSES.items():
        for b in bosses:
            e = D.boss.get((act, b))
            if e is None or e["n"][x] < 3000:
                continue
            take = e["take"][x]
            if take < 0.05:
                rows.append([f"{'Act ' + str(act)}: {b}", "–", "–", f"{100 * take:.0f}%", num(e["n"][x])])
                continue
            rows.append([f"Act {act}: {b}", signed(e["hp"][x] / take, e["hp_se"][x] / take, 1),
                         signed(e["deaths"][x] / take, e["deaths_se"][x] / take, 2), f"{100 * take:.0f}%", num(e["n"][x])])
    out = ["## Against the bosses", ""]
    if not rows:
        return out + ["Too rarely offered to measure.", ""]
    return out + [
        "What one taken copy is worth in that fight: runs offered the card earlier (in that act; any act for Act 4) against "
        "runs offered something else. Which boss a run meets is random too. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told "
        "from zero. – = taken under 5% of the time.", "",
        table(["Boss", "HP saved", "Deaths avoided per 100", "Taken", "n offered"], rows), "",
        "This assumes that seeing the card without taking it changes nothing. It only counts runs that reached the fight.", ""]


def event_section(D: Data, card: str) -> list[str]:
    W_ = D.work
    rows, total = [], []
    for (ev, c), (gained, lost, up) in W_["did"].items():
        if c != card:
            continue
        trans = min(W_["trans"].get((ev, c), 0), lost)
        removed = lost - trans
        acted = removed + up + trans
        if gained + acted < 200:
            continue
        held = W_["held"].get((ev, c), 0)
        cell = lambda v: num(v) if v else "–"
        rows.append((gained + acted, [D.links.get(ev, ev), cell(gained), cell(removed), cell(trans), cell(up),
                                      rate(acted, held) if acted and held >= 500 else "–", cell(held)]))
    rows.sort(key=lambda r: -r[0])
    out = ["## Events", ""]
    if rows:
        out += ["What events (Neow included) did to copies of this card across all 5M games (Neow includes what the relic "
                "it gave did, such as Pandora's Box). Normal card rewards after an "
                "event's fight are not counted. \"Changed\" = removed, transformed or upgraded; over 100 means more than one "
                "copy per visit.", "",
                table(["Event", "Added", "Removed", "Transformed", "Upgraded", "Changed per 100 visits holding it", "Visits holding it"],
                      [r for _, r in rows[:10]]), ""]
    else:
        out += ["No event touched this card more than 200 times.", ""]
    had = W_["had"].get(card, 0)
    up, gone = W_["picks"].get(("CAMPFIRE", card), 0), W_["picks"].get(("SHOP", card), 0)
    if had:
        per = lambda n: rate(n, had, 1) if n else "0"
        out += [f"Outside events: campfire upgrades {num(up)} ({per(up)} per 100 runs that had it), "
                f"shop removals {num(gone)} ({per(gone)} per 100). n = {num(had)} runs had it.", ""]
    return out


def timing_sections(D: Data, card: str) -> list[str]:
    out = ["## By act", ""]
    rows = []
    for a in range(5):
        r = D.reward[a].get(card)
        if r:
            rows.append([f"Act {a}" if a else "All acts", r["tier"], signed(r["extra"], r["se"]), f"{100 * r['take']:.0f}%", num(r["offered"])])
    s = D.shop.get(card)
    if s:
        rows.append(["Shop (all acts)", s["tier"], signed(s["extra"], s["se"]), f"{100 * s['take']:.0f}% bought", num(s["offered"])])
    out += [table(["Offered in", "Tier", "Wins per 100", "Taken", "n offered"], rows), "",
            "Tier letters rank cards within one row's list only; compare the numbers across rows. Skip (shop row) = the AI buys "
            "it under 10% of the time, so it gets no tier. An act row is when the card was offered; its number is still whether the "
            "whole run killed the Heart, not how the card does in that act's fights.", "",
            "## When to take it", ""]
    for group, cells in D.situ.items():
        rows = [[lab, signed(l[card]["extra"], l[card]["se"]), f"{100 * l[card]['take']:.0f}%", num(l[card]["offered"])]
                for lab, l in cells if card in l]
        out += [table([group, "Wins per 100", "Taken", "n offered"], rows), ""]
    u = upgraded_offers(D.work, D.ci[card])
    if len(u) == 2:
        out += [table(["Offered as", "Wins per 100", "Taken", "n offered"],
                      [[lab, signed(e, se), f"{100 * t:.0f}%", num(n)] for lab, e, se, t, n in u]), ""]
    return out + copies_section.section(D.copies, card)


def summary(D: Data, card: str) -> list[str]:
    r = D.reward[0][card]
    e, se, take = r["extra"], r["se"], r["take"]
    if abs(e) < 2 * se:
        head = "Being offered it makes no measurable difference."
    else:
        head = f"Being offered it is worth {plus(e)} Heart wins per 100 runs" + (" (better than an average offer)." if e > 0 else " (worse than an average offer).")
    if take < 0.1:
        head += f" The AI takes it only {100 * take:.0f}% of the time, so this mostly reflects a wasted offer slot, not how bad taking it is."
    else:
        head += f" The AI takes it {100 * take:.0f}% of the time."
    out = [f"**Tier {r['tier']}** card reward, ranked {D.cards.index(card) + 1} of {len(D.cards)}. {head}", ""]
    acts = {a: D.reward[a][card] for a in (1, 2, 3) if card in D.reward[a]}
    bullets = []
    if len(acts) == 3 and take >= 0.1:
        best = max(acts, key=lambda a: acts[a]["take"])
        worst = min(acts, key=lambda a: acts[a]["take"])
        if acts[best]["take"] - acts[worst]["take"] >= 0.1:
            bullets.append(f"**Timing:** picked most in Act {best} ({100 * acts[best]['take']:.0f}%), least in Act {worst} ({100 * acts[worst]['take']:.0f}%).")
    bullets += copies_section.summary_bullets(D.copies, card)
    for good, lab in ((True, "Pairs well with"), (False, "Loses value with")):
        ys = partners(D, card, "card", good, 3) + partners(D, card, "relic", good, 2) + partners(D, card, "potion", good, 1)
        ys.sort(key=lambda y: -abs(D.syn["d"][D.ci[card], y]))
        if ys:
            bullets.append(f"**{lab}:** " + ", ".join(held_link(D, y) for y in ys[:4]) + ".")
    return out + [f"- {b}" for b in bullets] + [""]


def page(D: Data, card: str) -> str:
    lines = [f"# {card}", "", "[All card guides](README.md) · A20 Ironclad · played by an AI, not a human", ""]
    lines += summary(D, card) + timing_sections(D, card) + synergy_section(D, card) + boss_section(D, card) + event_section(D, card)
    return "\n".join(lines).rstrip() + "\n"


def starter_page(D: Data, card: str) -> str:
    lines = [f"# {card}", "", "[All card guides](README.md) · A20 Ironclad · played by an AI, not a human", "",
             "A starting card. It is never offered as a reward, so it has no tier, pick rate, synergy or boss numbers. "
             "What matters is when to upgrade or get rid of it.", ""]
    return "\n".join(lines + event_section(D, card)).rstrip() + "\n"


def lifts_most(D: Data, card: str) -> str:
    """The card whose offer gains the most once this one is held: the synergy tables read the other way, same bar."""
    S, y, names = D.syn, D.ci[card], D.work["cards"]
    # (as for relics, a card the AI takes under 10% of the time either way cannot really be helped: such a hit is chance)
    xs = [x for x, c in enumerate(names) if S["clear"][x, y] and S["d"][x, y] > 0 and c != card and c not in STARTERS
          and max(S["take_y"][x, y], S["take_n"][x, y]) >= .10]
    return names[max(xs, key=lambda x: S["d"][x, y])] if xs else "–"


def index_page(D: Data) -> str:
    lines = ["# Card guides: A20 Ironclad", "", "[Main page](../README.md)", "",
             "How to value each card, from 5,000,000 games played by the Apotheosis AI (it wins 93.7% of them). "
             "These are that AI's results, not a human's.", "",
             "## How to read a guide", "",
             "- **Wins per 100** = extra Heart kills per 100 runs that were *offered* the card, against runs offered something "
             "else in the same spot. Offers are random, so this is close to an experiment. [Method](../METHOD.md).",
             "- **Card rewards and shop cards have different baselines.** Do not compare numbers across these lists.",
             "- It answers \"should I care that I am offered it?\". A card the AI rarely takes scores near the cost of a wasted "
             "offer, whether or not taking it would be bad.",
             "- **n** is the number of offers behind a number. ± = 2 standard errors, about a 95% range. (Brackets) = that range includes zero.",
             "- **Copies** = how many are worth seeking: the first ones that each still beat an average offer (+ = too few runs "
             "to say about more, 0 = not even the first). See each guide for the detail.",
             "- **Card it lifts most** = the card reward whose value rises the most once you hold this card. – = no card "
             "passes the bar used in the guides' synergy tables.",
             "- **Tiers** (S to F) compare cards within one list, as in the [tier list images](../tier-lists/README.md).",
             "- Upgraded and plain copies count together unless a table says otherwise.", ""]
    for source, title, verb in ((D.reward[0], "Card rewards", "Taken"), (D.shop, "Shop cards", "Bought")):
        lines += [f"## {title}", ""]
        for t in TIER_ORDER + ["Skip"]:
            group = sorted((c for c in D.cards if c in source and source[c]["tier"] == t), key=lambda c: -source[c]["extra"])
            if not group:
                continue
            rows = [[link(c, D), signed(source[c]["extra"], source[c]["se"]), f"{100 * source[c]['take']:.0f}%",
                     num(source[c]["offered"]),
                     *([copies_section.take_up_to(*copies_section.stops(D.copies, c))] if title == "Card rewards" else []),
                     lifts_most(D, c)] for c in group]
            label = f"Tier {t}" if t in TIER_ORDER else t
            lines += [f"### {label}", "", table(["Card", "Wins per 100", verb, "n offered", *(["Copies"] if title == "Card rewards" else []),
                                       "Card it lifts most"], rows), ""]
    lines += ["## Starting cards", "",
              "These are never offered as a reward, so they are not rated. Their pages show what events, campfires and shops "
              "do to them.", "", ", ".join(link(c, D) for c in STARTERS), ""]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--db", default="work/offers.duckdb")
    ap.add_argument("--work", default="work/guides")
    ap.add_argument("--copies", default="work/copies.parquet")
    ap.add_argument("--links", help="published cards/ folder to keep its event links from")
    ap.add_argument("--out", default="cards")
    a = ap.parse_args()
    D = Data(a.db, a.work, a.copies, a.links)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pages = {"README": index_page(D), **{slug(c): page(D, c) for c in D.cards},
             **{slug(c): starter_page(D, c) for c in STARTERS}}
    for name, text in pages.items():
        (out / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(D.cards)} card guides + {len(STARTERS)} starters + index from {D.work['files']} extract files -> {out}")


if __name__ == "__main__":
    main()
