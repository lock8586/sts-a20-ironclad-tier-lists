"""STS-65: the event tier list and one guide per event, from event_extract.py's sums (needs numpy + pillow).

    python event_guides.py --work work --cards ../cards --relics ../relics --out events --images images
--cards / --relics are the published guide folders: links, and which of them mention each event.

Two different questions, kept apart on every page:
  * drawing the event (which event a ? room gives is the game's RNG): close to an experiment -> tiers.
  * pressing a button: the AI's choice, matched on act, floor, HP, gold and deck size only -> a lead, not proof.
"""

from __future__ import annotations

import argparse
import json
import math
import pickle
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

import dead_adventurer
import event_repeat
import tierdraw
from event_text import EVENTS as TEXT
from event_text import LABELS, READS, TITLES, WHEN
from guidelib import TIER_ORDER, effect, num, plus, signed, slug, table, tiers

BOSSES = {1: ("The Guardian", "Hexaghost", "Slime Boss"), 2: ("The Champ", "The Collector", "Bronze Automaton"),
          3: ("Awakened One", "Time Eater", "Donu and Deca")}
HP_BANDS = ("under 35%", "35-59%", "60-84%", "85%+")
GOLD_BANDS = ("under 35", "35-49", "50-74", "75-149", "150-299", "300+")  # (event_extract.py's strata)
OPT_GOLD = ("under 75", "75-199", "200+")
MIN_BUTTON = 1000    # presses (and screens without it) before a button is compared
MIN_SHARE = .01      # ... and the share of screens on each side
MIN_SYN = 3000       # drawn visits holding the card / relic
MIN_BOSS = 5000      # visits before an event is rated against one boss
MIN_ITEM = 1500      # visits that gave an item before it is ranked
HEAD = "[All event guides](README.md) · A20 Ironclad · played by an AI, not a human"


def title(e: str) -> str:
    return TITLES.get(e, e)


def add(into: dict, part: dict) -> None:
    for k, v in part.items():
        a = into.get(k)
        into[k] = list(v) if a is None else [x + y for x, y in zip(a, v)]


class Data:
    def __init__(self, work: str, cards: str, relics: str, picks: str, repeat: str, dead: str):
        files = sorted(Path(work).glob("e*.pkl"))
        if not files:
            raise SystemExit(f"no event_extract.py output in {work}")
        tot = {k: {} for k in ("got", "elig", "bgot", "belig", "options", "sub", "subn", "bvisit")}
        held: dict = {}
        for f in files:
            with open(f, "rb") as fh:
                W = pickle.load(fh)
            for k, v in tot.items():
                add(v, W[k])
            for k, cell in W["held"].items():
                if k in held:
                    for a, b in zip(held[k], cell):
                        a += b
                else:
                    held[k] = cell
        self.events, self.cards, self.relics = W["events"], W["cards"], W["relics"]
        self.files = len(files)
        self.dead = dead_adventurer.load(dead)  # STS-96: Dead Adventurer has a page top of its own
        self.repeat = event_repeat.load(repeat)  # event -> its whole visits (buttons pressed again and again)

        # got / elig: event -> stratum -> [got n, got wins, possible n, possible wins, sums of state x2]
        self.strata = defaultdict(dict)
        for name, at in (("elig", 1), ("got", 0)):
            for (x, act, floor, hp, gold, boss, sa, ss), v in tot[name].items():
                c = self.strata[self.events[x]].setdefault((act, floor, hp, gold, boss, sa, ss), [np.zeros(10), np.zeros(10)])
                c[at] += v
        self.boss = defaultdict(dict)
        for name, at in (("belig", 1), ("bgot", 0)):
            for (x, enc, act, floor, hp), v in tot[name].items():
                c = self.boss[self.events[x], act, enc].setdefault((floor, hp), [np.zeros(4), np.zeros(4)])
                c[at] += v
        # options: event -> screen -> stratum -> button -> sums
        self.options = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
        for (e, screen, pressed, act, late, hp, gold, deck, _half), v in tot["options"].items():
            buttons = tuple(LABELS.get((e, b), b) for b in screen.split(" | "))
            pressed = LABELS.get((e, pressed), pressed)
            cell = self.options[e][buttons][act, late, hp, gold, deck]
            cell[pressed] = cell.get(pressed, np.zeros(9)) + v
        # (event, button) -> [visits it was pressed in, net cards, relics gained]
        self.bvisit = {(e, LABELS.get((e, b), b)): v for (e, b), v in tot["bvisit"].items()}
        # (event, button or "") -> visits, those holding Omamori, and each card lost / upgraded / got (event_picks.py)
        with open(picks, "rb") as fh:
            self.picks = {(e, LABELS.get((e, b), b)): c for (e, b), c in pickle.load(fh).items()}
        # what a visit gave: event -> item -> stratum (act, late, hp, boss) -> [visits, wins]; and all that gave anything
        self.sub = defaultdict(lambda: defaultdict(dict))
        for (e, item_, *k), v in tot["sub"].items():
            self.sub[e][LABELS.get((e, item_), item_)][tuple(k)] = v
        self.subn = defaultdict(dict)
        for (e, *k), v in tot["subn"].items():
            self.subn[e][tuple(k)] = v
        self.value = {e: self.effect(e) for e in self.events if e in self.strata}
        rated = [dict(item=e, extra=v[0], se=v[1]) for e, v in self.value.items() if v[2] >= 2000]
        self.tiers = tiers(rated)
        self.order = sorted(self.tiers, key=lambda e: -self.value[e][0])
        self.visits = {e: sum(c[0][0] for c in s.values()) for e, s in self.strata.items()}
        self.syn = synergies(held, len(self.cards))
        self.pages = {kind: {p.stem: p.read_text(encoding="utf-8") for p in Path(d).glob("*.md")}
                      for kind, d in (("cards", cards), ("relics", relics))}
        self.mentions = mentions(self.pages)

    def effect(self, e: str, keep=lambda k: True) -> tuple[float, float, float]:
        """Extra Heart wins per 100 visits that drew e, against visits that could have and drew something else."""
        cells = []
        for k, (got, el) in self.strata[e].items():
            if not keep(k):
                continue
            n1, n0 = got[0], el[0] - got[0]
            p = el[1] / el[0] if el[0] else 0
            cells.append((n1, got[1], n0, el[1] - got[1], p * (1 - p)))
        d, se, n = effect(cells)
        return 100 * d, 100 * se, n

    def balance(self) -> list[float]:
        """The largest gap, over events, between drawn and not drawn: HP share, gold, deck size, relics."""
        worst = [0.0] * 4
        for e in self.order:
            num_, den = np.zeros(4), 0.0
            for got, el in self.strata[e].values():
                n1, n0 = got[0], el[0] - got[0]
                if n1 <= 0 or n0 <= 0:
                    continue
                w = n1 * n0 / (n1 + n0)
                num_ += w * (got[2:6] / n1 - (el - got)[2:6] / n0)
                den += w
            if den and self.visits[e] >= 50000:
                worst = [max(a, abs(b)) for a, b in zip(worst, num_ / den)]
        return worst

    def link(self, name: str, kind: str) -> str:
        return f"[{name}](../{kind}/{slug(name)}.md)" if slug(name) in self.pages[kind] else name


def mentions(pages: dict) -> dict[str, dict[str, list[str]]]:
    """event -> {"cards": [...], "relics": [...]}: guides whose Events table lists it."""
    out: dict = defaultdict(lambda: {"cards": [], "relics": []})
    for kind, found in pages.items():
        for stem, text in sorted(found.items()):
            if stem == "README":
                continue
            name = text.split("\n")[0].lstrip("# ")
            section = text.split("\n## Events\n", 1)
            if len(section) == 1:
                continue
            for line in section[1].split("\n## ")[0].split("\n"):
                m = re.match(r"\| (?:\[([^\]]+)\]\([^)]*\)|([^|]+?)) \|", line)
                if m:
                    out[(m[1] or m[2]).strip()][kind].append(name)
    return out


def synergies(held: dict, NC: int) -> dict:
    """held: stratum -> [possible n, wins, drawn n, wins by (event, item); the same four by event]. Value of drawing the
    event for runs holding the item, and for runs without it, matched on act, events seen and half of the act."""
    out = {}
    for half in (0, 1, None):
        acc = None
        for k, (pn, pw, on, ow, PN, PW, ON, OW) in held.items():
            if half is not None and k % 2 != half:
                continue
            res = []
            for with_ in (True, False):
                n_pos, w_pos, n1, y1 = (pn, pw, on, ow) if with_ else (
                    PN[:, None] - pn, PW[:, None] - pw, ON[:, None] - on, OW[:, None] - ow)
                n0, y0 = n_pos - n1, w_pos - y1
                with np.errstate(divide="ignore", invalid="ignore"):
                    ok = (n1 > 0) & (n0 > 0)
                    w = np.where(ok, n1 * n0 / (n1 + n0), 0)
                    p = np.where(n_pos > 0, w_pos / n_pos, 0)
                    res.append([np.where(ok, w * (y1 / n1 - y0 / n0), 0), w,
                                np.where(ok, w * w * p * (1 - p) * (1 / n1 + 1 / n0), 0), n1, n_pos, w_pos])
            acc = res if acc is None else [[a + b for a, b in zip(x, y)] for x, y in zip(acc, res)]
        cols = []
        for num_, den, var, n1, n_pos, w_pos in acc:
            with np.errstate(divide="ignore", invalid="ignore"):
                cols.append(dict(value=100 * num_ / den, var=1e4 * var / den ** 2, n=n1, loss=1 - w_pos / n_pos))
        with np.errstate(divide="ignore", invalid="ignore"):
            y, n = cols
            expected = n["value"] * np.clip(y["loss"] / n["loss"], 0, 3)
            out[half] = dict(y=y, n=n, d=y["value"] - expected, dv=y["var"] + n["var"] * (y["loss"] / n["loss"]) ** 2)
    out["NC"] = NC
    return out


def partners(D: Data, e: str, good: bool, relic: bool, most: int = 6) -> list[int]:
    x, S, NC = D.events.index(e), D.syn, D.syn["NC"]
    a = S[None]
    d = a["d"][x]
    with np.errstate(invalid="ignore"):
        ok = ((a["y"]["n"][x] >= MIN_SYN) & (np.abs(d) >= 4 * np.sqrt(a["dv"][x])) & ((d > 0) == good)
              & (np.sign(S[0]["d"][x]) == np.sign(d)) & (np.sign(S[1]["d"][x]) == np.sign(d)))
    ids = [int(i) for i in np.nonzero(ok)[0] if (i >= NC) == relic]
    return sorted(ids, key=lambda i: -abs(d[i]))[:most]


def item(D: Data, i: int) -> str:
    NC = D.syn["NC"]
    return D.link(D.cards[i], "cards") if i < NC else D.link(D.relics[i - NC], "relics")


# ---- the sections of a page ----

def rule_text(e: str) -> str:
    from event_extract import RULES

    acts, _, words = RULES[e]
    where = "Any act" if len(acts) == 3 else " and ".join(f"Act {a}" for a in acts)
    return where + (f"; needs {words}" if words else "")


def pressed(D: Data, e: str, screen: tuple, keep=lambda k: True) -> dict[str, np.ndarray]:
    tot: dict = defaultdict(lambda: np.zeros(9))
    for k, cell in D.options[e][screen].items():
        if keep(k):
            for b, v in cell.items():
                tot[b] += v
    return tot


def screens(D: Data, e: str) -> list[tuple]:
    """The screens with a real choice, most common first (rare variants of one screen are left out)."""
    sizes = {s: sum(v[0] for v in pressed(D, e, s).values()) for s in D.options.get(e, {})}
    most = max(sizes.values(), default=0)
    return [s for s, n in sorted(sizes.items(), key=lambda t: -t[1]) if n >= max(.04 * most, MIN_BUTTON)]


def compare(D: Data, e: str, screen: tuple, button: str) -> tuple[float, float] | None:
    """Pressed `button` against pressed something else on the same screen, matched on the state band."""
    cells, n1_all, n0_all = [], 0.0, 0.0
    for cell in D.options[e][screen].values():
        n = sum(v[0] for v in cell.values())
        wins = sum(v[1] for v in cell.values())
        mine = cell.get(button)
        if mine is None:
            n0_all += n
            continue
        p = wins / n
        cells.append((mine[0], mine[1], n - mine[0], wins - mine[1], p * (1 - p)))
        n1_all += mine[0]
        n0_all += n - mine[0]
    total = n1_all + n0_all
    if min(n1_all, n0_all) < max(MIN_BUTTON, MIN_SHARE * total):
        return None
    d, se, _ = effect(cells)
    return None if math.isinf(se) else (100 * d, 100 * se)


def call(D: Data, e: str, screen: tuple) -> str:
    """One sentence: what the AI presses, and whether another button can be told apart from it."""
    tot = pressed(D, e, screen)
    n = sum(v[0] for v in tot.values())
    top = max(tot, key=lambda b: tot[b][0])
    share = tot[top][0] / n
    head = f"**{' / '.join(screen)}:** the AI presses {top} {100 * share:.0f}% of the time."
    got = {b: c for b in tot if (c := compare(D, e, screen, b))}
    if not got:
        return head + " The other buttons are too rare to compare."
    best = max(got, key=lambda b: got[b][0])
    d, se = got[best]
    if abs(d) < 2 * se or d <= 0:
        return head + " No button can be shown to do better than the others."
    return head + f" Matched on the state, {best} goes with {plus(d)} ±{2 * se:.2f} more wins per 100 than the other buttons."


# ---- the study: what gets clicked, and what the click does ----

# buttons that hand out a curse, which Omamori blocks
CURSE = {("Big Fish", "Box"): "Regret", ("Pleading Vagrant", "Rob"): "Shame", ("The Mausoleum", "Open Coffin"): "Writhe",
         ("Forgotten Altar", "Desecrate"): "Decay", ("Golden Shrine", "Desecrate"): "Regret",
         ("The Ssssserpent", "Agree"): "Doubt", ("Ominous Forge", "Rummage"): "Pain", ("Winding Halls", "Focus"): "Writhe",
         ("Mushrooms", "Eat"): "Parasite", ("Mind Bloom", "I am Rich"): "Normality",
         ("Mind Bloom", "I am Healthy"): "Doubt", ("Golden Idol", "Outrun"): "Injury"}
FIGHTS = ("The Colosseum", "Masked Bandits", "Mind Bloom", "Mushrooms", "Mysterious Sphere", "Dead Adventurer")
WHAT = {"lost": ("the card it takes out", "takes out"), "up": ("the card it upgrades", "upgrades"),
        "got": ("the card that comes in", "brings in")}


def every(D: Data, e: str) -> dict:
    """button -> sums over every screen of the event."""
    tot: dict = defaultdict(lambda: np.zeros(9))
    for s in D.options.get(e, {}):
        for b, v in pressed(D, e, s).items():
            tot[b] += v
    return tot


def omamori(D: Data, e: str) -> list[str]:
    """For a curse button: how often it is pressed with and without the relic that blocks the curse."""
    out = []
    all_ = D.picks.get((e, ""))
    for (ev, b), curse in CURSE.items():
        c = D.picks.get((ev, b))
        if ev != e or not c or not all_:
            continue
        with_ = c["om"] / max(all_["om"], 1)
        without = (c["n"] - c["om"]) / max(all_["n"] - all_["om"], 1)
        if with_ < 2 * without:
            continue
        out.append(f"- **{b} leans on Omamori**, a relic that blocks curses (here, {curse}). The AI presses {b} in "
                   f"{100 * with_:.1f}% of visits once it has picked up Omamori and {100 * without:.1f}% when it has not, so "
                   f"much of what {b} shows comes from runs that paid no curse. The comparisons below do not match on Omamori.")
    return out


def card_changes(D: Data, e: str) -> list[tuple]:
    """[(button or "", kind, presses, [(card, times)])] for the card changes worth listing."""
    from event_extract import SUB

    listed = every(D, e)
    names = sorted((b for ev, b in D.picks if ev == e and b in listed), key=lambda b: -D.picks[e, b]["n"]) if listed else [""]
    out = []
    for b in names:
        c = D.picks.get((e, b))
        if not c or c["n"] < 500:
            continue
        for kind in ("lost", "up", "got"):
            if kind == "got" and SUB.get(e, ("",))[0] == "cards_in" and e != "Shining Light":
                continue  # (a random card: ranked in its own section)
            cards = sorted(((k[1], v) for k, v in c.items() if isinstance(k, tuple) and k[0] == kind), key=lambda t: -t[1])
            if sum(v for _, v in cards) > .05 * c["n"]:
                out.append((b, kind, c["n"], cards))
    return out


def clicks_section(D: Data, e: str) -> list[str]:
    found = screens(D, e)
    out = ["## What the AI clicks", ""]
    if not found:
        return out + ["There is only one thing to press here, so there is no choice to study.", ""]
    for i, screen in enumerate(found):
        tot = pressed(D, e, screen)
        n = sum(v[0] for v in tot.values())
        order = sorted(tot, key=lambda b: -tot[b][0])
        head = "Button" if len(found) == 1 else f"Button, screen {i + 1}"
        out += [f"### {' / '.join(screen)}", "",
                table([head, "Times clicked", "Share"], [[b, num(tot[b][0]), f"{100 * tot[b][0] / n:.1f}%"] for b in order]), ""]
        common = [b for b in order if tot[b][0] >= .01 * n][:4]
        if len(common) < 2:
            continue
        when = []
        cuts = [(f"Act {a}", lambda k, a=a: k[0] == a) for a in (1, 2, 3)]
        cuts += [(f"HP {h}", lambda k, i=j: k[2] == i) for j, h in enumerate(HP_BANDS)]
        cuts += [(f"Gold {g}", lambda k, i=j: k[3] == i) for j, g in enumerate(OPT_GOLD)]
        for lab, keep in cuts:
            t = pressed(D, e, screen, keep)
            m = sum(v[0] for v in t.values())
            if m >= MIN_BUTTON:
                when.append([lab] + [f"{100 * t[b][0] / m:.0f}%" if b in t else "0%" for b in common] + [num(m)])
        if when:
            out += ["**When does it switch?** The share of clicks by the state it arrived in:", "",
                    table(["State"] + common + ["n screens"], when), ""]
    notes = omamori(D, e)
    return out + (notes + [""] if notes else [])


def picks_section(D: Data, e: str) -> list[str]:
    changes_ = card_changes(D, e)
    if not changes_:
        return []
    out = ["## What it does with the click", ""]
    for b, kind, n, cards in changes_:
        what = WHAT[kind][0]
        if kind == "got" and e in FIGHTS:
            what = "the card taken afterwards (fight rewards included)"
        elif kind == "lost" and e == "Falling":
            what = "the card lost (the game offers one of each type, the AI picks the type)"
        total = sum(v for _, v in cards)
        rows = [[D.link(card, "cards"), num(v), f"{100 * v / n:.0f}" if v >= .005 * n else "<1"] for card, v in cards[:8]]
        out += [f"### {b + ': ' if b else ''}{what}", "",
                f"{num(total)} cards over {num(n)} {'clicks' if b else 'visits'}.", "",
                table(["Card", "Times", "Per 100 clicks" if b else "Per 100 visits"], rows), ""]
    return out


def answer(D: Data, e: str) -> list[str]:
    """The short answer: the clicks, the cards, and a read of whether it makes sense."""
    out = event_repeat.answer(e, D.repeat[e]) if e in D.repeat else []
    for screen in [] if e in D.repeat else screens(D, e):
        tot = pressed(D, e, screen)
        n = sum(v[0] for v in tot.values())
        bits = [f"**{b}** {100 * tot[b][0] / n:.0f}% ({num(tot[b][0])})" if tot[b][0] >= .01 * n else
                f"{b} {num(tot[b][0])} times" for b in sorted(tot, key=lambda b: -tot[b][0])]
        out.append(f"- **Clicks:** {', '.join(bits)}.")
    for b, kind, n, cards in card_changes(D, e):
        if kind == "got" and e in FIGHTS:
            continue
        total = sum(v for _, v in cards)
        top = [f"{card} {100 * v / total:.0f}%" for card, v in cards[:3]]
        out.append(f"- **{b or 'The event'} {WHAT[kind][1]}:** {', '.join(top)}.")
    if e in READS:
        out.append(f"- **Does it make sense?** {READS[e]}")
    return out


def options_section(D: Data, e: str) -> tuple[list[str], list[str]]:
    """(what each button does, whether the choice goes with winning)."""
    found = screens(D, e)
    out = ["## What each button does", ""]
    about, texts = TEXT[e]
    out += [about, ""]
    if texts:
        out += [f"- **{b}:** {t}" for b, t in texts.items()] + [""]
    if e in D.repeat:
        out += ["The table and the comparison further down count one press at a time, not a whole visit.", ""]
    sums = every(D, e)
    net = sum(got for got, _ in D.strata[e].values())
    if net[0]:
        out += [f"On average a visit changes HP by {plus(net[6] / net[0], 1)}, max HP by {plus(net[7] / net[0], 1)} and gold by "
                f"{plus(net[8] / net[0], 0)} (up to the event's last button), and the deck by {plus(net[9] / net[0])} cards "
                f"(from arrival to the next floor). {num(net[0])} visits.", ""]
    if not sums:
        return out, []
    rows = []
    for b, v in sorted(sums.items(), key=lambda t: -t[1][0]):
        if v[0] < 200:
            continue
        n = v[0]
        seen = D.bvisit.get((e, b))
        rows.append([b, plus(v[2] / n, 1), plus(v[3] / n, 1), plus(v[4] / n, 0),
                     plus(seen[1] / seen[0]) if seen else "–", f"{seen[2] / seen[0]:.2f}" if seen else "–",
                     f"{100 * v[8] / v[6]:.2f}%" if v[6] > .2 * n else "–", num(n)])
    out += ["Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in "
            "deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next "
            "floor, in visits where the button was pressed.", "",
            table(["Button", "HP", "Max HP", "Gold", "Cards", "Relics", "Died in the fight it started", "n presses"], rows), ""]
    if e in WHEN:
        return out, ["## When does it press something else?", ""] + WHEN[e] + [""]
    what, out = out, ["## Does the button matter?", "",
            "**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and "
            "deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.", ""]
    for i, screen in enumerate(found):
        tot = pressed(D, e, screen)
        n = sum(v[0] for v in tot.values())
        label = " / ".join(screen)
        rows = []
        for b in sorted(tot, key=lambda b: -tot[b][0]):
            c = compare(D, e, screen, b)
            rows.append([b, signed(*c) if c else "–", f"{100 * tot[b][0] / n:.1f}%", num(n),
                         f"{100 * tot[b][1] / tot[b][0]:.1f}%" if tot[b][0] >= 200 else "–"])
        head = "Button" if len(found) == 1 else f"Button, screen {i + 1}"
        out += [f"### {label}", "", call(D, e, screen), "",
                table([head, "Wins per 100", "Taken", "n offered", "Heart kills"], rows), ""]
    return what, out


def rating_section(D: Data, e: str) -> list[str]:
    rows = []

    def row(label: str, keep, tier: str = "–") -> None:
        d, se, n = D.effect(e, keep)
        if n >= 2000 and not math.isinf(se):
            rows.append([label, tier, signed(d, se), num(n)])

    row("All", lambda k: True, D.tiers.get(e, "–"))
    if len({k[0] for k in D.strata[e]}) > 1:
        for a in (1, 2, 3):
            row(f"Act {a}", lambda k, a=a: k[0] == a)
    for late, lab in ((0, "First half of the act"), (1, "Second half of the act")):
        row(lab, lambda k, late=late: (k[1] - (k[0] - 1) * 17 >= 9) == bool(late))
    for i, h in enumerate(HP_BANDS):
        row(f"HP {h}", lambda k, i=i: k[2] == i)
    for i, g in enumerate(GOLD_BANDS):
        row(f"Gold {g}", lambda k, i=i: k[3] == i)
    return ["## Running into it", "", table(["State", "Tier", "Wins per 100", "n visits"], rows), "",
            "Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still "
            "possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = "
            "cannot be told from zero.", ""]


def boss_section(D: Data, e: str) -> list[str]:
    rows = []
    for act, bosses in BOSSES.items():
        for b in bosses:
            cells = D.boss.get((e, act, b))
            if not cells:
                continue
            hp, dead = [], []
            total = 0.0
            for got, el in cells.values():
                other = el - got
                n1, n0 = got[0], other[0]
                if not n1 or not n0:
                    continue
                total += n1
                m = el[1] / el[0]
                hp.append((n1, got[1], n0, other[1], max(el[2] / el[0] - m * m, 0)))
                p = el[3] / el[0]
                dead.append((n1, got[3], n0, other[3], p * (1 - p)))
            if total < 3000:
                continue
            h, hse, _ = effect(hp)
            d, dse, _ = effect(dead)
            rows.append([f"Act {act}: {b}", signed(-h, hse, 1), signed(-100 * d, 100 * dse, 2), num(total)])
    out = ["## Against the bosses", ""]
    if not rows:
        return out + ["Too rare before these fights to measure.", ""]
    return out + ["The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is "
                  "random. Positive is good. Only runs that reached the boss count.", "",
                  table(["Boss", "HP saved", "Deaths avoided per 100", "n visits"], rows), ""]


def synergy_section(D: Data, e: str) -> list[str]:
    out = ["## Synergies and anti-synergies", "",
           "**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.", "",
           "- **With it:** what drawing this event is worth to runs already holding that card or relic.",
           "- **Without:** what it is worth to runs not holding it.",
           "- **Better or worse than expected** (\"Difference\" in the table): how far \"With it\" is from what you would "
           "expect if the two did not interact. Plus is a synergy, minus is a clash.", "",
           "\"Expected\" is not the same as \"Without\", because runs that lose more often have more to gain. These are strong "
           "hints, not proof ([how they are picked](../METHOD.md#event-guides)).", ""]
    x, S = D.events.index(e), D.syn[None]
    for good, name in ((True, "Better with"), (False, "Worse with")):
        rows = []
        for relic in (False, True):
            for y in partners(D, e, good, relic):
                rows.append([item(D, y), "relic" if relic else "card",
                             f"{plus(S['y']['value'][x, y])} ±{2 * S['y']['var'][x, y] ** .5:.2f}",
                             plus(S['y']['value'][x, y] - S['d'][x, y]),
                             f"{plus(S['d'][x, y])} ±{2 * S['dv'][x, y] ** .5:.2f}",
                             f"{plus(S['n']['value'][x, y])} ±{2 * S['n']['var'][x, y] ** .5:.2f}", num(S["y"]["n"][x, y])])
        out += [f"**{name}**", "",
                table(["Already held", "", "Value with it", "Expected", "Difference", "Value without it", "n with it"], rows)
                if rows else "No card or relic passes the bar.", ""]
    return out + ["Runs holding something can also differ in other ways (a bigger deck, another plan).", ""]


def links_section(D: Data, e: str) -> list[str]:
    m = D.mentions.get(e) or D.mentions.get(title(e))
    if not m or not (m["cards"] or m["relics"]):
        return []
    out = ["## Guides that mention it", ""]
    for kind, label in (("relics", "Relics"), ("cards", "Cards")):
        if len(m[kind]) > 12:  # (a wall of links says nothing: point at the index instead)
            out += [f"- **{label}:** {len(m[kind])} guides list it in their Events table ([all {kind}](../{kind}/README.md))."]
        elif m[kind]:
            out += [f"- **{label}:** " + ", ".join(D.link(n, kind) for n in m[kind]) + "."]
    return out + [""]


# ---- by the boss on the map, and what a visit happens to give ----

def boss_slug(b: str) -> str:
    return "boss-" + slug(b)


def boss_values(D: Data, act: int, boss: str) -> dict[str, tuple]:
    """event -> (value, se, visits) among runs in that act with that boss on the map."""
    out = {}
    for e in D.events:
        if e in D.strata:
            v = D.effect(e, lambda k: k[0] == act and k[4] == boss)
            if v[2] >= MIN_BOSS and not math.isinf(v[1]):
                out[e] = v
    return out


def differs(part: tuple, whole: tuple) -> str:
    """Is a part's value further from the whole's than luck would explain? (the part is inside the whole)"""
    return "yes" if abs(part[0] - whole[0]) > 2 * math.sqrt(max(part[1] ** 2 - whole[1] ** 2, 0)) else ""


def by_boss_section(D: Data, e: str) -> list[str]:
    from event_extract import RULES

    acts = RULES[e][0]
    rows = []
    for act in acts:
        whole = D.effect(e, lambda k: k[0] == act)
        for b in BOSSES[act]:
            v = D.BOSS[act, b].get(e)
            if v:
                rows.append([f"[{b}]({boss_slug(b)}.md)", signed(v[0], v[1]), num(v[2]), differs(v, whole)])
    if not rows:
        return []
    return ["## By the boss on the map", "",
            "The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing "
            "that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.", "",
            table(["Boss on the map", "Wins per 100", "n visits", "Differs"], rows), ""]


def items(D: Data, e: str, keep=lambda k: True) -> dict[str, tuple]:
    """item -> (extra wins per 100 against the other items this event gave, se, visits), matched on state."""
    out = {}
    for it, strata in D.sub.get(e, {}).items():
        cells = []
        for k, (n, w) in strata.items():
            if not keep(k):
                continue
            tn, tw = D.subn[e][k]
            p = tw / tn
            cells.append((n, w, tn - n, tw - w, p * (1 - p)))
        d, se, n = effect(cells)
        if n >= MIN_ITEM and not math.isinf(se):
            out[it] = (100 * d, 100 * se, n)
    return out


def noun(e: str) -> tuple[str, str]:
    from event_extract import SUB

    column = SUB[e][0]
    if e == "Shining Light":  # (it upgrades cards already held)
        return "Card", "Best and worst cards to have upgraded"
    return {"cards_in": ("Card", "Best and worst cards to get"), "cards_out": ("Card", "Best and worst cards to lose"),
            "relics_in": ("Relic", "Best and worst relics to get"), "prize": ("Prize", "Best and worst prizes")}[column]


def sub_section(D: Data, e: str, images: Path) -> list[str]:
    from event_extract import RULES, SUB

    if e not in SUB:
        return []
    rows = items(D, e)
    if len(rows) < 4:
        return []
    what, head = noun(e)
    button = SUB[e][1]
    order = sorted(rows, key=lambda i: -rows[i][0])
    T = tiers([dict(item=i, extra=rows[i][0], se=rows[i][1]) for i in order])
    kind = {"Card": "cards", "Relic": "relics"}.get(what)
    acts = RULES[e][0]
    bosses = BOSSES[acts[0]] if len(acts) == 1 else ()
    split = {b: items(D, e, lambda k, b=b: k[3] == b) for b in bosses}
    body = [[D.link(i, kind) if kind else i, T[i], signed(*rows[i][:2])]
            + [signed(*split[b][i][:2], digits=1) if i in split[b] else "–" for b in bosses] + [num(rows[i][2])] for i in order]
    pic = f"events-got-{slug(title(e))}"
    chips = [(t, [(i, f"{plus(rows[i][0])} ±{2 * rows[i][1]:.2f}", False) for i in order if T[i] == t]) for t in TIER_ORDER]
    tierdraw.draw(str(images / f"{pic}.jpg"), f"{title(e)}: {head.lower()}",
                  "Extra Heart kills per 100 runs, against the other things this event gave. A20 Ironclad.",
                  [c for c in chips if c[1]], ["The game picks which one, not the AI. 0 = average for this event.",
                                               tierdraw.CREDIT], chip_w=206)
    lost = SUB[e][0] == "cards_out"
    verb = "is upgraded" if e == "Shining Light" else f"you {'lose' if lost else 'get'}"
    out = [f"## {head}", "",
           f"Which one {verb} is random" + (f" (after pressing {button})" if button else "") +
           f". Wins per 100 = extra Heart kills per 100 runs that {'lost' if lost else 'got'} it, against runs that got "
           "something else from this event, matched on act, half of the act, HP and boss. 0 is an average result, so a minus "
           "means worse than the others, not worse than nothing."]
    if what == "Relic":
        out[-1] += " A run cannot be given a relic it already has, so treat small differences with care."
    out += ["", f"![{head}](../images/{pic}.jpg)", ""]
    return out + [table([what, "Tier", "Wins per 100"] + [f"vs {b}" for b in bosses] + ["n"], body), ""]


def boss_page(D: Data, act: int, b: str, images: Path) -> str:
    rows = D.BOSS[act, b]
    T = tiers([dict(item=e, extra=v[0], se=v[1]) for e, v in rows.items()])
    order = sorted(rows, key=lambda e: -rows[e][0])
    pic = f"events-{slug(b)}"
    chips = [(t, [(title(e), f"{plus(rows[e][0])} ±{2 * rows[e][1]:.2f}", False) for e in order if T[e] == t]) for t in TIER_ORDER]
    tierdraw.draw(str(images / f"{pic}.jpg"), f"Events with {b} on the map",
                  f"Act {act}. Extra Heart kills per 100 runs that drew the event, against drawing another one. A20 Ironclad.",
                  [c for c in chips if c[1]], ["Events too close to zero to tell apart sit at the end of C.", tierdraw.CREDIT],
                  chip_w=206)
    lines = [f"# Events with {b} on the map", "", HEAD, "",
             f"Act {act} events, counted only among runs whose Act {act} boss is {b}. Read it as the "
             "[main list](README.md), for one boss. About a third as many runs, so it is less certain.", "",
             f"![Events with {b}](../images/{pic}.jpg)", ""]
    for t in TIER_ORDER:
        group = [e for e in order if T[e] == t]
        if group:
            lines += [f"### Tier {t}", "", table(["Event", "Wins per 100", "n visits"],
                      [[f"[{title(e)}]({slug(title(e))}.md)", signed(*rows[e][:2]), num(rows[e][2])] for e in group]), ""]
    return "\n".join(lines).rstrip() + "\n"


def summary(D: Data, e: str) -> list[str]:
    d, se, n = D.value[e]
    if e in D.tiers:
        lead = (f"**Tier {D.tiers[e]}**, ranked {D.order.index(e) + 1} of {len(D.order)}. Running into it is worth "
                f"{signed(d, se)} Heart wins per 100 runs, against running into another event ({num(n)} visits).")
    else:
        lead = f"Not ranked: too rare ({num(n)} visits)."
    out = [f"{lead}", "", f"**Where:** {rule_text(e)}.", ""]
    said = dead_adventurer.short_answer(D.dead) if e == event_repeat.DEAD else answer(D, e)
    return out + (["## The short answer", ""] + said + [""] if said else [])


def page(D: Data, e: str, images: Path) -> str:
    lines = [f"# {title(e)}", "", HEAD, ""]
    what, matter = options_section(D, e)
    visit = event_repeat.section(e, D.repeat[e]) if e in D.repeat else []
    clicks = [] if e in D.repeat else clicks_section(D, e)
    picks = picks_section(D, e)
    if e == event_repeat.DEAD:  # (STS-96: what it finds, the elite and pushing its luck replace the per-press sections)
        visit, what, picks, matter = dead_adventurer.sections(D.dead), [], [], []
    lines += summary(D, e) + visit + what + clicks + picks + matter
    lines += sub_section(D, e, images) + rating_section(D, e)
    lines += by_boss_section(D, e) + synergy_section(D, e)
    lines += boss_section(D, e) + links_section(D, e)
    return "\n".join(lines).rstrip() + "\n"


def index_page(D: Data) -> str:
    hp, gold, deck, relics = D.balance()
    lines = ["# Event guides: A20 Ironclad", "", "[Main page](../README.md)", "",
             "Every event a ? room can turn into, from 5,000,000 games played by the Apotheosis AI (it wins 93.7% of them). "
             "These are that AI's results, not a human's. The Neow bonus and the Heart's doorway are not in this list.", "",
             "## How to read the tiers", "",
             "- **A tier says how good it is to run into the event**, with the AI pressing what it presses. It is not a "
             "rating of one button.",
             "- **Wins per 100** = extra Heart kills per 100 runs whose ? room became this event, against runs in the same spot "
             "(act, floor, HP, gold, events already seen) where it was still possible and another one appeared. The game picks "
             f"the event at random, so this is close to an experiment: on arrival the two groups differ by at most {100 * hp:.1f}% "
             f"of max HP, {gold:.0f} gold, {deck:.2f} cards and {relics:.2f} relics (events with 50k+ visits).",
             "- **Each act has its own events**, so an event is compared with the others possible where it appears. Compare "
             "across acts loosely.",
             "- **Buttons** are compared on each event's page. Those were the AI's choices, so they are weaker evidence.",
             "- **n** is the number of visits behind a number. ± = 2 standard errors, about a 95% range. (Brackets) = that "
             "range includes zero; those are tier C.", "",
             "## Event tiers", "", "![Event tiers](../images/events.jpg)", ""]
    for t in TIER_ORDER:
        group = [e for e in D.order if D.tiers[e] == t]
        if not group:
            continue
        rows = [[f"[{title(e)}]({slug(title(e))}.md)", signed(*D.value[e][:2]), rule_text(e).split(";")[0],
                 num(D.value[e][2])] for e in group]
        lines += [f"### Tier {t}", "", table(["Event", "Wins per 100", "Where", "n visits"], rows), ""]
    lines += ["## By the boss on the map", "",
              "The map shows each act's boss from the start of the act, so each boss has its own tier list:", ""]
    for act, bosses in BOSSES.items():
        lines += [f"- **Act {act}:** " + ", ".join(f"[{b}]({boss_slug(b)}.md)" for b in bosses)]
    from event_extract import SUB

    lines += ["", "## What you want to get", "", "These pages also rank what the event hands out at random:", ""]
    lines += [f"- [{title(e)}]({slug(title(e))}.md): {noun(e)[1].lower()}" for e in sorted(SUB) if len(items(D, e)) >= 4]
    lines += [""]
    rest = [e for e in D.events if e in D.strata and e not in D.tiers]
    if rest:
        lines += ["## Not ranked", "", "Too rare to rate: " +
                  ", ".join(f"[{title(e)}]({slug(title(e))}.md)" for e in rest) + ".", ""]
    return "\n".join(lines)


def image(D: Data, out: Path) -> None:
    def where(e: str) -> str:
        from event_extract import RULES

        acts = RULES[e][0]
        return "any act" if len(acts) == 3 else "act " + "+".join(map(str, acts))

    items = [dict(item=e, extra=D.value[e][0], se=D.value[e][1]) for e in D.order]
    rows = [(t, [(title(x["item"]), f"{plus(x['extra'])} ±{2 * x['se']:.2f} · {where(x['item'])}", False)
                 for x in items if D.tiers[x["item"]] == t]) for t in TIER_ORDER]
    tierdraw.draw(str(out / "events.jpg"), "Events: how good is it to run into one?",
                  "Extra Heart kills per 100 runs that drew the event, against drawing another one. A20 Ironclad.",
                  [r for r in rows if r[1]], ["Compared within the events possible at that point. Buttons are the AI's choice.",
                                              "Events too close to zero to tell apart sit at the end of C.", tierdraw.CREDIT],
                  chip_w=206)
    # one list per act, as the card and relic tier lists have (an event in several acts is counted again within each)
    for act in (1, 2, 3):
        rows_ = {e: v for e in D.events if e in D.strata
                 if (v := D.effect(e, lambda k, a=act: k[0] == a))[2] >= MIN_BOSS and not math.isinf(v[1])}
        T = tiers([dict(item=e, extra=v[0], se=v[1]) for e, v in rows_.items()])
        order = sorted(rows_, key=lambda e: -rows_[e][0])
        chips = [(t, [(title(e), f"{plus(rows_[e][0])} ±{2 * rows_[e][1]:.2f}", False) for e in order if T[e] == t])
                 for t in TIER_ORDER]
        tierdraw.draw(str(out / f"events-act{act}.jpg"), f"Events: act {act}",
                      f"Extra Heart kills per 100 runs that drew the event in act {act}, against drawing another one. A20 Ironclad.",
                      [c for c in chips if c[1]], ["Events too close to zero to tell apart sit at the end of C.", tierdraw.CREDIT],
                      chip_w=206)


def chat_data(D: Data) -> dict:
    """What the stream's !event command says (scripts/sts_stream/events_5m.json)."""
    out = {}
    for e in D.order:
        shown = screens(D, e)
        clicks = []
        if shown:
            tot = max((pressed(D, e, s) for s in shown), key=lambda t: sum(v[0] for v in t.values()))
            n = sum(v[0] for v in tot.values())
            clicks = [[b, round(100 * tot[b][0] / n, 1)] for b in sorted(tot, key=lambda b: -tot[b][0])]
        out[e] = dict(title=title(e), slug=slug(title(e)), tier=D.tiers[e], rank=D.order.index(e) + 1, of=len(D.order),
                      value=round(D.value[e][0], 2), clicks=clicks)
        each = []  # (STS-94: every screen the page lists, so !ref can quote the same shares)
        for s in shown:
            t = pressed(D, e, s)
            n = sum(v[0] for v in t.values())
            each.append([[b, round(100 * t[b][0] / n, 4)] for b in sorted(t, key=lambda b: -t[b][0])])
        out[e]["screens"] = each
        if e in D.repeat:
            out[e]["visit"] = event_repeat.chat(e, D.repeat[e])
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--work", default="work/events")
    ap.add_argument("--cards", default="cards")
    ap.add_argument("--relics", default="relics")
    ap.add_argument("--out", default="events")
    ap.add_argument("--images", default="images")
    ap.add_argument("--picks", default="picks.pkl", help="event_picks.py's output")
    ap.add_argument("--repeat", default="repeat.pkl", help="event_repeat_extract.py's output")
    ap.add_argument("--dead", default="dead.pkl", help="dead_adventurer_extract.py --merge's output")
    ap.add_argument("--chat", help="also write the stream bot's !event data to this file")
    a = ap.parse_args()
    D = Data(a.work, a.cards, a.relics, a.picks, a.repeat, a.dead)
    out, pics = Path(a.out), Path(a.images)
    out.mkdir(parents=True, exist_ok=True)
    pics.mkdir(parents=True, exist_ok=True)
    D.BOSS = {(act, b): boss_values(D, act, b) for act, bosses in BOSSES.items() for b in bosses}
    pages = {"README": index_page(D), **{slug(title(e)): page(D, e, pics) for e in D.events if e in D.strata}}
    pages |= {boss_slug(b): boss_page(D, act, b, pics) for (act, b), rows in D.BOSS.items() if rows}
    for name, text in pages.items():
        (out / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    image(D, Path(a.images))
    if a.chat:
        Path(a.chat).write_text(json.dumps(chat_data(D), indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(pages) - 1} event and boss pages, ({len(D.tiers)} ranked) + index from {D.files} extract files -> {out}")


if __name__ == "__main__":
    main()
