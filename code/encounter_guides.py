"""STS-81: the enemy tier list and one guide per encounter, from encounter_extract.py's sums (needs numpy + pillow).

    python encounter_guides.py --work work --clone <clone of the public repo> --out enemies --images images

--clone is only read: which card, relic, potion and event pages exist (for links).

Deadliness = deaths per 100 fights "at equal HP": each encounter's death rate in the four HP-going-in bands, averaged with
the same weights for every encounter (the share of all fights entered in each band)."""
from __future__ import annotations

import argparse
import json
import math
import pickle
from collections import defaultdict
from pathlib import Path

import numpy as np

import tierdraw
from encounter_extract import DECK_CUTS, FLOOR_GROUP, N_DK, N_FG, N_HP, STRATA
from guidelib import effect, num, plus, slug, table

HP_BANDS = ("under 35%", "35-59%", "60-84%", "85%+")
ROOM = {"MONSTER": "Hallway fight", "ELITE": "Elite", "BOSS": "Boss", "EVENT": "Event fight"}
ROOM_PLURAL = {"BOSS": "Bosses", "ELITE": "Elites", "EVENT": "Event fights", "MONSTER": "Hallway fights"}
ROOM_ORDER = ("BOSS", "ELITE", "EVENT", "MONSTER")
# deaths per 100 fights at equal HP, at least this much
CUTS = (("S", 2.0), ("A", 1.0), ("B", .5), ("C", .2), ("D", .05), ("F", 0.0))
TIERS = [t for t, _ in CUTS]
MIN_ITEM = 5000      # fights with the item and without it before it is ranked
MIN_FLOOR = 2000     # fights before a floor gets its own row
BEST = 8
# every card the game types as a curse (obtainable ones): known to be bad, so listed apart from the cards to watch out for
CURSES = frozenset(("Ascender's Bane", "Clumsy", "Curse of the Bell", "Decay", "Doubt", "Injury", "Necronomicurse",
                    "Normality", "Pain", "Parasite", "Pride", "Regret", "Shame", "Writhe"))
STARTERS = ("Strike", "Defend", "Bash")
WATCH = "Card to watch out for"  # charts.py draws the table with this heading
HEAD = "[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human"


class Data:
    def __init__(self, work: Path):
        base: dict = defaultdict(float)
        self.drunk, self.via = defaultdict(lambda: np.zeros(2)), defaultdict(int)
        self.games = 0
        self.V = None
        for f in sorted(work.glob("e*.pkl")):
            with open(f, "rb") as fh:
                p = pickle.load(fh)
            if self.V is None:
                self.V = {k: p[k] for k in ("cards", "relics", "potions", "encs")}
                n = len(self.V["encs"]) * STRATA
                NY = len(self.V["cards"]) + len(self.V["relics"]) + len(self.V["potions"])
                self.all, self.held = np.zeros((n, 3)), np.zeros((n, NY, 3))
            assert all(p[k] == v for k, v in self.V.items()), f
            self.games += p["games"]
            self.all[p["keys"]] += p["all"]
            self.held[p["keys"]] += p["held"]
            for e, band, floor, *v in p["base"]:
                base[e, band, floor] = base[e, band, floor] + np.array(v, np.float64)
            for e, potion, uses, fights in p["drunk"]:
                self.drunk[e, potion] += (uses, fights)
            for e, event, c in p["via"]:
                self.via[e, event] += c
        self.base = dict(base)  # (e, band, floor) -> n, died, lost, lost^2, turns, potions, fights with a potion, net, net^2
        self.encs = self.V["encs"]
        band_n = np.zeros(N_HP)
        for (e, b, _), v in self.base.items():
            band_n[b] += v[0]
        self.weights = band_n / band_n.sum()
        self.total_deaths = sum(v[1] for v in self.base.values())
        self.stats = [self.stat(e) for e in range(len(self.encs))]
        names = [k[2] for k in self.encs]
        self.title, self.file = [], []
        for act, room, name in self.encs:
            twin = names.count(name) > 1 and room == "EVENT"
            event = twin or name.endswith(" Event")
            name = name.removesuffix(" Event")
            self.title.append(f"{name} (event fight)" if event else name)
            self.file.append(slug(name) + ("-event" if event else ""))
        assert len(set(self.file)) == len(self.file), "two encounters share a file name"

    def total(self, e: int, where=lambda band, floor: True) -> np.ndarray:
        out = np.zeros(9)
        for (e_, b, f), v in self.base.items():
            if e_ == e and where(b, f):
                out += v
        return out

    def stat(self, e: int) -> dict:
        n, died, lost, _, turns, pots, with_pot = self.total(e)[:7]
        bands = [self.total(e, lambda b, f, k=k: b == k) for k in range(N_HP)]
        have = [k for k in range(N_HP) if bands[k][0] > 0]
        w = np.array([self.weights[k] for k in have])
        rate = np.array([bands[k][1] / bands[k][0] for k in have])
        hp_lost = np.array([bands[k][2] / bands[k][0] for k in have])
        adj = float(100 * (w * rate).sum() / w.sum())
        return dict(n=n, died=died, raw=100 * died / n, adj=adj, lost=100 * lost / n,
                    adj_lost=float(100 * (w * hp_lost).sum() / w.sum()), turns=turns / n, pots=pots / n,
                    with_pot=100 * with_pot / n, bands=bands, high=100 * bands[3][0] / n,
                    tier=next(t for t, c in CUTS if adj >= c))

    def items(self, e: int) -> dict[str, list]:
        """kind -> [(name, HP lost difference, its se, deaths per 100 difference, its se, fights holding it)]: holding it
        against not, matched on HP band, floor group and deck size group."""
        lo = e * STRATA
        A, H = self.all[lo:lo + STRATA], self.held[lo:lo + STRATA]
        band_of = (np.arange(STRATA) // N_DK) // N_FG
        var_lost = np.zeros(N_HP)
        for b in range(N_HP):
            n, lost, sq = self.total(e, lambda band, f: band == b)[[0, 7, 8]]
            var_lost[b] = max(sq / n - (lost / n) ** 2, 1e-9) if n else 1e-9
        used = np.nonzero(A[:, 0])[0]
        out: dict = {}
        offset = 0
        for kind in ("cards", "relics", "potions"):
            rows = []
            for i, name in enumerate(self.V[kind]):
                y = offset + i
                n1 = H[used, y, 0].sum()
                if n1 < MIN_ITEM or A[used, 0].sum() - n1 < MIN_ITEM:
                    continue
                lost_cells, died_cells = [], []
                for s in used:
                    n, d, l = A[s]
                    h1, hd, hl = H[s, y]
                    p = d / n
                    lost_cells.append((h1, hl, n - h1, l - hl, var_lost[band_of[s]]))
                    died_cells.append((h1, hd, n - h1, d - hd, max(p * (1 - p), 1e-9)))
                dl, sl, m = effect(lost_cells)
                dd, sd, _ = effect(died_cells)
                if m >= MIN_ITEM and not math.isinf(sl):
                    rows.append((name, 100 * dl, 100 * sl, 100 * dd, 100 * sd, n1))
            out[kind] = sorted(rows, key=lambda r: r[1])
            offset += len(self.V[kind])
        return out


def pc(x: float) -> str:
    """A death rate, per 100."""
    if x == 0:
        return "0"
    if x < .005:
        return "<0.01"
    return f"{x:.2f}"


def diff(x: float, se: float, digits: int) -> str:
    s = f"{plus(x, digits)} ±{2 * se:.{digits}f}"
    return f"({s})" if abs(x) < 2 * se else s


def where(k: tuple) -> str:
    return f"Act {k[0]} {ROOM[k[1]].lower()}"


class Site:
    def __init__(self, D: Data, clone: Path, tested: Path):
        self.D = D
        self.tested = json.loads(tested.read_text())["cards"]
        self.pages = {k: {p.stem for p in (clone / k).glob("*.md")} for k in ("cards", "relics", "potions", "events")}

    def link(self, name: str, kind: str) -> str:
        return f"[{name}](../{kind}/{slug(name)}.md)" if slug(name) in self.pages[kind] else name

    def me(self, e: int) -> str:
        return f"[{self.D.title[e]}]({self.D.file[e]}.md)"


def item_table(S: Site, rows: list, kind: str, head: str) -> list[str]:
    body = [[S.link(r[0], kind), diff(r[1], r[2], 2), diff(r[3], r[4], 3), num(r[5])] for r in rows]
    return [f"**{head}**", "", table([kind[:-1].capitalize(), "HP lost", "Deaths per 100", "n fights holding it"], body), ""]


def clear(rows: list, sign: int, n: int = BEST) -> list:
    """The n rows clearly on one side (sign -1: less HP lost, 1: more), biggest first. Never a curse."""
    hit = [r for r in rows if sign * r[1] > 0 and abs(r[1]) >= 2 * r[2] and r[0] not in CURSES]
    return sorted(hit, key=lambda r: -sign * r[1])[:n]


def watch_table(S: Site, rows: list) -> list[str]:
    body = [[S.link(r[0], "cards"), diff(r[1], r[2], 2), diff(r[3], r[4], 3), num(r[5])] for r in rows]
    return ["**Cards to watch out for**", "", table([WATCH, "Extra HP lost", "Deaths per 100", "n fights holding it"], body), ""]


def curse_table(S: Site, rows: list) -> list[str]:
    body = [[S.link(r[0], "cards"), diff(r[1], r[2], 2), diff(r[3], r[4], 3), num(r[5])]
            for r in sorted(rows, key=lambda r: -r[1]) if r[0] in CURSES]
    if not body:
        return []
    return ["**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held "
            "the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in "
            "brackets: cannot be told from no effect).", "",
            table(["Curse", "HP lost", "Deaths per 100", "n fights holding it"], body), ""]


# ---- the card test (card_fights.py) ----

def tested_rows(S: Site, e: int) -> list:
    """(card, extra HP lost with it, its se, deaths per 100, its se, decks, against similar fights or None, its se)."""
    name, room = S.D.encs[e][2], S.D.encs[e][1]
    if room == "EVENT":
        return []
    return [(c, *v["lost"], *v["dead"], v["n"], *v.get("extra", (None, None)))
            for c, v in S.tested.get(name, {}).items()]


def clearly(rows: list, sign: int, n: int = BEST) -> list:
    """The n cards clearly on one side (sign 1: cost HP, -1: save it), biggest first. Not the starting cards."""
    hit = [r for r in rows if sign * r[1] > 0 and abs(r[1]) >= 2 * r[2] and r[0] not in STARTERS]
    return sorted(hit, key=lambda r: -sign * r[1])[:n]


def tested_table(S: Site, rows: list, first: str, second: str) -> str:
    similar = any(r[6] is not None for r in rows)
    body = [[S.link(r[0], "cards"), diff(r[1], r[2], 2), diff(r[3], r[4], 3),
             *([diff(r[6], r[7], 2)] if similar else []), num(r[5])] for r in rows]
    head = [first, second, "Deaths per 100", *(["Compared with similar fights"] if similar else []), "Decks tested"]
    return table(head, body)


def cards_section(S: Site, e: int, observed: list) -> list[str]:
    rows = tested_rows(S, e)
    if not rows:
        twin = S.D.encs[e][2].removesuffix(" Event")
        other = next((i for i, k in enumerate(S.D.encs) if k[2] == twin and k[1] != "EVENT"), None)
        return ["## Cards", "", "Cards have not been tested in this event fight."
                + (f" The same enemy was tested on {S.me(other)}." if other is not None else ""), ""]
    decks = sorted(r[5] for r in rows)[len(rows) // 2]
    similar = any(r[6] is not None for r in rows)
    out = ["## Cards: tested in this fight", "",
           f"Real decks from the published games fought {S.D.title[e]} twice: as they were, and with one copy of the card "
           f"taken out, played by the same AI ({decks:,} decks for most cards). **Extra HP lost** is how much more the "
           "fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear "
           "results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). "
           "It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking."
           + (" **Compared with similar fights** (in the tables) is this result minus the same test against the other fights "
              "of this kind and act: above zero, the card does worse here than there." if similar else ""), ""]
    worse, better = clearly(rows, 1), clearly(rows, -1)
    if worse:
        out += ["**Cards to watch out for**", "", tested_table(S, worse, WATCH, "Extra HP lost"), ""]
    else:
        out += ["No card clearly cost HP here.", ""]
    if better:
        out += ["**Cards that help most**", "", tested_table(S, better, "Card", "HP lost"), ""]
    start = sorted((r for r in rows if r[0] in STARTERS), key=lambda r: -r[1])
    if start:
        out += ["**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table "
                "below.", "", tested_table(S, start, "Starting card", "Extra HP lost"), ""]
    return out + curse_table(S, observed)


def items_section(S: Site, items: dict) -> list[str]:
    """Relics and potions, which were not tested: runs that held them against runs that did not."""
    out = ["## Relics and potions that go with doing better or worse", "",
           "These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going "
           "in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so "
           "healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** "
           "which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are "
           "closer to chance, since drops are random." + (" Smoke Bomb escapes the fight, which is why it looks so good."
                                                          if any(r[0] == "Smoke Bomb" for r in items["potions"]) else ""), ""]
    for kind, label in (("relics", "Relics"), ("potions", "Potions")):
        rows = items[kind]
        if not rows:
            continue
        better, worse = clear(rows, -1), clear(rows, 1)
        out += [f"### {label}", ""]
        if better:
            out += item_table(S, better, kind, "Less HP lost with it")
        if worse:
            out += item_table(S, worse, kind, "More HP lost with it")
    return out


def page(S: Site, e: int, rank: int, peers: list[int]) -> str:
    D, s = S.D, S.D.stats[e]
    act, room, name = D.encs[e]
    items = D.items(e)
    peer_rank = peers.index(e) + 1
    low, high = s["bands"][0], s["bands"][3]
    out = [f"# {D.title[e]}", "", HEAD, "",
           f"**Tier {s['tier']}** · {where((act, room))}. Ranked {rank} of {len(D.encs)} overall, {peer_rank} of "
           f"{len(peers)} among Act {act} {ROOM_PLURAL[room].lower()}.", ""]
    events = sorted(((c, ev) for (e_, ev), c in D.via.items() if e_ == e), reverse=True)
    if room == "EVENT" and events:
        out += ["**Starts from:** " + ", ".join(S.link(ev, "events") for c, ev in events if c >= .01 * s["n"]) + ".", ""]
    out += ["## The short answer", "",
            f"- **It kills {pc(s['adj'])} per 100 fights** at equal HP ({pc(s['raw'])} as actually fought, "
            f"{num(s['died'])} deaths in {num(s['n'])} fights).",
            f"- **It takes {s['lost']:.1f}% of max HP** on average, over {s['turns']:.1f} turns. The AI drinks "
            f"{s['pots']:.2f} potions per fight ({s['with_pot']:.0f}% of fights use one or more)."]
    if low[0] >= 100 and high[0] >= 100:
        out.append(f"- **HP going in:** under 35% HP it kills {pc(100 * low[1] / low[0])} per 100; at 85%+ it kills "
                   f"{pc(100 * high[1] / high[0])}.")
    helps = clearly(tested_rows(S, e), -1, 3)
    if helps:
        out.append("- **Cards that help most here (tested):** " + ", ".join(S.link(r[0], "cards") for r in helps) + ".")
    for kind, label in (("relics", "relic"), ("potions", "potion")):
        good = clear(items[kind], -1, 3)
        if good:
            out.append(f"- **Goes with less HP lost ({label}s):** " + ", ".join(S.link(r[0], kind) for r in good) + ".")
    bad = clearly(tested_rows(S, e), 1, 3)
    if bad:
        out.append("- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): "
                   + ", ".join(f"{S.link(r[0], 'cards')} {plus(r[1], 1)}" for r in bad) + ".")
    out += ["", "## HP going in", ""]
    body = []
    for label, b in zip(HP_BANDS, s["bands"]):
        n, died, lost, _, turns, pots = b[:6]
        if n:
            body.append([label, pc(100 * died / n), f"{100 * lost / n:.1f}%", f"{pots / n:.2f}", num(n)])
    out += [table(["HP going in", "Deaths per 100", "HP lost", "Potions", "n fights"], body), "",
            "Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP "
            "lost can be smaller at low HP because a fight cannot take more than you have.", ""]
    floors = sorted({f for (e_, _, f) in D.base if e_ == e})
    body = []
    for f in floors:
        n, died, lost, _, turns = D.total(e, lambda b, f_, f=f: f_ == f)[:5]
        if n >= MIN_FLOOR:
            body.append([str(f), pc(100 * died / n), f"{100 * lost / n:.1f}%", f"{turns / n:.1f}", num(n)])
    if len(body) > 1:
        out += ["## By floor", "", table(["Floor", "Deaths per 100", "HP lost", "Turns", "n fights"], body), ""]
    drunk = sorted(((v[1], v[0], p) for (e_, p), v in D.drunk.items() if e_ == e), reverse=True)[:8]
    if drunk:
        out += ["## What the AI drinks here", "",
                table(["Potion", "Fights it was drunk in", "Share of fights"],
                      [[S.link(p, "potions"), num(f), f"{100 * f / s['n']:.1f}%"] for f, _, p in drunk]), ""]
    out += cards_section(S, e, items["cards"])
    out += items_section(S, items)
    if room == "BOSS" or act == 4:
        out += ["## More on this boss", "",
                "Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has "
                f"a table against every boss. The card and relic tables there compare runs that were offered the item with "
                "runs that were not, which is a fairer test than the one above."
                + (f" See also [events with {name} on the map](../events/boss-{slug(name)}.md)."
                   if f"boss-{slug(name)}" in S.pages["events"] else ""), ""]
    return "\n".join(out).rstrip() + "\n"


def chips(D: Data, order: list[int], note) -> list:
    rows = [(t, [(D.title[e].replace(" (event fight)", " (event)"), note(e), False) for e in order if D.stats[e]["tier"] == t])
            for t in TIERS]
    return [r for r in rows if r[1]]


def index(S: Site, order: list[int]) -> str:
    D = S.D
    bounds = ", ".join(f"**{t}** {c:g}+" if c else f"**{t}** less" for t, c in CUTS)
    out = ["# Enemy guides: A20 Ironclad", "", "[Main page](../README.md)", "",
           f"How deadly every fight is, from {D.games:,} games played by the Apotheosis AI (it wins 93.7% of them). These "
           "are that AI's results, not a human's.", "",
           "## How to read the tiers", "",
           "- **Deadliness = deaths per 100 fights at equal HP.** Runs arrive at different fights with different HP, so "
           "each fight's death rate is taken at four levels of HP going in (under 35%, 35-59%, 60-84%, 85%+ of max) and "
           "averaged with the same weights for every fight: the share of all fights entered at each level.",
           f"- **Tiers** are fixed lines on that number: {bounds}.",
           "- The shares used as weights: " + ", ".join(f"{b} HP {100 * w:.0f}%" for b, w in zip(HP_BANDS, D.weights))
           + ". A fight that runs usually reach healthy, like the Heart, scores above its plain death rate.",
           "- **As fought** is the plain death rate. **HP lost** is the average share of max HP the fight takes (HP going "
           "in minus the lowest point; a death counts as all of it), as fought.",
           "- **Compare within an act and fight type.** Equal HP does not make runs equal: decks in Act 3 are far stronger, "
           "only surviving runs get there, and the AI chooses which elites to walk into. Only runs that collect the keys "
           "see Act 4.",
           "", "## Enemy tiers", "", "![Enemy tiers](../images/enemies.jpg)", ""]
    head = ["Enemy", "Where", "Tier", "Deaths per 100 at equal HP", "As fought", "HP lost", "Turns", "Potions", "n fights"]

    def row(e: int) -> list[str]:
        s = D.stats[e]
        return [S.me(e), where(D.encs[e]), s["tier"], pc(s["adj"]), pc(s["raw"]), f"{s['lost']:.1f}%",
                f"{s['turns']:.1f}", f"{s['pots']:.2f}", num(s["n"])]

    out += ["### The whole list", "", table(head, [row(e) for e in order]), ""]
    out += ["## Where the runs actually die", "",
            "A fight can be dangerous and rare. This counts every death in the data by the fight it happened in.", "",
            table(["Enemy", "Where", "Share of all deaths", "Runs that die there, per 1,000 games"],
                  [[S.me(e), where(D.encs[e]), f"{100 * D.stats[e]['died'] / D.total_deaths:.1f}%",
                    f"{1000 * D.stats[e]['died'] / D.games:.1f}"]
                   for e in sorted(order, key=lambda e: -D.stats[e]["died"])[:15]]), ""]
    out += ["## By act and fight type", ""]
    for act in (1, 2, 3, 4):
        mine = [e for e in order if D.encs[e][0] == act]
        out += [f"### Act {act}", "", f"![Act {act}](../images/enemies-act{act}.jpg)", ""]
        for room in ROOM_ORDER:
            group = [e for e in mine if D.encs[e][1] == room]
            if not group:
                continue
            body = []
            for e in group:
                s = D.stats[e]
                by_band = [pc(100 * b[1] / b[0]) if b[0] >= 500 else "–" for b in s["bands"]]
                body.append([S.me(e), s["tier"], pc(s["adj"]), *by_band, f"{s['lost']:.1f}%", num(s["n"])])
            out += [f"**{ROOM_PLURAL[room]}** (deaths per 100, by HP going in)", "",
                    table(["Enemy", "Tier", "At equal HP", *HP_BANDS, "HP lost", "n fights"], body), ""]
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--work", default="work")
    ap.add_argument("--clone", required=True)
    ap.add_argument("--out", default="enemies")
    ap.add_argument("--images", default="images")
    ap.add_argument("--cards", default=str(Path(__file__).with_name("card_fights.json")), help="card_fights.py's report")
    a = ap.parse_args()
    D = Data(Path(a.work))
    S = Site(D, Path(a.clone), Path(a.cards))
    out, images = Path(a.out), Path(a.images)
    out.mkdir(parents=True, exist_ok=True)
    order = sorted(range(len(D.encs)), key=lambda e: (-D.stats[e]["adj"], -D.stats[e]["lost"]))
    for rank, e in enumerate(order, 1):
        peers = [x for x in order if D.encs[x][:2] == D.encs[e][:2]]
        (out / f"{D.file[e]}.md").write_text(page(S, e, rank, peers), encoding="utf-8", newline="\n")
    (out / "README.md").write_text(index(S, order), encoding="utf-8", newline="\n")
    notes = ["Tiers: deaths per 100 fights, at the same HP going in for every fight. The number under each name.",
             tierdraw.CREDIT]
    tierdraw.draw(str(images / "enemies.jpg"), "Enemies: how deadly is each fight?",
                  "Deaths per 100 fights at equal HP, and the act. A20 Ironclad.",
                  chips(D, order, lambda e: f"{pc(D.stats[e]['adj'])} · act {D.encs[e][0]}"), notes, chip_w=206)
    for act in (1, 2, 3, 4):
        tierdraw.draw(str(images / f"enemies-act{act}.jpg"), f"Enemies: act {act}",
                      "Deaths per 100 fights at equal HP, and the fight type. A20 Ironclad.",
                      chips(D, [e for e in order if D.encs[e][0] == act],
                            lambda e: f"{pc(D.stats[e]['adj'])} · {ROOM[D.encs[e][1]].split()[0].lower()}"),
                      notes, chip_w=206)
    print(f"{len(order)} enemy pages, {D.games:,} games")


if __name__ == "__main__":
    main()
