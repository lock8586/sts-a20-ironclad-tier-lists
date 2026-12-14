"""STS-96: the top of the Dead Adventurer page, from dead_adventurer_extract.py's visits: can it tell which elite is
waiting, how far does it push its luck, and what does it do after each find. event_guides.py calls load() and
sections(). Standard library only.

A grid's table starts "Share that ..." and every cell reads "62% (3,210)": charts.py draws it as a shaded grid.
"""
from __future__ import annotations

import pickle
from collections import Counter

from guidelib import num, table

FEW = 200  # screens or visits before a cell is shown
ELITES = ("3 Sentries", "Gremlin Nob", "Lagavulin Event")  # the game's enemy 0, 1, 2
SHOWN = {"3 Sentries": "3 Sentries", "Gremlin Nob": "Gremlin Nob", "Lagavulin Event": "Lagavulin"}
# the game's own lines (localization/eng/events.json, "Dead Adventurer" DESCRIPTIONS 3, 4 and 5, colour codes removed)
TEXT = {"3 Sentries": "the armor and face appear to be scoured by flames.",
        "Gremlin Nob": "it looks as though he's been gouged and trampled by a horned beast.",
        "Lagavulin Event": "he looks to have been eviscerated and chopped by giant claws."}
HP = ((13, "HP under 13"), (21, "HP 13-20"), (31, "HP 21-30"), (46, "HP 31-45"), (61, "HP 46-60"), (10**6, "HP 61+"))
FOUND = {"G": "gold", "R": "relic", "N": "nothing"}


def load(path: str) -> list[dict]:
    with open(path, "rb") as fh:
        D = pickle.load(fh)
    out = [dict(zip(D["fields"], v)) for v in D["visits"]]
    for x in out:
        steps = x["steps"]
        x["searches"] = sum(s[0] == "S" for s in steps)
        # not at all: left at the first screen. part: searched, then left. all: never chose to leave.
        x["how"] = "none" if steps[0][0] == "L" else "part" if steps[-1][0] == "L" else "all"
        x["found"] = [s[3] for s in steps if s[0] == "S"]
    return [x for x in out if x["enemy"] in ELITES]


def hp_band(hp: int) -> str:
    return next(label for cut, label in HP if hp < cut)


def pct(n: float, of: float) -> str:
    p = 100 * n / of if of else 0
    return "0%" if not n else "<1%" if p < .5 else ">99%" if 99.5 <= p < 100 else f"{p:.0f}%"


def cell(hits: int, of: int) -> str:
    return f"{pct(hits, of)} ({num(of)})" if of >= FEW else f"– ({num(of)})"


def grid(head: str, columns: list, rows: list, items: list, column, row, hit) -> list[str]:
    """rows x columns of "share of the items that hit (n)". column(item) and row(item) name where an item goes."""
    tot: Counter = Counter()
    hits: Counter = Counter()
    for x in items:
        for r in (row(x), "All"):
            tot[r, column(x)] += 1
            hits[r, column(x)] += bool(hit(x))
    body = [[r] + [cell(hits[r, k], tot[r, k]) for k, _ in columns] for r in rows + ["All"]
            if any(tot[r, k] for k, _ in columns)]
    return [table([head] + [label for _, label in columns], body), ""]


def shares(groups: list, names: list, of, n_head: str) -> list[str]:
    """One row per group, cut by what of(item) says: a stacked bar in the HTML."""
    rows = []
    for label, items in groups:
        if len(items) < FEW:
            continue
        c = Counter(of(x) for x in items)
        rows.append([label] + [pct(c[k], len(items)) for k, _ in names] + [num(len(items))])
    return [table(["State"] + [label for _, label in names] + [n_head], rows), ""]


def decisions(visits: list, search: int) -> list[dict]:
    """Every time it could make search number ``search``, with what it had found by then."""
    out = []
    for x in visits:
        if len(x["steps"]) >= search:
            pick, hp, p, _ = x["steps"][search - 1]
            out.append(dict(went=pick == "S", hp=hp, p=p, found=tuple(x["found"][:search - 1]), enemy=x["enemy"]))
    return out


def by_elite(visits: list) -> dict[str, list]:
    return {e: [x for x in visits if x["enemy"] == e] for e in ELITES}


def facts(visits: list) -> dict:
    by = by_elite(visits)
    first = {e: sum(x["how"] != "none" for x in v) / len(v) for e, v in by.items()}
    how = Counter(x["how"] for x in visits)
    second = decisions(visits, 2)
    on2 = {k: [d["went"] for d in second if d["found"] == (k,)] for k in "GRN"}
    third = decisions(visits, 3)
    empty = [d["went"] for d in third if set(d["found"]) == {"G", "R"}]
    low = [d for d in decisions(visits, 1) if d["hp"] < 31]
    lowby = {e: sum(d["went"] for d in low if d["enemy"] == e) / max(sum(d["enemy"] == e for d in low), 1) for e in ELITES}
    lost = {e: sum(x["fight"][0] for x in v if x["fight"]) / max(sum(x["fight"] is not None for x in v), 1)
            for e, v in by.items()}
    return dict(n=len(visits), first=first, how=how, on2={k: sum(v) / len(v) for k, v in on2.items()},
                on3=sum(d["went"] for d in third) / len(third), empty=(sum(empty) / len(empty), len(empty)),
                low=lowby, lost=lost)


def short_answer(visits: list) -> list[str]:
    f = facts(visits)
    n, how = f["n"], f["how"]
    order = sorted(ELITES, key=lambda e: f["first"][e])
    rates = ", ".join(f"{SHOWN[e]} **{100 * f['first'][e]:.0f}%**" for e in order)
    lows = ", ".join(f"{SHOWN[e]} {100 * f['low'][e]:.0f}%" for e in order)
    rates = ", ".join(f"**{100 * f['first'][e]:.0f}%** against {SHOWN[e]}" for e in order)
    return [f"- **Does it know which elite is waiting?** Yes. It never reads the text, but the game engine hands the "
            f"network the elite the text points to, and it uses it: it starts searching {rates}. With 30 HP or less: {lows}.",
            f"- **How far does it push its luck?** All the way {pct(how['all'], n)} of the time (it searches until an elite "
            f"wakes or nothing is left to search), not at all {pct(how['none'], n)}, part of the way only {pct(how['part'], n)}. "
            "The decision is made at the door.",
            f"- **Does what it finds change its mind?** Very little. After a first search it goes on {100 * f['on2']['R']:.0f}% "
            f"of the time with the relic in hand, {100 * f['on2']['G']:.0f}% after gold and {100 * f['on2']['N']:.0f}% after "
            f"nothing. With gold and relic both taken, so that there is nothing left to find, it still searches again "
            f"{100 * f['empty'][0]:.0f}% of the time ({num(f['empty'][1])} screens).",
            "- **For a player:** the opening text names the elite. Flames mean 3 Sentries, horns mean Gremlin Nob, claws "
            f"mean Lagavulin. The AI is warier of Lagavulin, the costliest fight ({f['lost']['Lagavulin Event']:.0f} HP on "
            f"average, against {f['lost']['3 Sentries']:.0f} for Sentries and {f['lost']['Gremlin Nob']:.0f} for Nob). That "
            "is what the AI does; it is not a test of what wins more."]


def elite_section(visits: list) -> list[str]:
    by = by_elite(visits)
    elite_cols = [(e, SHOWN[e]) for e in ELITES]
    first = decisions(visits, 1)
    out = ["## Can it tell which elite is waiting?", "",
           "Which of the three elites is there is set when the event appears, and the opening text says so if you know "
           "the lines:", "",
           table(["The text says", "The elite"], [[f"\"…{TEXT[e]}\"", SHOWN[e]] for e in ELITES]), "",
           "**The AI is told.** The network does not take in any text. The engine it plays in attaches the waiting "
           "elite to the Search, Continue and Fight buttons as an input, so it gets the answer a player has to read "
           "out of that sentence. It is not peeking: the game shows the same thing.", "",
           "And it acts on it. Which elite you get is a random draw, so the three groups arrive alike (table below) and "
           "a difference in what it does comes from the elite itself.", "",
           "### Whether it starts searching, by elite", ""]
    out += shares([(SHOWN[e], [d for d in first if d["enemy"] == e]) for e in ELITES],
                  [(True, "Search"), (False, "Leave")], lambda d: d["went"], "n screens")
    out += ["### Whether it starts searching, by HP and elite", "",
            "Share that searches, and under it how many times it was asked.", ""]
    out += grid("Share that searches", elite_cols, [label for _, label in HP], first, lambda d: d["enemy"],
                lambda d: hp_band(d["hp"]), lambda d: d["went"])
    out += ["### The network's own odds", "",
            "The AI always takes the likelier button. This is the probability it gave Search before the first press, "
            "averaged. It moves with the elite too, and only the elite differs between the rows.", ""]
    rows = []
    for e in ELITES:
        d = [x for x in first if x["enemy"] == e]
        rows.append([SHOWN[e], f"{100 * sum(x['p'] for x in d) / len(d):.0f}%",
                     pct(sum(x["p"] >= .9 for x in d), len(d)), pct(sum(x["p"] <= .1 for x in d), len(d)), num(len(d))])
    out += [table(["Elite", "Average odds of searching", "Nearly sure to search (90%+)", "Nearly sure to leave (10% or less)",
                   "n"], rows), "",
            "### The three groups arrive alike, and fight differently", ""]
    rows = []
    for e in ELITES:
        v = by[e]
        mean = lambda k: sum(x[k] for x in v) / len(v)  # noqa: E731
        fought = [x["fight"] for x in v if x["fight"]]
        rows.append([SHOWN[e], num(len(v)), f"{mean('hp'):.1f}", f"{mean('max_hp'):.1f}", f"{mean('gold'):.0f}",
                     f"{mean('deck_size'):.1f}", f"{mean('floor'):.1f}", f"{sum(d for d, _ in fought) / len(fought):.1f}",
                     f"{100 * sum(k for _, k in fought) / len(fought):.1f}%"])
    out += [table(["Elite", "n visits", "HP", "Max HP", "Gold", "Deck size", "Floor", "HP lost in the fight",
                   "Died in the fight"], rows), "",
            "HP, max HP, gold, deck size and floor are on arrival. Equal columns mean deck strength is equal too: "
            "nothing about the run can have picked the elite. The fight columns count only the visits that fought.", ""]
    return out


def luck_section(visits: list) -> list[str]:
    by = by_elite(visits)
    how = [("none", "Not at all"), ("part", "Part of the way"), ("all", "All the way")]
    hps = [label for _, label in HP]
    out = ["## How far it pushes its luck", "",
           "Each search can turn up 30 gold, a relic or nothing (in random order, each once) and can instead wake the "
           "elite: 35% on the first search, 60% on the second, 85% on the third. Win the fight and you also get what "
           "was still unsearched.", "",
           "- **Not at all:** leaves without searching.",
           "- **Part of the way:** searches, then leaves.",
           "- **All the way:** never chooses to leave. It searches until the elite wakes or all three are done. A visit "
           "where the elite woke on the first search counts here: it had not chosen to stop.", "",
           "### By elite", ""]
    out += shares([("All visits", visits)] + [(SHOWN[e], by[e]) for e in ELITES], how, lambda x: x["how"], "n visits")
    out += ["### By HP on arrival", ""]
    out += shares([(h, [x for x in visits if hp_band(x["hp"]) == h]) for h in hps], how, lambda x: x["how"], "n visits")
    out += ["### By elite and HP together", ""]
    out += shares([(f"{SHOWN[e]}, {h}", [x for x in by[e] if hp_band(x["hp"]) == h]) for e in ELITES for h in hps],
                  how, lambda x: x["how"], "n visits")
    ends: Counter = Counter()
    for x in visits:
        last = x["found"][-1] if x["found"] else None
        ends[(0, x["searches"]) if last == "E" else (1, x["searches"]) if x["how"] != "all" else (2, 3), x["enemy"]] += 1
    labels = [((0, k), f"Elite on search {k}") for k in (1, 2, 3)] + [((1, 0), "Left without searching")]
    labels += [((1, k), f"Left after {k} search" + ("es" if k > 1 else "")) for k in (1, 2)]
    labels += [((2, 3), "All three searches, no elite")]
    rows = []
    for k, label in labels:
        total = sum(ends[k, e] for e in ELITES)
        rows.append([label, num(total), pct(total, len(visits))] + [pct(ends[k, e], len(by[e])) for e in ELITES])
    out += ["### How the visit ends", "",
            table(["How it ended", "Visits", "All"] + [SHOWN[e] for e in ELITES], rows), ""]
    return out


def find_section(visits: list) -> list[str]:
    second, third = decisions(visits, 2), decisions(visits, 3)
    hps = [label for _, label in HP]
    after1 = [("G", "Found gold"), ("R", "Found the relic"), ("N", "Found nothing")]
    left = [("N", "Only nothing left"), ("R", "Only the relic left"), ("G", "Only the gold left")]

    def remaining(d: dict) -> str:
        return next(k for k in "GRN" if k not in d["found"])

    out = ["## What it does after each find", "",
           "Nothing is found twice, so after each search you know exactly what is still on the body. These are the "
           "screens where no elite has woken yet and it chooses to go on or leave.", "",
           "### The second search, by what the first one found", ""]
    out += shares([(label, [d for d in second if d["found"] == (k,)]) for k, label in after1],
                  [(True, "Goes on"), (False, "Leaves")], lambda d: d["went"], "n screens")
    out += ["Share that goes on to the second search, by HP then:", ""]
    out += grid("Share that goes on to search 2", [((k,), label) for k, label in after1], hps, second,
                lambda d: d["found"], lambda d: hp_band(d["hp"]), lambda d: d["went"])
    out += ["And by the elite:", ""]
    out += grid("Share that goes on to search 2, by elite", [((k,), label) for k, label in after1],
                [SHOWN[e] for e in ELITES], second, lambda d: d["found"], lambda d: SHOWN[d["enemy"]], lambda d: d["went"])
    orders = [(a, b) for a in "GRN" for b in "GRN" if a != b]
    out += ["### The third search, by what the first two found", ""]
    rows = []
    for a, b in orders:
        d = [x for x in third if x["found"] == (a, b)]
        if len(d) >= FEW:
            rest = next(k for k in "GRN" if k not in (a, b))
            rows.append([f"{FOUND[a].capitalize()}, then {FOUND[b]} ({FOUND[rest]} left)",
                         pct(sum(x["went"] for x in d), len(d)), pct(sum(not x["went"] for x in d), len(d)), num(len(d))])
    out += [table(["State", "Goes on", "Leaves", "n screens"], rows), "",
            "Share that goes on to the third search, by HP then:", ""]
    out += grid("Share that goes on to search 3", left, hps, third, remaining, lambda d: hp_band(d["hp"]),
                lambda d: d["went"])
    out += ["And by the elite:", ""]
    out += grid("Share that goes on to search 3, by elite", left, [SHOWN[e] for e in ELITES], third, remaining,
                lambda d: SHOWN[d["enemy"]], lambda d: d["went"])
    out += ["Searching with nothing left is not as odd as it looks: the likely result is the elite fight, and that pays "
            "25-35 gold and a card reward of its own. It suggests the AI wants the fight, though the data does not say "
            "why it presses.", ""]
    return out


def sections(visits: list) -> list[str]:
    return [f"These follow each of {num(len(visits))} visits from arrival to the end. They are the AI's choices, not a "
            "test of which is best: it searched more in some spots, which does not show that searching is better there.",
            ""] + elite_section(visits) + luck_section(visits) + find_section(visits)
