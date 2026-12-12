"""Shared pieces for the per-item guides (cards now; encounters and events later): the offered-vs-not estimator,
tiers, markdown tables and file names. See extract.py for the per-run context sums and card_guides.py for the pages."""
from __future__ import annotations

import math
import re

# same cuts as tierdraw.py (standard deviations of the list)
CUTS = [("S", 1.5), ("A", .7), ("B", .15), ("C", -.4), ("D", -1.1), ("F", -1e9)]
TIER_ORDER = [t for t, _ in CUTS]
STARTERS = ("Bash", "Defend", "Strike")


def tiers(rows: list[dict]) -> dict[str, str]:
    """rows: {item, extra, se}. Items within 2 standard errors of 0 cannot be told from an average offer: tier C."""
    xs = [r["extra"] for r in rows]
    mean = sum(xs) / len(xs)
    sd = math.sqrt(sum((x - mean) ** 2 for x in xs) / len(xs)) or 1.0
    return {r["item"]: "C" if abs(r["extra"]) < 2 * r["se"] else next(t for t, c in CUTS if r["extra"] / sd > c)
            for r in rows}


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def table(head: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(head) + " |", "|" + "|".join(["---"] + ["---:"] * (len(head) - 1)) + "|"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def num(x: int | float) -> str:
    """A sample size, short."""
    x = float(x)
    if x >= 1e6:
        return f"{x / 1e6:.1f}M"
    if x >= 1e4:
        return f"{x / 1e3:.0f}k"
    return f"{x:,.0f}"


def pct(a: float, b: float, digits: int = 0) -> str:
    return f"{100 * a / b:.{digits}f}%" if b else "–"


def plus(x: float, digits: int = 2) -> str:
    """+0.12 / -0.12; whatever rounds to nothing is written without a sign (no "-0.00")."""
    s = f"{x:+.{digits}f}"
    return s[1:] if float(s) == 0 else s


def rate(a: float, b: float, digits: int = 0) -> str:
    """100 * a / b for a non-zero count; "<1" / "<0.1" when it would round to 0."""
    least = 10.0 ** -digits
    return f"<{least:g}" if 100 * a / b < least else f"{100 * a / b:.{digits}f}"


def signed(x: float, se: float, digits: int = 2) -> str:
    """A difference ± 2 standard errors (about a 95% range); in brackets when that range includes 0."""
    s = f"{plus(x, digits)} ±{2 * se:.{digits}f}"
    return f"({s})" if abs(x) < 2 * se else s


def effect(cells) -> tuple[float, float, float]:
    """cells: (n1, sum1, n0, sum0, variance of one observation) per stratum. -> (mean difference, standard error, n1)."""
    num_ = den = var = total = 0.0
    for n1, s1, n0, s0, v in cells:
        if n1 <= 0 or n0 <= 0:
            continue
        w = n1 * n0 / (n1 + n0)
        num_ += w * (s1 / n1 - s0 / n0)
        den += w
        var += w * w * v * (1 / n1 + 1 / n0)
        total += n1
    if not den:
        return 0.0, float("inf"), 0.0
    return num_ / den, math.sqrt(var) / den, total
