"""STS-77: the "A whole visit" section of the events where a button can be pressed again and again, from
event_repeat_extract.py's visits. event_guides.py calls load(), section() and answer(). Standard library only.

Knowing Skull, Scrap Ooze and Dead Adventurer. The HP prices are the game's (KnowingSkull and ScrapOoze, A15+), not read off the HP change: Bloody Idol heals on gold
and a relic can raise HP as it comes out.
"""
from __future__ import annotations

import pickle
from collections import Counter, defaultdict

from guidelib import num, table

SKULL, OOZE, DEAD = "Knowing Skull", "Scrap Ooze", "Dead Adventurer"
NAMES = {"G": "Gold", "P": "Potion", "C": "Card", "L": "Leave", "R": "Reach", "S": "Search"}
FEW = 500  # visits or screens before a row is shown


def load(path: str) -> dict[str, list[dict]]:
    with open(path, "rb") as fh:
        D = pickle.load(fh)
    out: dict = defaultdict(list)
    for v in D["visits"]:
        x = dict(zip(D["fields"], v))
        out[x["event"]].append(x)
    for e, visits in out.items():
        for x in visits:
            finish(e, x)
    return out


def finish(e: str, x: dict) -> None:
    """Adds: bought (presses that bought something), paid (HP), died, free (potion slots free on arrival)."""
    rod = "Tungsten Rod" in x["relics"]
    paid, used = 0, Counter()
    for c in x["seq"]:
        if e == SKULL:
            paid += 6 + (used[c] if c != "L" else 0) - rod
        elif c == "R":
            paid += 5 + used[c] - rod
        used[c] += 1
    x["bought"] = len(x["seq"]) - used["L"]
    x["used"] = used
    x["paid"] = paid
    x["died"] = bool(x["fight"][2]) if x["fight"] else e == OOZE and x["seq"].endswith("R") and not x["got_relic"]
    x["free"] = None if x["slots"] is None else max(x["slots"] - x["potions"], 0)


def share(n: float, of: float) -> str:
    p = 100 * n / of if of else 0
    return "0%" if not n else "<1%" if p < .5 else f"{p:.0f}%"


def band(x: float, cuts: tuple, unit: str = "") -> tuple[int, str]:
    lo = None
    for i, c in enumerate(cuts):
        if x < c:
            return i, (f"under {c}{unit}" if lo is None else f"{lo}-{c - 1}{unit}")
        lo = c
    return len(cuts), f"{lo}{unit}+"


def path(seq: str) -> str:
    """GGGPL -> Gold ×3, Potion, Leave"""
    out: list = []
    for c in seq:
        if out and out[-1][0] == c:
            out[-1][1] += 1
        else:
            out.append([c, 1])
    return ", ".join(NAMES[c] + (f" ×{n}" if n > 1 else "") for c, n in out)


def percentile(counts: Counter, q: float) -> int:
    total, seen = sum(counts.values()), 0
    for k in sorted(counts):
        seen += counts[k]
        if seen >= q * total:
            return k
    return max(counts)


def visit(x: dict) -> str:
    """One visit's presses in words, with how it ended when it did not walk out."""
    if x["event"] == DEAD:
        return ", ".join(filter(None, [path(x["seq"]), "elite fight" if x["fight"] else ""]))
    end = "" if x["seq"].endswith("L") else ", relic" if x["got_relic"] else ", died" if x["died"] else ""
    return path(x["seq"]) + end


def split(rows: dict) -> list[tuple]:
    """rows: (group, band number, band label) -> value; in group order, then band order, thin ones left out."""
    order = ("HP", "Gold", "Max HP", "Floor", "Free potion slots", "Holding", "Press", "Reach", "Search")
    return [(f"{g}: {lab}", v) for (g, _, lab), v in sorted(rows.items(), key=lambda t: (order.index(t[0][0]), t[0][1]))]


def arrival(e: str, x: dict) -> list[tuple]:
    """The rows of the arrival table one visit belongs to."""
    share_hp = 100 * x["hp"] / x["max_hp"]
    out = [("HP", *band(share_hp, (35, 60, 85), "%")), ("Gold", *band(x["gold"], (75, 200))),
           ("Max HP", *band(x["max_hp"], (70, 85, 100))),
           ("Floor", *((0, "first half of the act") if x["floor"] - (x["act"] - 1) * 17 < 9 else (1, "second half of the act")))]
    if x["free"] is not None:
        out.append(("Free potion slots", *((x["free"], str(x["free"])) if x["free"] < 2 else (2, "2 or more"))))
    if e == SKULL:
        out += [("Holding", i, r) for i, r in enumerate(("Bloody Idol", "Tungsten Rod", "Ectoplasm", "Sozu")) if r in x["relics"]]
    return out


def decisions(e: str, visits: list):
    """Every time a button could be pressed: (the letter pressed, its rows in the at-each-press table)."""
    for x in visits:
        used: Counter = Counter()
        free = x["free"]
        for c, (hp, _, gold, _) in zip(x["seq"], x["presses"]):
            keys = [("HP", *band(hp, (13, 21, 31, 46, 61))), ("Max HP", *band(x["max_hp"], (70, 85, 100)))]
            if e == SKULL:
                keys.append(("Gold", *band(gold, (100, 200, 300, 500))))
                if free is not None:
                    keys.append(("Free potion slots", *((free, str(free)) if free < 2 else (2, "2 or more"))))
                n = sum(used.values())
                keys.append(("Press", min(n, 7), f"number {n + 1}" if n < 7 else "number 8 or later"))
            elif e == OOZE:
                n = used["R"]
                keys.append(("Reach", min(n, 6), f"number {n + 1}" if n < 6 else "number 7 or later"))
            else:
                keys.append(("Gold", *band(gold, (100, 200, 300))))
                keys.append(("Search", used["S"], f"number {used['S'] + 1}"))
            yield c, keys
            used[c] += 1
            if c == "P" and free:
                free -= 1


def press_table(e: str, visits: list, letters: str) -> list[str]:
    tot: dict = defaultdict(Counter)
    for c, keys in decisions(e, visits):
        for k in keys:
            tot[k][c] += 1
    rows = []
    for label, c in split(tot):
        m = sum(c.values())
        if m >= FEW:
            rows.append([label] + [f"{100 * c[b] / m:.0f}%" for b in letters] + [num(m)])
    return [table(["State"] + [NAMES[b] for b in letters] + ["n screens"], rows), ""]


def dist(head: str, counts: Counter, labels: list, total: int) -> list[str]:
    rows = [[lab, num(counts[k]), share(counts[k], total)] for k, lab in labels if counts[k]]
    return [table([head, "Visits", "Share"], rows), ""]


def paid_dist(visits: list) -> list[str]:
    c = Counter(band(x["paid"], (1, 10, 20, 30, 40, 50))[0] for x in visits)
    labels = ["nothing", "1-9 HP", "10-19 HP", "20-29 HP", "30-39 HP", "40-49 HP", "50+ HP"]
    return dist("HP paid in the visit", c, list(enumerate(labels)), len(visits))


def leave_hp(visits: list) -> Counter:
    """HP left after the last thing it paid for, in visits that walked out."""
    out: Counter = Counter()
    for x in visits:
        if x["seq"].endswith("L"):
            hp = x["presses"][-1][0] - (6 - ("Tungsten Rod" in x["relics"]) if x["event"] == SKULL else 0)
            out[band(hp, (11, 21, 31, 41, 51, 61))[0]] += 1
    return out


def stats(e: str, visits: list) -> dict:
    n = len(visits)
    bought = Counter(x["bought"] for x in visits)
    s = dict(n=n, bought=bought, mean=sum(x["bought"] for x in visits) / n, paid=sum(x["paid"] for x in visits) / n,
             seqs=Counter(visit(x) for x in visits))
    if e == SKULL:
        s["times"] = {b: Counter(x["used"][b] for x in visits) for b in "GPC"}
        first = Counter(x["seq"][:1] for x in visits)
        s["first"] = {b: first[b] / n for b in "GPCL"}
        at: dict = {True: Counter(), False: Counter()}  # (presses with a free potion slot or without)
        for c, keys in decisions(e, visits):
            for k in keys:
                if k[0] == "Free potion slots":
                    at[k[1] > 0][c] += 1
        s["potion_at"] = {k: v["P"] / max(sum(v.values()), 1) for k, v in at.items()}
    elif e == DEAD:
        s["fought"] = sum(x["fight"] is not None for x in visits)
        s["got"] = sum(x["got_relic"] for x in visits)
        s["no_search"] = sum(x["seq"] == "L" for x in visits)
        s["gave_up"] = sum(x["seq"].endswith("L") and x["used"]["S"] > 0 for x in visits)
    else:
        got = [x for x in visits if x["got_relic"]]
        s["got"] = len(got)
        s["on"] = Counter(x["used"]["R"] for x in got)
        s["no_reach"] = sum(x["seq"] == "L" for x in visits)
        s["gave_up"] = sum(x["seq"].endswith("L") and x["used"]["R"] > 0 for x in visits)
        s["died"] = sum(x["died"] for x in visits)
        s["paid_got"] = sum(x["paid"] for x in got) / max(len(got), 1)
    return s


def answer(e: str, visits: list) -> list[str]:
    """The short answer's lines about whole visits."""
    s = stats(e, visits)
    n, bought = s["n"], s["bought"]
    lo, mid, hi = (percentile(bought, q) for q in (.25, .5, .75))
    top = [f"{q} ({share(c, n)})" for q, c in s["seqs"].most_common(3)]
    if e == SKULL:
        per = {b: sum(k * v for k, v in c.items()) / n for b, c in s["times"].items()}
        rest = n - s["times"]["C"][0]
        out = [f"- **One visit:** it buys {s['mean']:.1f} things on average, then leaves (middle half {lo}-{hi}). Per visit that "
               f"is gold {per['G']:.1f} times, a potion {per['P']:.1f} and a card {per['C']:.2f}; a card in {share(rest, n)} of visits.",
               f"- **Order:** it opens with gold {100 * s['first']['G']:.0f}%, a potion {100 * s['first']['P']:.0f}% and leaves "
               f"straight away {100 * s['first']['L']:.0f}%. A potion slot matters: it asks for a potion on "
               f"{100 * s['potion_at'][True]:.0f}% of screens with a free slot and {100 * s['potion_at'][False]:.0f}% with none."]
    elif e == DEAD:
        out = [f"- **One visit:** it searches {s['mean']:.1f} times on average and ends up in the elite fight in "
               f"{share(s['fought'], n)} of visits.",
               f"- **It usually keeps searching:** it leaves without searching in {share(s['no_search'], n)} of visits and stops "
               f"after a search in {share(s['gave_up'], n)}. It comes out with the relic in {share(s['got'], n)}."]
    else:
        out = [f"- **One visit:** it reaches in {s['mean']:.1f} times on average (middle half {lo}-{hi}) and pays "
               f"{s['paid']:.0f} HP.",
               f"- **It usually stays until the relic comes out:** it gets the relic in {share(s['got'], n)} of visits, walks "
               f"past without reaching in {share(s['no_reach'], n)} and gives up after at least one miss in "
               f"{share(s['gave_up'], n)}."]
    return out + [f"- **Most common visits:** {'; '.join(top)}."]


def chat(e: str, visits: list) -> str:
    """One sentence for the stream's !event."""
    s = stats(e, visits)
    n = s["n"]
    if e == SKULL:
        per = {b: sum(k * v for k, v in c.items()) / n for b, c in s["times"].items()}
        return (f"In 5M games the AI buys {s['mean']:.1f} things a visit (gold {per['G']:.1f}, potion {per['P']:.1f}), "
                "then leaves.")
    if e == DEAD:
        return (f"In 5M games the AI searches {s['mean']:.1f} times a visit and ends in the elite fight "
                f"{share(s['fought'], n)} of the time.")
    return (f"In 5M games the AI reaches {s['mean']:.1f} times a visit for {s['paid']:.0f} HP and gets the relic "
            f"{share(s['got'], n)} of the time.")


def section(e: str, visits: list) -> list[str]:
    s = stats(e, visits)
    n = s["n"]
    out = ["## A whole visit", "",
           f"Here one button can be pressed again and again, so these follow each of {num(n)} visits from arrival to the end. "
           "They are the AI's choices, not a test of which is best.", ""]
    arrive: dict = defaultdict(list)
    for x in visits:
        for k in arrival(e, x):
            arrive[k].append(x)
    if e == SKULL:
        out += ["Each thing costs 6 HP the first time and 1 more each time you buy that same thing again. Leaving costs 6 HP. "
                "Gold is 90 a time, the card is a random uncommon colorless one and the potion is random.", "",
                "### How many things it buys before leaving", ""]
        out += dist("Things bought", Counter({min(k, 8): 0 for k in s["bought"]}) + capped(s["bought"], 8),
                    [(k, f"{k}" if k < 8 else "8 or more") for k in range(9)], n)
        out += ["### How many times it presses each button in a visit", ""]
        rows = []
        for b in "GPC":
            c = s["times"][b]
            rows.append([NAMES[b]] + [share(sum(v for k, v in c.items() if lo <= k <= hi), n)
                                      for lo, hi in ((0, 0), (1, 1), (2, 2), (3, 4), (5, 99))] + [num(n)])
        out += [table(["Button", "Never", "Once", "Twice", "3-4 times", "5 or more", "n visits"], rows), "",
                "### What it presses first, second, third", ""]
        out += press_order(visits, "GPCL")
    elif e == DEAD:
        out += ["Three searches at most. Behind them are 30 gold, a relic and nothing, in random order. Each search can instead "
                "wake an elite: 35% on the first, 60% on the second, 85% on the third. Win the fight and you still get what was "
                "left to find.", "", "### How the visit ends", ""]
        ends: Counter = Counter()
        for x in visits:
            k = x["used"]["S"]
            ends[0 if x["fight"] else 1 if x["seq"].endswith("L") else 2, k] += 1
        labels = [((0, k), f"Elite on search {k}") for k in (1, 2, 3)]
        labels += [((1, 0), "Left without searching")]
        labels += [((1, k), f"Left after {k} search" + ("es" if k > 1 else "")) for k in (1, 2, 3)]
        labels += [((2, 3), "All three searches, no elite")]
        out += dist("How it ended", ends, labels, n)
    else:
        out += ["The first reach costs 5 HP and works 26% of the time. Every miss makes the next one cost 1 HP more and work "
                "10 points more often: 36%, 46%, 56%, 66%, 76%, 86%, 96%, then always.", "",
                "### How the visit ends", ""]
        ends = Counter()
        for x in visits:
            r = x["used"]["R"]
            if x["got_relic"]:
                ends[0, min(r, 7)] += 1
            elif x["seq"].endswith("L"):
                ends[1, min(r, 4)] += 1
            elif x["died"]:
                ends[2, 0] += 1
        labels = [((0, r), f"Relic on reach {r}" if r < 7 else "Relic on reach 7 or later") for r in range(1, 8)]
        labels += [((1, 0), "Left without reaching")]
        labels += [((1, r), f"Left after {r} miss" + ("es" if r > 1 else "") if r < 4 else "Left after 4 or more misses")
                   for r in range(1, 5)]
        labels += [((2, 0), "Died reaching in")]
        out += dist("How it ended", ends, labels, n)
    out += ["### Most common visits", ""]
    top = s["seqs"].most_common(10)
    rows = [[q, num(c), share(c, n)] for q, c in top]
    out += [table(["In order", "Visits", "Share"], rows), "",
            f"The ten above are {share(sum(c for _, c in top), n)} of all visits.", ""]
    heading = {SKULL: "When it buys, and what", OOZE: "When it keeps reaching", DEAD: "When it keeps searching"}[e]
    out += [f"### {heading}", "",
            "Each time it had the choice, by the state at that moment. HP is the HP it had just before pressing."
            + (" Free potion slots are counted from the last fight, reward or shop before the event." if e == SKULL else ""), ""]
    out += press_table(e, visits, {SKULL: "GPCL", OOZE: "RL", DEAD: "SL"}[e])
    if e != SKULL:
        step = "reach" if e == OOZE else "search"
        out += ["### When it gives up", "",
                f"The share that leaves instead of going on, by HP now and which {step} is next.", ""]
        out += give_up(e, visits)
    what = {SKULL: "things bought", OOZE: "reaches", DEAD: "searches"}[e]
    out += [f"### How far it goes, by how it arrived", "", f"Average {what} in a visit, by the state on arrival.", ""]
    rows = []
    for label, group in split(arrive):
        if len(group) < FEW:
            continue
        m = len(group)
        mean = sum(x["bought"] for x in group) / m
        if e == SKULL:
            per = [f"{sum(x['used'][b] for x in group) / m:.2f}" for b in "GPC"]
        elif e == OOZE:
            per = [share(sum(x["got_relic"] for x in group), m), f"{sum(x['paid'] for x in group) / m:.1f}"]
        else:
            per = [share(sum(x["fight"] is not None for x in group), m), share(sum(x["got_relic"] for x in group), m)]
        rows.append([label, f"{mean:.2f}"] + per + [num(m)])
    heads = {SKULL: ["Gold", "Potion", "Card"], OOZE: ["Got the relic", "HP paid"], DEAD: ["Fought", "Got the relic"]}[e]
    out += [table(["Arrived with", f"Average {what}"] + heads + ["n visits"], rows), ""]
    if e == DEAD:
        return out + fight_table(visits) + leaving(e, visits)
    out += ["### HP it pays", "",
            f"{s['paid']:.1f} HP a visit on average" + ("" if e == SKULL else f" ({s['paid_got']:.1f} in visits that got the relic)")
            + (", the price of leaving included." if e == SKULL else "."), ""]
    return out + paid_dist(visits) + leaving(e, visits)


def leaving(e: str, visits: list) -> list[str]:
    out = ["### HP it has left when it leaves", "",
           {SKULL: "After the last thing it paid for.", OOZE: "Only visits that walked out without the relic.",
            DEAD: "Only visits that walked away without a fight."}[e], ""]
    c = leave_hp(visits)
    labels = ["10 or less", "11-20", "21-30", "31-40", "41-50", "51-60", "61 or more"]
    return out + dist("HP left", c, list(enumerate(labels)), sum(c.values()))


def fight_table(visits: list) -> list[str]:
    by: dict = defaultdict(list)
    for x in visits:
        if x["fight"]:
            by[x["fight"][0]].append(x["fight"])
    rows = [[name.replace(" Event", ""), num(len(f)), f"{sum(d for _, d, _ in f) / len(f):.1f}",
             f"{100 * sum(k for _, _, k in f) / len(f):.1f}%"] for name, f in sorted(by.items(), key=lambda t: -len(t[1]))]
    return ["### The elite fight", "", "Which of the three it is was set when the event appeared.", "",
            table(["Elite", "Fights", "HP lost", "Died"], rows), ""]


def capped(counts: Counter, cap: int) -> Counter:
    out: Counter = Counter()
    for k, v in counts.items():
        out[min(k, cap)] += v
    return out


def press_order(visits: list, letters: str) -> list[str]:
    at: dict = defaultdict(Counter)
    for x in visits:
        for i, c in enumerate(x["seq"]):
            at[min(i, 7)][c] += 1
    rows = []
    for i in sorted(at):
        m = sum(at[i].values())
        if m >= FEW:
            label = f"Press {i + 1}" if i < 7 else "Press 8 or later"
            rows.append([label] + [f"{100 * at[i][b] / m:.0f}%" for b in letters] + [num(m)])
    return ["Of the visits that got that far:", "",
            table(["State"] + [NAMES[b] for b in letters] + ["n screens"], rows), ""]


def give_up(e: str, visits: list) -> list[str]:
    tot: dict = defaultdict(lambda: [0, 0])
    for x in visits:
        for i, (c, press) in enumerate(zip(x["seq"], x["presses"])):
            cell = tot[band(press[0], (13, 21, 31, 46, 61)), min(i, 5)]
            cell[0] += c == "L"
            cell[1] += 1
    rows = []
    for hp in sorted({k[0] for k in tot}):
        cells = [tot.get((hp, i), (0, 0)) for i in range(6 if e == OOZE else 3)]
        rows.append([f"HP {hp[1]}"] + [share(left, m) if m >= FEW else "–" for left, m in cells])
    heads = [f"Reach {i}" for i in range(1, 6)] + ["Reach 6+"] if e == OOZE else [f"Search {i}" for i in (1, 2, 3)]
    return [table(["HP now"] + heads, rows), ""]
