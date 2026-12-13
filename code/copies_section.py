"""STS-86: the "How many copies" part of each card guide, from copies_extract.py's summary."""
from __future__ import annotations

import math

import duckdb

from guidelib import num, plus, signed, table

ORDER = ("First", "Second", "Third", "Fourth", "Fifth or later")
NTH = ("first", "second", "third", "fourth", "fifth")
COUNT = ("none", "one", "two", "three", "four", "five or more")
FEW = "too few runs"
LEAST, WIDEST = 3000, 0.5  # offers, and the widest ± a number is shown with
SMALLEST = 0.05  # wins per 100: a copy this little above an average offer is not worth seeking
MIN_PICKS, MIN_TAKE = 1000, 0.10  # for the taken-against-passed comparison
RELICS = ("Dead Branch", "Runic Pyramid", "Snecko Eye", "Strange Spoon")
MIN_WITH, Z, MIN_GAP = 20000, 4.0, 0.15  # a build-around exception: offers with it, standard errors, wins per 100
MIN_TREND, TREND_GAP = 0.3, 0.1  # or: taking more goes this much less (or more) badly, with offers this far apart


class Copies:
    def __init__(self, path: str):
        cur = duckdb.connect().execute(f"SELECT * FROM read_parquet('{path}')")
        cols = [d[0] for d in cur.description]
        self.rows = {}
        for r in cur.fetchall():
            d = dict(zip(cols, r))
            self.rows[d["y"], d["item"], d["act"], d["k"]] = d

    def get(self, card: str, k: int, act: int = 0, y: str = "") -> dict | None:
        """The numbers for one copy (k = copies already held; 9 = any extra copy), if there are enough runs."""
        r = self.rows.get((y, card, act, k))
        if r is None or r["offer"] is None or r["offered"] < LEAST or not 2 * r["offer_se"] <= WIDEST:
            return None
        return r

    def widening(self, card: str, k: int, y: str = "") -> tuple[float, float] | None:
        """How much worse taking it goes than taking a first copy did (taken against passed, minus the same for k = 0)."""
        a, b = self.rows.get((y, card, 0, 0)), self.rows.get((y, card, 0, k))
        for r in (a, b):
            if not r or r["pick"] is None or min(r["taken"], r["passed"]) < MIN_PICKS or r["taken_share"] < MIN_TAKE:
                return None
        return b["pick"] - a["pick"], math.hypot(a["pick_se"], b["pick_se"])


def helps(r: dict) -> bool:
    return r["offer"] > 2 * r["offer_se"] and r["offer"] >= SMALLEST


def stops(C: Copies, card: str, y: str = "") -> tuple[int, dict | None]:
    """(how many leading copies beat an average offer, the numbers for the next one or None if too few runs)."""
    for k in range(5):
        r = C.get(card, k, y=y)
        if r is None or not helps(r):
            return k, r
    return 5, None


def hurts_from(C: Copies, card: str, y: str = "") -> int | None:
    """The first copy number from which taking it goes clearly worse than taking a first copy did."""
    for k in range(1, 5):
        w, r = C.widening(card, k, y), C.get(card, k, y=y)
        if w and r and not helps(r) and w[0] <= -0.2 and w[0] + 2 * w[1] < 0:
            return k + 1
    return None


def take_up_to(n: int, nxt: dict | None) -> str:
    """The short form, for the index table."""
    if n == 0:
        return "?" if nxt is None else "0"
    return "5+" if n == 5 else f"{n}+" if nxt is None else str(n)


def answer(C: Copies, card: str) -> str:
    """The plain one-line answer."""
    n, nxt = stops(C, card)
    first = C.get(card, 0)
    if first is None:
        return "Too few runs to say."
    worse = lambda r: r["offer"] < -2 * r["offer_se"]
    if n == 0:
        out = ("**do not go looking for it.** Even the first copy is " +
               ("worse than an average offer" if worse(first) else "only about an average offer"))
        out += (f", and the AI takes it {'less than 1' if first['taken_share'] < .005 else f"only {100 * first['taken_share']:.0f}"}% of the time." if first["taken_share"] < MIN_TAKE
                else ".")
    elif n == 5:
        out = "**as many as you are offered.** Every copy measured, the fifth and later too, still beats an average offer."
    else:
        out = f"**{COUNT[n]}{' is worth seeking' if n == 1 else ' are worth seeking'}.** "
        if nxt is None:
            out += f"Too few runs to say about a {NTH[n]}."
        elif worse(nxt):
            out += f"A {NTH[n]} copy is worse than an average offer."
        else:
            out += f"A {NTH[n]} copy is about an average offer: it stops helping."
    h = hurts_from(C, card)
    if h:
        out += (f" From the {NTH[h - 1]} copy on, taking one also does clearly worse against passing than taking the first did, "
                "a sign that extra copies start to hurt.")
    return out


def trend(C: Copies, card: str, y: str) -> tuple[float, float] | None:
    """How much worse (or better) taking an extra copy goes than taking a first one, in runs y."""
    w = C.widening(card, 9, y)
    return w if w and C.rows[y, card, 0, 9]["taken"] >= MIN_PICKS else None


def exceptions(C: Copies, card: str) -> list[tuple[str, float]]:
    """Build-arounds that change what an extra copy is worth: [(name, gap)], biggest gap first. Either rule will do:
    the offers differ (after allowing for how often the two groups lose), or taking more goes steadily worse on one side
    only (STS-80's measure) with the offers differing the same way."""
    out = []
    for y in sorted({key[0] for key in C.rows if key[0] and key[0][0] != "!"}):
        a, b = C.get(card, 9, y=y), C.get(card, 9, y="!" + y)
        if y == card or not a or not b or a["offered"] < MIN_WITH or b["offered"] < MIN_WITH:
            continue
        scale = a["loss"] / b["loss"]  # as in the synergy tables: runs that lose less have less left to gain
        gap, plain = a["offer"] - scale * b["offer"], a["offer"] - b["offer"]
        se = math.hypot(a["offer_se"], scale * b["offer_se"])
        # (a plain difference of the same sign, so the loss scaling alone cannot make an exception)
        offers = abs(gap) >= max(Z * se, MIN_GAP) and abs(plain) >= MIN_GAP and gap * plain > 0
        t, u = trend(C, card, y), trend(C, card, "!" + y)
        taking = bool(t and u and abs(t[0] - u[0]) >= max(Z * math.hypot(t[1], u[1]), MIN_TREND)
                      and abs(plain) >= TREND_GAP and (t[0] - u[0]) * plain > 0 and gap * plain > 0 and abs(gap) >= 2 * se)
        if offers or taking:
            out.append((y, plain))
    return sorted(out, key=lambda t: -abs(t[1]))


def exception_line(C: Copies, card: str, y: str, gap: float) -> str:
    n, nxt = stops(C, card, y)
    m, _ = stops(C, card, "!" + y)
    a, b = C.get(card, 9, y=y)["offer"], C.get(card, 9, y="!" + y)["offer"]
    out = (f"**With {y}**, extra copies are worth {'more' if gap > 0 else 'less'} ({plus(a)} wins per 100 against {plus(b)} "
           "without it" + (", still no better than an average offer" if gap > 0 and a <= 0 else "") + ")")
    if n != m and (n > m) == (gap > 0) and (n or nxt is not None):
        out += f"; worth seeking: {'as many as you are offered' if n == 5 else COUNT[n]}, against {'five or more' if m == 5 else COUNT[m]}"
    t, u = trend(C, card, y), trend(C, card, "!" + y)
    if t and u and u[0] <= -MIN_TREND and t[0] > -0.15:
        out += "; taking more does not go steadily worse, as it does without it"
    elif t and u and t[0] <= -MIN_TREND and u[0] > -0.15:
        out += "; taking more goes steadily worse, which it does not without it"
    return out + "."


def summary_bullets(C: Copies, card: str) -> list[str]:
    ex = exceptions(C, card)[:2]
    tail = "".join(" " + exception_line(C, card, y, gap) for y, gap in ex)
    return [f"**How many to take:** {answer(C, card)}{tail}"]


def cell(r: dict | None) -> str:
    return signed(r["offer"], r["offer_se"]) if r else FEW


def section(C: Copies, card: str) -> list[str]:
    out = ["## How many copies", "", f"**How many to take:** {answer(C, card)}", "",
           "Each row compares runs offered the card with runs offered something else at the same floor, both already holding "
           "that many copies (upgraded ones count). A plus means the copy is worth more than an average offer. A minus means "
           "worse than an average offer, not that taking it loses games: the comparison is with the other card you could have "
           "had, not with taking nothing. Runs holding many copies are ones that lived long enough to be offered them, so "
           "compare across rows with care. The one-line answer counts a copy less than 0.05 above an average offer as average.", ""]
    rows = []
    for k in range(5):
        r = C.get(card, k)
        raw = C.rows.get(("", card, 0, k))
        w = C.widening(card, k) if k else None
        rows.append([ORDER[k], cell(r), f"{100 * raw['taken_share']:.0f}%" if r else "–", num(raw["offered"]) if raw else "0",
                     "–" if k == 0 else signed(w[0], w[1]) if w and r else FEW])
    out += [table(["Copies", "Wins per 100", "Taken", "n offered", "Taking it, against the first copy"], rows), "",
            "The table's last column, \"against the first copy\", is taken against passed (another card or none) at the same floor, minus the same number for a first "
            "copy. A minus means that taking one more goes worse than taking the first did. The AI chooses when to take, so "
            "this is weaker evidence than the first number.", ""]
    rows = [[ORDER[k], *(cell(C.get(card, k, a)) for a in (1, 2, 3))] for k in range(5)]
    out += ["**By act** (wins per 100):", "", table(["Copy", "Act 1", "Act 2", "Act 3"], rows), ""]
    ex = exceptions(C, card)[:3]
    for y, gap in ex:
        rows = []
        for k in range(5):
            a, b = C.get(card, k, y=y), C.get(card, k, y="!" + y)
            if a or b:
                rows.append([ORDER[k], cell(a), cell(b),
                             f"{100 * a['taken_share']:.0f}% / {100 * b['taken_share']:.0f}%" if a and b else "–",
                             num(a["offered"]) if a else "–"])
        out += [f"### With and without {y}", "", exception_line(C, card, y, gap), "",
                table(["Copies", f"With {y}", f"Without {y}", "Taken with / without", "n with it"], rows), ""]
    if not ex:
        out += ["None of the build-around cards and relics checked clearly changes this.", ""]
    return out
