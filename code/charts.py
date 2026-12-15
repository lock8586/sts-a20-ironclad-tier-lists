"""Adds charts to the generated guide pages and tucks their tables into collapsed sections.

    python charts.py <clone of the public repo> [--pages-url https://<user>.github.io/<repo>/]
    python charts.py <clone> <out folder> --pages cards/offering relics/snecko-eye      (preview, clone untouched)

Reads the markdown pages that card_guides.py / relic_guides.py wrote (so the numbers are exactly the published ones) and
writes two versions of each:
    markdown for GitHub: static SVG charts, tables inside <details>. Rewrites cards/ and relics/ in place.
    docs/: self-contained HTML with hover tooltips and sortable tables, for GitHub Pages (branch main, folder /docs).
--pages-url adds a link from each markdown page to its HTML twin. Safe to rerun: whatever an earlier run added is taken
out first, so run it after any regeneration. Does not commit or push. Standard library only."""
from __future__ import annotations

import argparse
import html
import re
import shutil
from pathlib import Path

W = 648
REPO = "https://github.com/lock8586/sts-a20-ironclad-tier-lists/blob/main/"
RAW = "https://raw.githubusercontent.com/lock8586/sts-a20-ironclad-tier-lists/main/"  # docs/ cannot see images/
FOLDERS = ("cards", "relics", "potions", "neow", "events", "enemies")
TWIN = "**[Interactive version of this page]("
OPEN = "<sub>Open a guide: "
# blue / red diverging pair on a neutral surface
# blue / red diverging pair plus grey for noise, on a neutral surface
CSS = """.viz{--bg:#ffffff;--ink:#191919;--ink2:#5f5f5f;--rule:#e4e4e4;--pos:#257de0;--neg:#ec4647;--ref:#8a8a8a;--noise:#c4c4c4}
@media (prefers-color-scheme:dark){.viz{--bg:#191919;--ink:#efefef;--ink2:#a6a6a6;--rule:#333333;--pos:#338ced;--neg:#eb6263;--ref:#7d7d7d;--noise:#585858}}
.viz text{font:15px system-ui,-apple-system,Segoe UI,sans-serif;fill:var(--ink)}
.viz .dim,.viz .dim tspan{fill:var(--ink2)}.viz .small{font-size:12px}.viz .num{font-variant-numeric:tabular-nums}
.viz .head{font-size:13px;font-weight:600}.viz a text.link{fill:var(--pos)}
.viz .bg{fill:var(--bg)}.viz .rule{stroke:var(--rule);stroke-width:1}.viz .zero{stroke:var(--ref);stroke-width:1}
.viz .pos{fill:var(--pos)}.viz .neg{fill:var(--neg)}.viz .unsure{fill:var(--noise)}
.viz path.ci{fill:none;stroke:var(--ink);stroke-width:1.5;opacity:.75}
.viz .hit{fill:transparent}.viz .ring{stroke:var(--bg);stroke-width:1.5}.viz .leader{stroke:var(--ref);stroke-width:1}
.viz text.halo{stroke:var(--bg);stroke-width:4;paint-order:stroke;font-size:13px}.viz g.mark:hover .hit{fill:var(--rule);opacity:.55}"""


# ---- reading the pages ----

def plain(cell: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cell).replace("**", "").strip()


class Num(float):
    """A number that remembers how the table wrote it."""
    text = ""  # the number
    err = 0.0  # the ± after it: 2 standard errors
    full = ""  # both


def value(cell: str):
    """'+1.11' -> (1.11, sure); '(-0.02)' -> (-0.02, unsure); '–' -> None."""
    s = plain(cell)
    m = re.fullmatch(r"\(?([+-]?\d+(?:\.\d+)?)(?: ±(\d+(?:\.\d+)?))?\)?", s)
    if not m:
        return None
    v = Num(m[1])
    v.text, v.err, v.full = m[1], float(m[2] or 0), s.strip("()")
    return v, not s.startswith("(")


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def blocks(text: str):
    """('table', lines) and ('line', [line]) in page order."""
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        if lines[i].startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            yield "table", lines[i:j]
            i = j
        else:
            yield "line", [lines[i]]
            i += 1


# ---- drawing ----
# Every chart is a table you can see: a header row names the columns, one row per item, bars from a shared zero line.

ROW = 30


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def text(x: float, y: float, s: str, cls: str = "", anchor: str = "start") -> str:
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{esc(s)}</text>'


def svg(height: float, body: list[str], title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="viz" viewBox="0 0 {W} {height:.0f}" width="{W}" '
            f'role="img" aria-label="{esc(title)}"><style>{CSS}</style><rect class="bg" width="{W}" height="{height:.0f}" rx="8"/>'
            + "".join(body) + "</svg>")


def axis(values: list[float], left: float, right: float):
    """value -> x, keeping room at both ends for the number written past the end of a bar."""
    lo, hi = min(0.0, *values, 0.0), max(0.0, *values, 0.0)
    if hi == lo:
        hi = 1.0
    x0, x1 = left + (52 if lo < 0 else 2), right - (52 if hi > 0 else 2)
    return lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)


def reach(values) -> list[float]:
    """Both ends of every range, so the axis holds the whiskers."""
    return [e for v in values for e in (v - v.err, v + v.err)]


def bar(x, y: float, v: Num, sure: bool, colour: str = "") -> str:
    """One bar with its number, in a row whose top is y. Grey = cannot be told from zero."""
    z, end = x(0), x(v)
    w, d = abs(end - z), 1 if end >= z else -1
    r = min(4, w)
    cls = "unsure" if not sure else colour or ("pos" if v >= 0 else "neg")
    path = (f'M{z:.1f},{y + 6}h{d * (w - r):.1f}q{d * r:.1f},0 {d * r:.1f},{r:.1f}v{18 - 2 * r:.1f}'
            f'q0,{r:.1f} {-d * r:.1f},{r:.1f}h{-d * (w - r):.1f}z')
    a, b, mid = x(v - v.err), x(v + v.err), y + 15
    whisker = f'<path class="ci" d="M{a:.1f},{mid}H{b:.1f}M{a:.1f},{mid - 5}v10M{b:.1f},{mid - 5}v10"/>' if v.err else ""
    tip = max(end, b) if d > 0 else min(end, a)  # the number goes past whatever sticks out furthest
    return (f'<path class="{cls}" d="{path}"/>' + whisker
            + text(tip + 7 * d, y + 20, v.text, "num" if sure else "dim", "start" if d > 0 else "end"))


def zero(x, top: float, bottom: float) -> str:
    return f'<line class="zero" x1="{x(0):.1f}" x2="{x(0):.1f}" y1="{top}" y2="{bottom}"/>'


def row(y: float, tip: str, inner: str, href: str = "") -> str:
    g = f'<g class="mark"><title>{esc(tip)}</title><rect class="hit" x="4" y="{y}" width="{W - 8}" height="{ROW}"/>{inner}</g>'
    return f'<a href="{esc(href)}">{g}</a>' if href else g


def header(columns: list[tuple]) -> list[str]:
    """(x, text, anchor) column names and the rule under them."""
    return [text(x, 24, s, "head", a) for x, s, a in columns] + [f'<line class="rule" x1="16" x2="{W - 16}" y1="36" y2="36"/>']


def footnote(y: float, unsure: bool) -> list[str]:
    out = [f'<path class="ci" d="M17,{y + 9}H41M17,{y + 4}v10M41,{y + 4}v10"/>',
           text(48, y + 14, "Likely range (95%)", "dim small")]
    if unsure:
        out += [f'<rect class="unsure" x="180" y="{y + 3}" width="12" height="12" rx="3"/>',
                text(198, y + 14, "Grey: the range includes zero, so it may be no effect", "dim small")]
    return out


def bars(name: str, rows: list[tuple], extra: str, domain: list[float] | None = None, what: str = "Extra wins per 100 runs") -> str:
    """rows: (label, value, sure, extra column, tooltip, href, gap above)."""
    left = max([190] + [int(16 + 7.6 * len(r[0])) for r in rows])
    x = axis(domain or reach(r[1] for r in rows), left, 556)
    top = 44
    body = header([(16, name, "start"), (min(x(0), 470), what, "start" if x(0) < 330 else "middle"), (W - 16, extra, "end")])
    marks, y = [], top
    for label, v, sure, col, tip, href, gap in rows:
        if gap:
            marks.append(f'<line class="rule" x1="16" x2="{W - 16}" y1="{y + 6}" y2="{y + 6}"/>')
            y += 12
        marks.append(row(y, tip, text(16, y + 20, label, "link" if href else "") + bar(x, y, v, sure)
                         + text(W - 16, y + 20, col, "dim num", "end"), href))
        y += ROW
    unsure = not all(r[2] for r in rows)
    ranged = any(r[1].err for r in rows)
    body += [zero(x, top, y)] + marks + (footnote(y + 6, unsure) if ranged else [])
    return svg(y + (30 if ranged else 8), body, f"{name}: {what.lower()}")


def watch(rows: list[tuple]) -> str:
    """Cards to watch out for. rows: (label, extra HP lost, deaths cell, worse on deaths too, tooltip, href)."""
    left = max([190] + [int(16 + 8.4 * len(r[0])) for r in rows])
    x = axis(reach(r[1] for r in rows), left, 540)
    top = 44
    body = header([(16, "Card", "start"), ((left + 540) / 2, "Extra HP lost, % of max", "middle"),
                   (W - 16, "Deaths per 100", "end")])
    marks, y = [], top
    for label, v, deaths, both, tip, href in rows:
        cls = ("link " if href else "") + ("strong" if both else "")
        flag = f'<rect class="flag" x="4" y="{y + 1}" width="{W - 8}" height="{ROW - 2}" rx="4"/>' if both else ""
        marks.append(row(y, tip, flag + text(16, y + 20, label, cls.strip()) + bar(x, y, v, True, "neg")
                         + text(W - 16, y + 20, deaths, "num strong" if both else "dim num", "end"), href))
        y += ROW
    style = "<style>.viz .flag{fill:var(--neg);opacity:.14}.viz text.strong{font-weight:700}</style>"  # only this chart
    body = [style] + body + [zero(x, top, y)] + marks + footnote(y + 6, False)
    if any(r[3] for r in rows):
        body += [f'<rect class="flag" x="180" y="{y + 9}" width="22" height="12" rx="3"/>',
                 text(208, y + 20, "Shaded: clearly more deaths with it too", "dim small")]
    return svg(y + 30, body, "Cards to watch out for: extra HP lost and deaths per 100")


def versus(name: str, rows: list[tuple], columns: tuple = ("With it", "Without")) -> str:
    """rows: (label, note, difference from expected, value with, value without, tooltip, href)."""
    x = axis(reach(r[2] for r in rows), 196, 470)
    top = 44
    body = header([(16, name, "start"), (333, "Better or worse than expected", "middle"), (546, columns[0], "end"),
                   (W - 16, columns[1], "end")])
    marks, y = [], top
    for label, note, diff, with_, without, tip, href in rows:
        cls = ' class="link"' if href else ""
        name_ = f'<text x="16" y="{y + 20}"{cls}>{esc(label)}' + (f'<tspan class="dim small"> {note}</tspan>' if note else "") + "</text>"
        marks.append(row(y, tip, name_ + bar(x, y, diff, True) + text(546, y + 20, with_.text, "num", "end")
                         + text(W - 16, y + 20, without.text, "dim num", "end"), href))
        y += ROW
    return svg(y + 30, body + [zero(x, top, y)] + marks + footnote(y + 6, False), f"{name}: better or worse than expected")


def stacked(names: list[str], rows: list[tuple]) -> str:
    """One bar per state, cut by the share each button got. rows: (state, [percent per name], n)."""
    left, right = max([190] + [int(16 + 7.6 * len(r[0])) for r in rows]), W - 80
    shade = (1, .6, .35, .18) if len(names) <= 4 else (1, .75, .52, .32, .18)
    body, y = [], 14
    x = left
    for name, a in zip(names, shade):  # the key
        body += [f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" style="fill:var(--pos);opacity:{a}"/>',
                 text(x + 17, y + 11, name, "small")]
        x += 30 + 7 * len(name)
    body.append(text(W - 16, y + 11, "n", "head", "end"))
    y = 40
    for state, shares, n in rows:
        inner, x = [text(16, y + 20, state)], float(left)
        for share, a in zip(shares, shade):
            w = (right - left) * share / 100
            inner.append(f'<rect x="{x:.1f}" y="{y + 6}" width="{max(w - 1, 0):.1f}" height="18" style="fill:var(--pos);opacity:{a}"/>')
            x += w
        inner.append(text(W - 16, y + 20, n, "dim num", "end"))
        tip = f"{state}: " + ", ".join(f"{m} {s}%" for m, s in zip(names, shares))
        body.append(row(y, tip, "".join(inner)))
        y += ROW
    return svg(y + 8, body, "Share of clicks by state")


def bosses(acts: list[tuple], columns: tuple = ("Boss", "HP saved in the fight", "Deaths avoided per 100"),
           title: str = "Against the bosses") -> str:
    """Two bar columns side by side. acts: (heading or "", [(label, left or None, right or None, tooltip[, href[, note]])])."""
    every = [b for _, rows in acts for b in rows]
    names = max([190] + [int(24 + 7.6 * len(b[0])) for b in every])  # room for a long first column
    names += 72 if any(len(b) > 5 for b in every) else 0  # and for the note at its right edge
    xs = [axis(reach(b[i][0] for b in every if b[i]) or [0], left, right) for i, left, right in ((1, names, 400), (2, 420, 632))]
    body = header([(16, columns[0], "start"), (295, columns[1], "middle"), (526, columns[2], "middle")])
    y, marks, spans, unsure = 40, [], [], False
    for heading, rows in acts:
        if heading:
            marks.append(text(16, y + 22, heading, "head"))
        y += 30 if heading else 4
        first = y
        for boss, hp, deaths, tip, *more in rows:
            inner = text(16, y + 20, boss, "link" if more and more[0] else "")
            if len(more) > 1:
                inner += text(names - 6, y + 20, more[1], "dim num", "end")
            for x, value_ in zip(xs, (hp, deaths)):
                inner += bar(x, y, *value_) if value_ else text(x(0) + 7, y + 20, "–", "dim")
                unsure |= bool(value_) and not value_[1]
            marks.append(row(y, tip, inner, *more[:1]))
            y += ROW
        spans.append((first, y))
    body += [zero(x, a, b) for x in xs for a, b in spans] + marks + footnote(y + 6, unsure)
    return svg(y + 30, body, title)


def leader(x0: float, y0: float, x: float, y: float) -> str:
    """A line from a name to the edge of its dot."""
    length = ((x - x0) ** 2 + (y - y0) ** 2) ** .5 or 1
    return (f'<line class="leader" x1="{x0:.1f}" y1="{y0:.1f}" x2="{x - 8 * (x - x0) / length:.1f}" '
            f'y2="{y - 8 * (y - y0) / length:.1f}"/>')


def place_names(group: list[tuple], dots: list[tuple], boxes: list[tuple], frame: tuple, left_of: bool) -> list[str]:
    """group: (label, x, y of its dot). Each name goes right beside its dot if every one of the group fits there without
    covering a dot or another name. A crowded group is instead listed in one column, in the order of its dots, on the
    empty side of the chart (left of the best, right of the worst), so the lines to the dots are short and do not cross.
    boxes (dots and names already placed) is added to."""
    left, top, right, bottom = frame

    def free(a: tuple) -> bool:
        return (a[0] >= left and a[1] >= top and a[2] <= right and a[3] <= bottom
                and not any(a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3] for b in boxes))

    def label_box(label: str, x: float, y: float) -> tuple | None:
        w, h = 6.6 * len(label) + 4, 15
        for gap in (10, 18):
            for bx, by in ((x - gap - w, y - h / 2), (x + gap, y - h / 2), (x - w / 2, y - gap - h), (x - w / 2, y + gap)):
                if free((bx, by, bx + w, by + h)):
                    return bx, by, bx + w, by + h
        return None

    out, before = [], len(boxes)
    for label, x, y in group:
        box = label_box(label, x, y)
        if not box:
            break
        boxes.append(box)
        out.append(text((box[0] + box[2]) / 2, box[3] - 3, label, "halo", "middle"))
    else:
        return out
    del boxes[before:]

    out, gap, group = [], 18, sorted(group, key=lambda g: (g[2], g[1]))
    height = gap * (len(group) - 1)
    first = min(max(sum(g[2] for g in group) / len(group) - height / 2, top + 14), bottom - 8 - height)
    near = [x for x, y in dots if first - 6 <= y <= first + height + 8]
    edge = [g[1] for g in group]
    wide = max(6.6 * len(g[0]) for g in group)
    column = max(min(near + edge) - 28, left + wide) if left_of else min(max(near + edge) + 28, right - wide)
    for i, (label, x, y) in enumerate(group):
        ly = first + i * gap
        out.append(leader(column + (5 if left_of else -5), ly, x, y))
        out.append(text(column, ly + 4, label, "halo", "end" if left_of else "start"))
        w = 6.6 * len(label)
        boxes.append((column - w, ly - 8, column, ly + 8) if left_of else (column, ly - 8, column + w, ly + 8))
    return out


def scatter(name: str, points: list[tuple], verb: str, named: bool) -> str:
    """points: (name, take %, value, sure, tooltip, href). All dots first, then names on top of them, so no dot can
    cover a name. Value rises with take rate, which leaves the top left and bottom right empty: the names go there."""
    height, x0, x1, y0, y1 = 500, 78, W - 24, 442, 50
    lo = min(0.0, *(p[2] for p in points))
    hi = max(0.0, *(p[2] for p in points))
    pad = (hi - lo) * .05
    lo, hi = lo - pad, hi + pad
    X = lambda t: x0 + t / 100 * (x1 - x0)
    Y = lambda v: y0 - (v - lo) / (hi - lo) * (y0 - y1)
    body = [text(16, 24, name, "head"),
            f'<text class="dim small" text-anchor="middle" transform="translate(22 {(y0 + y1) / 2:.0f}) rotate(-90)">Extra wins per 100 runs</text>',
            text((x0 + x1) / 2, y0 + 42, f"How often the AI {verb} it", "dim small", "middle")]
    for t in (0, 25, 50, 75, 100):
        body.append(f'<line class="rule" x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{y1}" y2="{y0}"/>'
                    + text(X(t), y0 + 20, f"{t}%", "dim small", "middle"))
    step = next(s for s in (.1, .25, .5, 1, 2, 5, 10) if (hi - lo) / s <= 7)
    for k in range(int(lo // step), int(hi // step) + 1):
        if lo <= k * step <= hi:
            body.append(f'<line class="{"rule" if k else "zero"}" x1="{x0}" x2="{x1}" y1="{Y(k * step):.1f}" y2="{Y(k * step):.1f}"/>'
                        + text(x0 - 8, Y(k * step) + 4, f"{k * step:+g}" if k else "0", "dim small", "end"))
    for _, take, v, sure, tip, href in points:
        cls = "unsure" if not sure else "pos" if v >= 0 else "neg"
        dot = (f'<g class="mark"><title>{esc(tip)}</title><circle class="hit" cx="{X(take):.1f}" cy="{Y(v):.1f}" r="11"/>'
               f'<circle class="{cls} ring" cx="{X(take):.1f}" cy="{Y(v):.1f}" r="6"/></g>')
        body.append(f'<a href="{esc(href)}">{dot}</a>' if href else dot)
    ranked = sorted((p for p in points if p[3]), key=lambda p: -p[2])
    best = [p for p in ranked if p[2] > 0][:8]
    worst = [p for p in ranked if p[2] < 0][-4:]
    if named:
        dots = [(X(p[1]), Y(p[2])) for p in points]
        boxes = [(x - 7, y - 7, x + 7, y + 7) for x, y in dots]
        for group, left_of in ((best, True), (worst, False)):
            body += place_names([(p[0], X(p[1]), Y(p[2])) for p in group], dots, boxes, (x0, y1 - 14, x1 + 16, y0), left_of)
    return svg(height, body, f"{name}: value against how often the AI {verb} it")


def index_points(page: str, href) -> dict[str, tuple[list[tuple], str]]:
    """section of an index page -> (points from all its tier tables, "takes" or "buys")."""
    out: dict[str, tuple[list, str]] = {}
    section = ""
    for kind, lines in blocks(page):
        if kind == "line" and lines[0].startswith("## "):
            section = lines[0][3:]
        elif kind == "table":
            head = [plain(h) for h in cells(lines[0])]
            take = next((h for h in ("Taken", "Bought") if h in head), None)
            if not take or "Wins per 100" not in head:
                continue
            for line in lines[2:]:
                r = cells(line)
                v, share = value(r[head.index("Wins per 100")]), plain(r[head.index(take)])
                m = re.search(r"\]\(([^)]+)\)", r[0])
                if v:
                    tip = f"{plain(r[0])}: {v[0].full} wins per 100, {take.lower()} {share}, n {plain(r[head.index('n offered')])}"
                    points = out.setdefault(section, ([], "buys" if take == "Bought" else "takes"))[0]
                    points.append((plain(r[0]), {"never": 0, "0%": 0, "under 1%": .5, "<1%": .5}.get(share, None) if "%" not in share or "<" in share
                                   or share.startswith("under") else float(share.rstrip("%")), v[0], v[1], tip, href(m[1]) if m else ""))
    return out


# ---- which chart a table gets ----

def shaded(name: str, columns: list[str], rows: list[tuple]) -> str:
    """A grid of shares, darker for higher. rows: (label, [(percent or None, shown, n)])."""
    left = max([150] + [int(16 + 7.6 * len(r[0])) for r in rows])
    wide = (W - 16 - left) / len(columns)
    body = [text(16, 22, "n in small type", "dim small")]
    body += [text(left + wide * (i + .5), 22, c, "head", "middle") for i, c in enumerate(columns)]
    y = 32
    for label, cells_ in rows:
        inner = [text(16, y + 25, label)]
        for i, (share, shown, n) in enumerate(cells_):
            x = left + wide * i
            if share is not None:
                inner.append(f'<rect x="{x + 2:.1f}" y="{y + 2}" width="{wide - 4:.1f}" height="36" rx="4" '
                             f'style="fill:var(--pos);opacity:{.06 + .5 * share / 100:.2f}"/>')
            inner.append(text(x + wide / 2, y + 19, shown, "num", "middle") + text(x + wide / 2, y + 33, n, "small num", "middle"))
        tip = f"{label}: " + ", ".join(f"{c} {s} (n {n})" for c, (_, s, n) in zip(columns, cells_))
        body.append(row(y, tip, "".join(inner)))
        y += 40
    return svg(y + 8, body, name)


def count(head) -> str:
    """The sample-size column (event pages count visits, not offers)."""
    return next((h for h in ("n offered", "n") if h in head), "n visits")


def charts_for(head: list[str], rows: list[list[str]], href=None) -> list[tuple[str, str]]:
    """-> [(file suffix, svg)] for one table of an item page; [] leaves it as a table only."""
    head = [plain(h) for h in head]
    col = {h: i for i, h in enumerate(head)}

    def target(cell: str) -> str:
        m = re.search(r"\]\(([^)]+)\)", cell)
        return href(m[1]) if m and href else ""

    if (head[0] in ("HP going in", "Floor") and head[1] == "Deaths per 100") or head[1:2] == ["Fights it was drunk in"]:
        drunk = head[1] != "Deaths per 100"  # (enemy guides)
        at = 2 if drunk else 1
        data = []
        for r in rows:
            shown = plain(r[at])
            v = Num(float(shown.strip("<%")))
            v.text = v.full = shown
            label = f"Floor {plain(r[0])}" if head[0] == "Floor" else plain(r[0])
            data.append((label, v, True, plain(r[1] if drunk else r[-1]),
                         f"{label}: {shown} {'of fights' if drunk else 'deaths per 100'}, n {plain(r[1] if drunk else r[-1])}",
                         target(r[0]), False))
        what = "Share of fights it was drunk in" if drunk else "Deaths per 100 fights"
        suffix = "drunk-here" if drunk else "by-" + slugify(head[0])
        return [(suffix, bars(head[0], data, "n", what=what))]
    if head[0] == "Card to watch out for":  # (enemy guides: STS-98)
        data = []
        for r in rows:
            lost, deaths = value(r[1]), value(r[2])
            name, shown = plain(r[0]), plain(r[2]).strip("()")
            tip = (f"{name}: {lost[0].full} points of max HP more lost, {shown} deaths per 100"
                   f"{'' if deaths[1] else ' (may be no effect)'}, n {plain(r[-1])}")
            data.append((name, lost[0], f"{float(deaths[0]):+.2f}" if float(deaths[0]) else "0.00",
                         deaths[1] and deaths[0] > 0, tip, target(r[0])))
        return [("card-watch", watch(data))] if data else []
    if head[1:3] == ["HP lost", "Deaths per 100"] and head[0] in ("Card", "Relic", "Potion"):  # (enemy guides)
        data = []
        for r in rows:
            lost, sure = value(r[1])
            v = Num(-float(lost))
            v.text, v.err = plus_(-float(lost)), lost.err
            v.full = f"{v.text} ±{v.err:.2f}"
            data.append((plain(r[0]), v, sure, "", f"{plain(r[0])}: HP saved {v.full}, n {plain(r[-1])}",
                         target(r[0]), False))
        if not data:
            return []
        suffix = f"{slugify(head[0])}-{'saves' if data[0][1] > 0 else 'costs'}"
        return [(suffix, bars(head[0], data, "", what="HP saved, % of max"))]
    if head[0].startswith("Share that "):  # (Dead Adventurer: STS-96)
        data = []
        for r in rows:
            found = [re.fullmatch(r"(\S+) \((.+)\)", plain(c)) for c in r[1:]]
            data.append((plain(r[0]), [(None if m[1] == "–" else float(m[1].strip("<>%")), m[1], m[2]) for m in found]))
        return [(slugify(head[0]), shaded(head[0], head[1:], data))] if data else []
    if head[0].startswith("Fight it "):  # (card guides: STS-99)
        data = []
        for r in rows:
            name = plain(r[0])
            tip = (f"{name} ({plain(r[1])}): place {plain(r[2])} cards, HP saved {plain(r[3])}, deaths avoided per 100 "
                   f"{plain(r[4])}, decks {plain(r[-1])}")
            data.append((name, value(r[3]), value(r[4]), tip, target(r[0]), "#" + plain(r[2]).replace(" of ", "/")))
        what = "tested-helps" if "helps" in head[0] else "tested-hurts"
        return [(what, bosses([("", data)], ("Fight", "HP saved, % of max", "Deaths avoided per 100"),
                              head[0].replace("Fight it", "Fights it")))]
    if head[0] == "Boss tested":  # (card guides: STS-99; relic and potion pages keep "Boss", below)
        acts: dict[str, list] = {}
        for r in rows:
            act, name = plain(r[0]).split(": ", 1)
            tip = (f"{name}: place {plain(r[1])} cards, HP saved {plain(r[2])}, deaths avoided per 100 {plain(r[3])}, "
                   f"decks {plain(r[-1])}")
            acts.setdefault(act, []).append((name, value(r[2]), value(r[3]), tip, target(r[0].split(": ", 1)[1]),
                                             "#" + plain(r[1]).replace(" of ", "/")))
        return [("tested-bosses", bosses(list(acts.items()), ("Boss", "HP saved, % of max", "Deaths avoided per 100")))]
    if head[0] in ("Enemy", "Every fight"):  # the enemy lists and the full fight list stay as tables
        return []
    if head == ["Wins per 100", "Taken", "n offered"]:  # one row, already said in the first line of the page
        return []
    if head[0] == "Copies" and head[1].startswith("With "):  # (card guides: with and without a build-around)
        pairs = [(plain(r[0]), value(r[1]), value(r[2]),
                  f"{plain(r[0])} copy: {plain(r[1])} {head[1].lower()}, {plain(r[2])} {head[2].lower()}, n with it {plain(r[-1])}")
                 for r in rows]
        name = head[1][5:]
        return [("copies-with-" + slugify(name), bosses([("", pairs)], ("Copy", head[1], head[2]),
                                                        f"Extra wins per 100 runs, with and without {name}"))]
    if "Value after taking it" in col:
        out = []
        for r in rows:
            d, with_, without = (value(r[col[k]]) for k in ("Difference", "Value after taking it", "Value in other runs"))
            if d and with_ and without:
                tip = (f"{plain(r[0])}: {with_[0].full} after taking it, {without[0].full} in other runs. "
                       f"{d[0].full} against expected. n {plain(r[col['n']])}")
                out.append((plain(r[0]), "", d[0], with_[0], without[0], tip, target(r[0])))
        out.sort(key=lambda r: -r[2])
        return [("cards-after", versus(head[0], out, ("After", "Others")))] if out else []
    if head[1:] == ["Times clicked", "Share"]:
        data = []
        for r in rows:
            v = Num(float(plain(r[2]).strip("%")))
            v.text = v.full = plain(r[2])
            data.append((plain(r[0]), v, True, plain(r[1]), f"{plain(r[0])}: clicked {plain(r[1])} times, {plain(r[2])}", "", False))
        return [("clicks", bars(head[0], data, "Times", what="Share of clicks"))] if data else []
    if head[:2] == ["Card", "Times"]:
        data = []
        for r in rows:
            v = Num(float(plain(r[2]).strip("<")))
            v.text = v.full = plain(r[2])
            data.append((plain(r[0]), v, True, plain(r[1]), f"{plain(r[0])}: {plain(r[1])} times, {plain(r[2])} {head[2].lower()}",
                         target(r[0]), False))
        return [("picks", bars(head[0], data, "Times", what=head[2]))] if data else []
    if (head[0] == "State" and (head[-1] == "n screens" or head[1] == "Not at all")) or (head[0] == "Button" and head[-1] == "n visits"):
        return [("switch" if head[0] == "State" else "times",
                 stacked(head[1:-1], [(plain(r[0]), [int(plain(x).strip("<>%")) for x in r[1:-1]], plain(r[-1])) for r in rows]))]
    if head[1:3] == ["Visits", "All"] or head[0] in ("The text says", "Elite") and head[-1] in ("The elite", "n", "Died in the fight"):
        return []  # (Dead Adventurer: read as they are)
    if head[1:] == ["Visits", "Share"] or head[0] == "Arrived with":  # (whole visits: STS-77)
        arrived = head[0] == "Arrived with"
        data = []
        for r in rows:
            shown = plain(r[1 if arrived else 2])
            v = Num(float(shown.strip("<%")))
            v.text = v.full = shown
            n = plain(r[-1 if arrived else 1])
            data.append((plain(r[0]), v, True, n, f"{plain(r[0])}: {head[1].lower() if arrived else 'share'} {shown}, {n} visits",
                         "", False))
        what = head[1] if arrived else "Share of visits"
        return [("arrived" if arrived else slugify(head[0]), bars(head[0], data, "n" if arrived else "Visits", what=what))]
    if head[1:2] == ["Picked"]:
        data = []
        for r in rows:
            share = plain(r[1])
            v = Num(share.strip("<%") if "%" in share else 0)
            v.text = v.full = share
            data.append((plain(r[0]), v, True, plain(r[col["n"]]), f"{plain(r[0])}: picked {share}, n {plain(r[col['n']])}",
                         target(r[0]), False))
        return [("picked", bars(head[0], data, "n", what="How often it was picked"))] if data else []
    if head[1:2] in (["Bought it"], ["Used it"]):
        data = []
        for r in rows:
            share = plain(r[1])
            v = Num(share.strip("<%"))
            v.text = v.full = share
            data.append((plain(r[0]), v, True, plain(r[col["n"]]), f"{plain(r[0])}: {head[1].lower()} {share}, n {plain(r[col['n']])}",
                         "", False))
        what = "How often it was bought" if head[1] == "Bought it" else "How often it was drunk"
        return [("by-" + slugify(head[0]) if head[1] == "Bought it" else "drunk", bars(head[0], data, "n", what=what))] if data else []
    if "Against same drawback" in col:
        pairs = [(plain(r[0]), value(r[col["Against same drawback"]]), value(r[col["Against all"]]),
                  f"{plain(r[0])}: {plain(r[col['Against same drawback']])} against the same drawback, "
                  f"{plain(r[col['Against all']])} against all, n {plain(r[col['n offered']])}") for r in rows]
        return [("by-drawback", bosses([("", pairs)], (head[0], "Against same drawback", "Against all"),
                                       "Extra wins per 100 runs, by drawback"))]
    if "Value with it" in col:
        out = []
        for r in rows:
            d, with_, without = (value(r[col[k]]) for k in ("Difference", "Value with it", "Value without it"))
            if d and with_ and without:
                label, n = plain(r[0]), plain(r[col["n with it"]])
                tip = (f"{label}: {with_[0].full} wins per 100 with it, {without[0].full} without. "
                       f"{d[0].full} against expected. n with it {n}")
                m = re.search(r"\]\(([^)]+)\)", r[0])
                out.append((label, plain(r[1]) if head[1] == "" and plain(r[1]) in ("relic", "potion") else "", d[0], with_[0], without[0], tip,
                            href(m[1]) if m and href else ""))
        out.sort(key=lambda r: (r[2] < 0, -abs(r[2])))  # one order, biggest first (the table lists cards, then relics, then potions)
        name = head[0]
        suffix = "cards-once-held" if name == "Card" else "with-" + ("higher" if out and out[0][2] > 0 else "lower")
        return [(suffix, versus(name, out))] if out else []
    if head[0] == "Boss":
        acts: dict[str, list] = {}
        takes: dict[str, list[int]] = {}
        for r in rows:
            act, boss = plain(r[0]).split(": ", 1)
            hp, deaths = value(r[1]), value(r[2])
            taken = plain(r[col["Taken"]]) if "Taken" in col else ""
            tip = f"{boss}: HP saved {plain(r[1])}, deaths avoided per 100 {plain(r[2])}, n {plain(r[-1])}"
            acts.setdefault(act, []).append((boss, hp, deaths, tip))
            if taken:
                takes.setdefault(act, []).append(int(taken.rstrip("%")))
        span = lambda t: f"{min(t)}%" if min(t) == max(t) else f"{min(t)}-{max(t)}%"  # it differs a little by boss
        return [("bosses", bosses([(f"{act}, taken {span(takes[act])}" if act in takes else act, r)
                                   for act, r in acts.items()]))] if acts else []
    if "Wins per 100" in col:
        take = "Bought" if "Bought" in col else "Taken" if "Taken" in col else ""
        data = []
        for r in rows:
            v = value(r[col["Wins per 100"]])
            if not v:
                continue
            label = plain(r[0]) if head[1] != "Act" else f"{plain(r[0])}, {plain(r[1])}"
            share = plain(r[col[take]]) if take else ""
            verb = "bought" if take == "Bought" or "bought" in share else "taken"
            share = share.replace(" bought", "")
            taken = f" {verb} {share}," if take else ""
            tip = f"{label}: {plain(r[col['Wins per 100']])} wins per 100,{taken} n {plain(r[col[count(col)]])}"
            shop = label.startswith("Shop (")  # its own baseline: keep it apart
            data.append((label, v[0], v[1], f"{share} bought" if verb == "bought" and take != "Bought" else share, tip,
                         target(r[0]), shop))
        names = {"Offered in": "Offered in", "Deck size": "Deck size", "HP": "HP", "Copies": "Copy", "Floor": "Floor",
                 "Gold on entering the shop": "Shop gold"}
        name = ("Offered as" if head[1] == "Act" else "Version") if head[0] == "Offered as" else names.get(head[0], head[0])
        suffix = "rating" if head[:2] == ["Offered as", "Act"] else slugify("by " + head[0])
        name = "Also on the screen" if name == "Also offered" else name
        return [(suffix, bars(name, data, take))] if data else []
    return []


def plus_(x: float) -> str:
    return f"{x:+.2f}"


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def index_domains(page: str) -> dict[str, list[float]]:
    """section -> every value in it, so the tier charts of one section share a scale."""
    out: dict[str, list[float]] = {}
    section = ""
    for kind, lines in blocks(page):
        if kind == "line" and lines[0].startswith("## "):
            section = lines[0][3:]
        elif kind == "table":
            head = [plain(h) for h in cells(lines[0])]
            if "Wins per 100" in head:
                for line in lines[2:]:
                    v = value(cells(line)[head.index("Wins per 100")])
                    if v:
                        out.setdefault(section, []).extend(reach([v[0]]))
    return out


def tier_chart(table: list[str], domain: list[float], href, clickable: bool) -> tuple[str, list[str]]:
    """One tier of an index page -> (chart, [markdown links to its guides])."""
    head = [plain(h) for h in cells(table[0])]
    take = "Bought" if "Bought" in head else "Taken" if "Taken" in head else ""
    n = count(head)
    data, links = [], []
    for line in table[2:]:
        r = cells(line)
        v = value(r[head.index("Wins per 100")])
        m = re.search(r"\]\(([^)]+)\)", r[0])
        if m:
            links.append(f"[{plain(r[0])}]({m[1]})")
        if v:
            share = plain(r[head.index(take)]) if take else ""
            taken = f" {take.lower()} {share}," if take else ""
            tip = f"{plain(r[0])}: {v[0].full} wins per 100,{taken} n {plain(r[head.index(n)])}"
            data.append((plain(r[0]), v[0], v[1], share, tip, href(m[1]) if m and clickable else "", False))
    return bars(head[0], data, take, domain), links


def details(table: list[str]) -> list[str]:
    return ["<details>", '<summary title="Show the table">▦ Table</summary>', "", *table, "", "</details>"]


def strip(page: str) -> str:
    """The page as the generator wrote it: undoes build() and the link to the HTML version."""
    out: list[str] = []
    lines = iter(page.split("\n"))
    for line in lines:
        if line.startswith(TWIN) or line.startswith(OPEN) or (line.startswith("![") and "](charts/" in line):
            next(lines)  # the blank line after it
        elif line == "<details>":
            next(lines), next(lines)  # summary, blank
        elif line == "</details>":
            out.pop()  # the blank line before it
        else:
            out.append(line)
    return "\n".join(out)


def build(page: str, static: bool, href, inline: bool, save) -> list[str]:
    """The page with charts in front of each table and the table collapsed. save(name, svg) -> image path."""
    out: list[str] = []
    heading = section = ""
    is_index = page.startswith(("# Card guides", "# Relic guides", "# Potion guides", "# Event guides"))
    domains = index_domains(page) if is_index else {}
    is_neow = page.startswith("# Neow guides")  # its tier lists are pictures already; it only gets the scatter
    spread = index_points(page, (lambda t: "") if static else href) if is_index or is_neow else {}
    pictured = False  # a tier-list image already draws this section's table
    used: set[str] = set()
    for kind, lines in blocks(page):
        if kind == "line":
            line = lines[0]
            if line.startswith("#"):
                pictured = False
            elif line.startswith("![") and "](../images/" in line:
                pictured = True
            if line.startswith("## "):
                section = line[3:]
            if line.startswith("#") or re.fullmatch(r"\*\*[^*]+\*\*", line):
                heading = line.strip("#* ")
            out.append(line)
            if line.startswith("## ") and section in spread:
                points, verb = spread[section]
                pic = scatter(section, points, verb, True)
                out += [pic if inline else f"![{section}]({save(slugify(section), pic)})", ""]
            continue
        if is_index and "Wins per 100" in [plain(h) for h in cells(lines[0])]:
            pic, links = tier_chart(lines, domains[section], href, not static)
            out += [pic if inline else f"![{section}, {heading}]({save(slugify(section + ' ' + heading), pic)})", ""]
            if static and links:  # a picture cannot be clicked
                out += [OPEN + ", ".join(links) + "</sub>", ""]
        elif not pictured:
            for suffix, pic in charts_for(cells(lines[0]), [cells(x) for x in lines[2:]],
                                          None if static else href):
                if suffix in used:
                    suffix += "-" + slugify(heading)
                used.add(suffix)
                out += [pic if inline else f"![{heading}]({save(suffix, pic)})", ""]
        head = [plain(h) for h in cells(lines[0])]
        shown = head[0] in ("Enemy", "Also held", "The text says") or head[1:2] == ["Drunk there"]  # (read as they are)
        out += lines if shown else details(lines)
    return out


# ---- markdown -> html (only what the guide pages use) ----

def inline_md(s: str, href) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: f'<img alt="{m[1]}" src="{m[2].replace("../", RAW, 1)}">', s)
    s = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{href(m[2])}">{m[1]}</a>', s)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)


def to_html(lines: list[str], href, title: str) -> str:
    out, i = [], 0
    while i < len(lines):
        s = lines[i]
        if s.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            head, rows = cells(lines[i]), [cells(x) for x in lines[i + 2:j]]
            out.append('<div class="scroll"><table><thead><tr>' + "".join(f"<th>{inline_md(h, href)}</th>" for h in head)
                       + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline_md(c, href)}</td>" for c in r) + "</tr>" for r in rows)
                       + "</tbody></table></div>")
            i = j
            continue
        if s.startswith("- "):
            j = i
            while j < len(lines) and lines[j].startswith("- "):
                j += 1
            out.append("<ul>" + "".join(f"<li>{inline_md(x[2:], href)}</li>" for x in lines[i:j]) + "</ul>")
            i = j
            continue
        m = re.match(r"(#+) (.*)", s)
        if m:
            out.append(f"<h{len(m[1])}>{inline_md(m[2], href)}</h{len(m[1])}>")
        elif s.startswith("<"):
            out.append(s)
        elif s.strip():
            out.append(f"<p>{inline_md(s, href)}</p>")
        i += 1
    page = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TITLE</title><style>
:root{color-scheme:light dark;--bg:#fff;--ink:#191919;--ink2:#666;--line:#e4e4e4;--link:#1b64be}
@media (prefers-color-scheme:dark){:root{--bg:#191919;--ink:#efefef;--ink2:#9c9c9c;--line:#333;--link:#6aabf1}}
body{background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif;max-width:680px;margin:0 auto;padding:20px}
a{color:var(--link)}h1{margin-bottom:4px}h2{border-bottom:1px solid var(--line);padding-bottom:4px;margin-top:36px}
svg,img{display:block;width:100%;max-width:648px;height:auto;margin:14px 0 6px}
details{margin:0 0 14px}summary{cursor:pointer;color:var(--ink2);font-size:15px;line-height:1.3;padding:4px 0;list-style:none;width:max-content;opacity:.75}summary::-webkit-details-marker{display:none}summary:hover,details[open] summary{opacity:1;color:var(--link)}
.scroll{overflow-x:auto}table{border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}
#tip{position:fixed;display:none;pointer-events:none;max-width:280px;background:var(--bg);border:1px solid var(--ink2);border-radius:6px;padding:6px 9px;font-size:13px;box-shadow:0 2px 10px #0004}
th,td{border:1px solid var(--line);padding:4px 9px;text-align:right;white-space:nowrap}
td:first-child,th:first-child{text-align:left}th{cursor:pointer}
</style></head><body>
BODY
<div id="tip"></div>
<script>
// instant tooltip on hover or tap (the built-in <title> one is slow and missing on phones)
const tip = document.getElementById('tip');
document.querySelectorAll('svg g.mark').forEach(g => {
  const t = g.querySelector('title'), text = t.textContent;
  t.remove();
  g.setAttribute('aria-label', text);
  const show = e => {
    tip.textContent = text;
    tip.style.display = 'block';
    tip.style.left = Math.min(e.clientX + 14, innerWidth - tip.offsetWidth - 6) + 'px';
    tip.style.top = Math.max(6, e.clientY - tip.offsetHeight - 10) + 'px';
  };
  g.addEventListener('pointermove', show);
  g.addEventListener('pointerdown', show);
  g.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse') tip.style.display = 'none'; });
});
document.addEventListener('pointerdown', e => { if (!e.target.closest('g.mark')) tip.style.display = 'none'; });
addEventListener('scroll', () => tip.style.display = 'none', {passive: true});
// click a column header to sort
document.querySelectorAll('th').forEach(th => th.addEventListener('click', () => {
  const body = th.closest('table').tBodies[0], i = th.cellIndex, dir = th.dataset.dir === '1' ? -1 : 1;
  th.dataset.dir = dir;
  const key = tr => tr.cells[i].textContent.replace(/[(),%+<]/g, '');
  const num = s => parseFloat(s) * (/k$/.test(s) ? 1e3 : /M$/.test(s) ? 1e6 : 1);
  [...body.rows].sort((a, b) => {
    const x = key(a), y = key(b), p = num(x), q = num(y);
    return dir * (isNaN(p) || isNaN(q) ? x.localeCompare(y) : p - q);
  }).forEach(r => body.appendChild(r));
}));
</script></body></html>
"""
    return page.replace("TITLE", html.escape(title)).replace("BODY", "\n".join(out))


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def studies(repo: Path) -> list[str]:
    """The front page's line on the ad-hoc studies, naming every one listed in studies/README.md."""
    index = repo / "studies" / "README.md"
    if not index.exists():
        return []
    found = re.findall(r"^- \*\*\[([^\]]+)\]\(([^)]+)\.md\)\*\*", index.read_text(encoding="utf-8"), re.M)
    return ["- **[Ad-hoc studies](studies/README.html)**: one-off questions. "
            + " · ".join(f"[{title}](studies/{stem}.html)" for title, stem in found)]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("repo")
    ap.add_argument("out", nargs="?", help="preview folder; without it the clone itself is rewritten")
    ap.add_argument("--pages", nargs="*", help="e.g. cards/offering relics/README; default: every guide page")
    ap.add_argument("--pages-url", help="where GitHub Pages serves docs/")
    a = ap.parse_args()
    repo = Path(a.repo)
    md_root, site = (Path(a.out) / "md", Path(a.out) / "site") if a.out else (repo, repo / "docs")
    every = [f"{d}/{p.stem}" for d in FOLDERS for p in sorted((repo / d).glob("*.md"))]
    pages = a.pages or every
    built = set(pages)
    if not a.out:
        assert not a.pages, "rewriting the clone does every page; give an out folder to preview some"
        for d in (*(repo / f / "charts" for f in FOLDERS), *(site / f for f in FOLDERS)):  # not docs/studies
            shutil.rmtree(d, ignore_errors=True)  # all of it is made here
    for name in pages:
        folder, stem = name.split("/")
        text = strip((repo / f"{name}.md").read_text(encoding="utf-8"))

        def href(target: str, folder=folder) -> str:
            """A page we built too -> its html; anything else -> the file on GitHub."""
            parts: list[str] = []
            for p in f"{folder}/{target}".split("/"):
                parts.pop() if p == ".." else parts.append(p)
            full = "/".join(parts)
            if full.endswith(".md") and full[:-3] in built:
                return target[:-3] + ".html"
            return REPO + full

        def save(suffix: str, pic: str, folder=folder, stem=stem) -> str:
            write(md_root / folder / "charts" / f"{stem}-{suffix}.svg", pic)
            return f"charts/{stem}-{suffix}.svg"

        md = build(text, True, lambda t: t, False, save)
        assert strip("\n".join(md)) == text, f"{name}: a rerun would not get the page back"
        if a.pages_url:
            at = next(i for i, line in enumerate(md) if i and line.strip()) + 2  # after the nav line
            md[at:at] = [f"{TWIN}{a.pages_url.rstrip('/')}/{name}.html)** · hover for exact numbers, sortable tables", ""]
            assert strip("\n".join(md)) == text, f"{name}: a rerun would not get the page back"
        write(md_root / f"{name}.md", "\n".join(md))
        page = build(text, False, href, True, save)
        write(site / f"{name}.html", to_html(page, href, text.split("\n")[0].lstrip("# ")))
    if not a.out:
        write(site / ".nojekyll", "")
        potions = (["- **[Potion guides](potions/README.html)**: one page per potion, with when it is bought and drunk."]
                   if len(list((repo / "potions").glob("*.md"))) > 1 else [])
        neow = (["- **[Neow guides](neow/README.html)**: what to take at the start of the run, and how that changes with the Act 1 boss."]
                if (repo / "neow").is_dir() else [])
        events = (["- **[Event guides](events/README.html)**: how good each ? room event is to run into, and what each button does."]
                  if (repo / "events").is_dir() else [])
        enemies = (["- **[Enemy guides](enemies/README.html)**: how deadly each fight is, and what goes with doing well against it."]
                   if (repo / "enemies").is_dir() else [])
        why = (["- **[Why did the AI play that?](why/index.html)** (experimental): trying to read the reason behind a single move."]
               if (site / "why" / "index.html").exists() else [])
        start = ["# Slay the Spire: A20 Ironclad guides", "",
                 "For **Ascension 20 Ironclad, through the Heart**, counted from 5,000,000 games published by "
                 "[StS-Apotheosis](https://sts-apotheosis.github.io/).", "",
                 "**These are an AI's results, not a human's.** The AI wins 93.7% of these runs, so \"good\" here means good "
                 "for how it plays.", "",
                 f"- **[Tier lists]({REPO}tier-lists/README.md)**: cards, upgrades, relics, potions and shops at a glance, by act.",
                 "- **[Card guides](cards/README.html)**: one page per card, with when to take it and what it works with.",
                 "- **[Relic guides](relics/README.html)**: one page per relic, with when it is worth most and what it works with.",
                 *potions, *neow, *events, *enemies,
                 *studies(repo), *why, "",
                 f"[How the numbers are made]({REPO}METHOD.md) · [Everything on GitHub]({REPO}README.md)"]
        write(site / "index.html", to_html(start, lambda t: t, "A20 Ironclad guides"))
    print(f"{len(pages)} pages -> {md_root} and {site}")


if __name__ == "__main__":
    main()
