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

W = 520
REPO = "https://github.com/lock8586/sts-a20-ironclad-tier-lists/blob/main/"
TWIN = "**[Interactive version of this page]("
# blue / red diverging pair on a neutral surface
CSS = """.viz{--bg:#ffffff;--ink:#191919;--ink2:#666666;--grid:#e4e4e4;--pos:#257de0;--neg:#ec4647;--ref:#9a9a9a}
@media (prefers-color-scheme:dark){.viz{--bg:#191919;--ink:#efefef;--ink2:#9c9c9c;--grid:#333333;--pos:#338ced;--neg:#eb6263;--ref:#777777}}
.viz text{font:13px system-ui,-apple-system,Segoe UI,sans-serif;fill:var(--ink)}
.viz .dim{fill:var(--ink2)}.viz .small{font-size:11px}
.viz .bg{fill:var(--bg)}.viz .grid{stroke:var(--grid);stroke-width:1}.viz .zero{stroke:var(--ref);stroke-width:1}
.viz .pos{fill:var(--pos)}.viz .neg{fill:var(--neg)}.viz .unsure{opacity:.32}
.viz .lpos{stroke:var(--pos);stroke-width:2}.viz .lneg{stroke:var(--neg);stroke-width:2}
.viz .without{fill:var(--bg);stroke:var(--ref);stroke-width:2}.viz .expect{stroke:var(--ink2);stroke-width:2}
.viz .ring{stroke:var(--bg);stroke-width:2}
.viz .hit{fill:transparent}.viz g.mark:hover .hit{fill:var(--grid);opacity:.45}"""


# ---- reading the pages ----

def plain(cell: str) -> str:
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cell).replace("**", "").strip()


class Num(float):
    """A number that remembers how the table wrote it."""
    text = ""


def value(cell: str):
    """'+1.11' -> (1.11, sure); '(-0.02)' -> (-0.02, unsure); '–' -> None."""
    s = plain(cell)
    m = re.fullmatch(r"\(?([+-]?\d+(?:\.\d+)?)\)?", s)
    if not m:
        return None
    v = Num(m[1])
    v.text = s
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

def esc(s: str) -> str:
    return html.escape(s, quote=True)


def scale(values: list[float], x0: float, x1: float):
    lo, hi = min(0.0, *values), max(0.0, *values)
    if hi == lo:
        hi = 1.0
    return lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)


def svg(height: int, body: list[str], title: str, width: int = W) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="viz" viewBox="0 0 {width} {height}" width="{width}" '
            f'role="img" aria-label="{esc(title)}"><style>{CSS}</style><rect class="bg" width="{width}" height="{height}" rx="8"/>'
            + "".join(body) + "</svg>")


def bars(title: str, rows: list[tuple], note_head: str = "") -> str:
    """rows: (label, value, sure, note, tooltip). Horizontal bars from zero."""
    top, step = 46, 28
    x = scale([r[1] for r in rows], 205, W - 125)
    z = x(0)
    body = [f'<text x="14" y="22" font-weight="600">{esc(title)}</text>']
    if note_head:
        body.append(f'<text class="dim small" x="{W - 14}" y="38" text-anchor="end">{esc(note_head)}</text>')
    body.append(f'<line class="zero" x1="{z:.1f}" x2="{z:.1f}" y1="{top - 4}" y2="{top + step * len(rows)}"/>')
    for i, (label, v, sure, note, tip) in enumerate(rows):
        y = top + i * step
        end = x(v)
        w, r = abs(end - z), min(4, abs(end - z))
        d = 1 if end >= z else -1
        cls = ("pos" if v >= 0 else "neg") + ("" if sure else " unsure")
        bar = (f'M{z:.1f},{y + 6}h{d * (w - r):.1f}q{d * r:.1f},0 {d * r:.1f},{r:.1f}v{16 - 2 * r:.1f}'
               f'q0,{r:.1f} {-d * r:.1f},{r:.1f}h{-d * (w - r):.1f}z')
        text = v.text
        tx = min(end, z) - 6 if d < 0 else end + 6
        anchor = "end" if d < 0 else "start"
        body.append(f'<g class="mark"><title>{esc(tip)}</title><rect class="hit" x="4" y="{y}" width="{W - 8}" height="{step}"/>'
                    f'<text x="14" y="{y + 19}">{esc(label)}</text><path class="{cls}" d="{bar}"/>'
                    f'<text class="{"" if sure else "dim"}" x="{tx:.1f}" y="{y + 19}" text-anchor="{anchor}">{text}</text>'
                    f'<text class="dim" x="{W - 14}" y="{y + 19}" text-anchor="end">{esc(note)}</text></g>')
    return svg(top + step * len(rows) + 12, body, title)


def dumbbell(title: str, rows: list[tuple]) -> str:
    """rows: (label, without, expected, with, tooltip). One line per held card / relic."""
    top, step = 66, 28
    x = scale([v for r in rows for v in r[1:4]], 180, W - 70)
    z = x(0)
    body = [f'<text x="14" y="22" font-weight="600">{esc(title)}</text>',
            '<circle class="without" cx="20" cy="40" r="5"/><text class="dim small" x="30" y="44">without it</text>',
            '<line class="expect" x1="108" x2="108" y1="33" y2="47"/><text class="dim small" x="116" y="44">expected with it</text>',
            '<circle class="pos" cx="232" cy="40" r="6"/><circle class="neg" cx="246" cy="40" r="6"/>'
            '<text class="dim small" x="256" y="44">actual with it (blue: above expected, red: below)</text>',
            f'<line class="zero" x1="{z:.1f}" x2="{z:.1f}" y1="{top - 4}" y2="{top + step * len(rows)}"/>',
            f'<text class="dim small" x="{z:.1f}" y="{top + step * len(rows) + 14}" text-anchor="middle">0</text>']
    for i, (label, without, expected, with_, tip) in enumerate(rows):
        y = top + i * step
        k = "pos" if with_ >= expected else "neg"
        body.append(f'<g class="mark"><title>{esc(tip)}</title><rect class="hit" x="4" y="{y}" width="{W - 8}" height="{step}"/>'
                    f'<text x="14" y="{y + 19}">{esc(label)}</text>'
                    f'<line class="l{k}" x1="{x(expected):.1f}" x2="{x(with_):.1f}" y1="{y + 14}" y2="{y + 14}"/>'
                    f'<circle class="without" cx="{x(without):.1f}" cy="{y + 14}" r="5"/>'
                    f'<line class="expect" x1="{x(expected):.1f}" x2="{x(expected):.1f}" y1="{y + 7}" y2="{y + 21}"/>'
                    f'<circle class="{k} ring" cx="{x(with_):.1f}" cy="{y + 14}" r="6"/>'
                    f'<text x="{W - 14}" y="{y + 19}" text-anchor="end">{with_:+.2f}</text></g>')
    return svg(top + step * len(rows) + 22, body, title)


def scatter(title: str, points: list[tuple], verb: str, labelled: bool) -> str:
    """points: (name, take %, value, sure, n, href)."""
    height, x0, x1, y0, y1 = 420, 52, W - 20, 376, 48
    lo = min(0.0, *(p[2] for p in points))
    hi = max(0.0, *(p[2] for p in points))
    pad = (hi - lo) * .06
    lo, hi = lo - pad, hi + pad
    X = lambda t: x0 + t / 100 * (x1 - x0)
    Y = lambda v: y0 - (v - lo) / (hi - lo) * (y0 - y1)
    body = [f'<text x="14" y="22" font-weight="600">{esc(title)}</text>',
            f'<text class="dim small" x="14" y="40">up: extra wins per 100 · right: how often the AI {verb.lower()} it</text>']
    for t in (0, 25, 50, 75, 100):
        body.append(f'<line class="grid" x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{y1}" y2="{y0}"/>'
                    f'<text class="dim small" x="{X(t):.1f}" y="{y0 + 18}" text-anchor="middle">{t}%</text>')
    span = hi - lo
    step = next(s for s in (.1, .25, .5, 1, 2, 5, 10) if span / s <= 7)
    for k in range(int(lo // step), int(hi // step) + 1):
        v = k * step
        if lo <= v <= hi:
            body.append(f'<line class="{"zero" if not k else "grid"}" x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}"/>'
                        f'<text class="dim small" x="{x0 - 8}" y="{Y(v) + 4:.1f}" text-anchor="end">{v:+g}</text>')
    named = set()
    if labelled:  # a static picture cannot be hovered: name the extremes
        by = sorted(points, key=lambda p: p[2])
        named = {p[0] for p in by[-5:] + by[:3]}
    placed: list[float] = []
    for name, take, v, sure, n, href in sorted(points, key=lambda p: -p[2]):
        cls = ("pos" if v >= 0 else "neg") + ("" if sure else " unsure")
        dot = (f'<g class="mark"><title>{esc(name)}: {v:+.2f} wins per 100, {verb.lower()} {take:.0f}%, n {esc(n)}</title>'
               f'<circle class="hit" cx="{X(take):.1f}" cy="{Y(v):.1f}" r="11"/>'
               f'<circle class="{cls} ring" cx="{X(take):.1f}" cy="{Y(v):.1f}" r="5.5"/></g>')
        body.append(f'<a href="{esc(href)}">{dot}</a>' if href else dot)
        if name in named:
            ty = Y(v) + 4
            while any(abs(ty - p) < 12 for p in placed):
                ty += 12
            placed.append(ty)
            left = take > 70
            body.append(f'<text class="small" x="{X(take) + (-9 if left else 9):.1f}" y="{ty:.1f}" '
                        f'text-anchor="{"end" if left else "start"}">{esc(name)}</text>')
    return svg(height, body, title)


# ---- which chart a table gets ----

def charts_for(head: list[str], rows: list[list[str]], context: str) -> list[tuple[str, str]]:
    """-> [(file suffix, svg)] for one table of an item page; [] leaves it as a table only."""
    head = [plain(h) for h in head]
    col = {h: i for i, h in enumerate(head)}
    if "Value with it" in col:
        out = []
        for r in rows:
            v = [value(r[col[k]]) for k in ("Value without it", "Expected", "Value with it")]
            if all(v):
                label = plain(r[0])
                tip = (f"{label}: {v[2][0]:+.2f} with it, {v[0][0]:+.2f} without, {v[1][0]:+.2f} expected "
                       f"(n with it {plain(r[col['n with it']])})")
                out.append((label, v[0][0], v[1][0], v[2][0], tip))
        title = context if head[0] == "Already held" else "Cards: value once this relic is held"
        return [(slugify(title), dumbbell(title, out))] if out else []
    if head[0] == "Boss":
        out = []
        for key, title in (("HP saved", "HP saved in the boss fight"), ("Deaths avoided per 100", "Deaths avoided per 100 boss fights")):
            data = []
            for r in rows:
                v = value(r[col[key]])
                if v:
                    label = plain(r[0]).replace("Act ", "A")
                    data.append((label, v[0], v[1], f"taken {plain(r[col['Taken']])}",
                                 f"{plain(r[0])}: {r[col[key]]} {key.lower()}, n {plain(r[col['n offered']])}"))
            if data:
                out.append((slugify(title), bars(title, data)))
        return out
    if "Wins per 100" in col:
        take = "Bought" if "Bought" in col else "Taken"
        data = []
        for r in rows:
            v = value(r[col["Wins per 100"]])
            if not v:
                continue
            label = plain(r[0]) if head[1] != "Act" else f"{plain(r[0])}, {plain(r[1])}"
            share = plain(r[col[take]]).replace(" bought", "")
            verb = "bought" if take == "Bought" or "bought" in r[col[take]] else "taken"
            data.append((label, v[0], v[1], f"{verb} {share}",
                         f"{label}: {plain(r[col['Wins per 100']])} wins per 100, {verb} {share}, n {plain(r[col['n offered']])}"))
        names = {"Offered in": "By act", "Deck size": "By deck size", "HP": "By HP", "Copies": "By copies held",
                 "Floor": "By floor", "Gold on entering the shop": "By gold on entering the shop"}
        if head[0] == "Offered as":
            title = "Rating by source and act" if head[1] == "Act" else "Plain or upgraded"
        else:
            title = names.get(head[0], head[0])
        return [(slugify(title), bars(title + " (wins per 100)", data))] if data else []
    return []


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def index_points(text: str, href) -> tuple[list[tuple], str]:
    """The first list of an index page (card rewards, or boss relics etc.) -> {section: points}."""
    groups: dict[str, list] = {}
    section = None
    for kind, lines in blocks(text):
        if kind == "line" and lines[0].startswith("## "):
            section = lines[0][3:]
        elif kind == "table":
            head = [plain(h) for h in cells(lines[0])]
            take = next((h for h in ("Taken", "Bought") if h in head), None)
            if not take or "Wins per 100" not in head:
                continue
            for line in lines[2:]:
                r = cells(line)
                v, t = value(r[head.index("Wins per 100")]), plain(r[head.index(take)]).rstrip("%")
                m = re.search(r"\]\(([^)]+)\)", r[0])
                if v:
                    groups.setdefault(section, []).append(
                        (plain(r[0]), float(t), v[0], v[1], plain(r[head.index("n offered")]), href(m[1]) if m else "", take))
    return groups


def details(table: list[str], label: str) -> list[str]:
    return ["<details>", f"<summary>{label} ({len(table) - 2} row{'s' if len(table) > 3 else ''})</summary>", "", *table, "", "</details>"]


def strip(text: str) -> str:
    """The page as the generator wrote it: undoes build() and the link to the HTML version."""
    out: list[str] = []
    lines = iter(text.split("\n"))
    for line in lines:
        if line.startswith(TWIN) or (line.startswith("![") and "](charts/" in line):
            next(lines)  # the blank line after it
        elif line == "<details>":
            next(lines), next(lines)  # summary, blank
        elif line == "</details>":
            out.pop()  # the blank line before it
        else:
            out.append(line)
    return "\n".join(out)


def build(text: str, static: bool, href, inline: bool, save) -> list[str]:
    """The page with charts in front of each table and the table collapsed. save(name, svg) -> image path."""
    out: list[str] = []
    heading = ""
    is_index = text.startswith("# Card guides") or text.startswith("# Relic guides")
    points = index_points(text, href) if is_index else {}
    for kind, lines in blocks(text):
        if kind == "line":
            line = lines[0]
            if line.startswith("#") or re.fullmatch(r"\*\*[^*]+\*\*", line):
                heading = line.strip("#* ")
            out.append(line)
            if is_index and line.startswith("## ") and line[3:] in points:
                pts = points[line[3:]]
                pic = scatter(line[3:], [p[:6] for p in pts], pts[0][6], static)
                out += [pic if inline else f"![{line[3:]}]({save(slugify(line[3:]), pic)})", ""]
            continue
        head, rows = cells(lines[0]), [cells(x) for x in lines[2:]]
        if is_index:
            out += details(lines, "Table")
            continue
        for suffix, pic in charts_for(head, rows, f"{heading}: what you already hold"):
            out += [pic if inline else f"![{heading}]({save(suffix, pic)})", ""]
        out += details(lines, "Raw data")
    return out


# ---- markdown -> html (only what the guide pages use) ----

def inline_md(s: str, href) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img alt="\1" src="\2">', s)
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
svg,img{display:block;width:100%;max-width:600px;height:auto;margin:14px 0 6px}
details{margin:0 0 14px}summary{cursor:pointer;color:var(--ink2);font-size:14px;padding:6px 0}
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
  const key = tr => tr.cells[i].textContent.replace(/[(),%+]/g, '');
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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("repo")
    ap.add_argument("out", nargs="?", help="preview folder; without it the clone itself is rewritten")
    ap.add_argument("--pages", nargs="*", help="e.g. cards/offering relics/README; default: every guide page")
    ap.add_argument("--pages-url", help="where GitHub Pages serves docs/")
    a = ap.parse_args()
    repo = Path(a.repo)
    md_root, site = (Path(a.out) / "md", Path(a.out) / "site") if a.out else (repo, repo / "docs")
    every = [f"{d}/{p.stem}" for d in ("cards", "relics") for p in sorted((repo / d).glob("*.md"))]
    pages = a.pages or every
    built = set(pages)
    if not a.out:
        assert not a.pages, "rewriting the clone does every page; give an out folder to preview some"
        for d in (repo / "cards" / "charts", repo / "relics" / "charts", site):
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
        start = ["# A20 Ironclad guides", "", "- [Card guides](cards/README.html)", "- [Relic guides](relics/README.html)",
                 f"- [Tier lists and method]({REPO}README.md)"]
        write(site / "index.html", to_html(start, lambda t: t, "A20 Ironclad guides"))
    print(f"{len(pages)} pages -> {md_root} and {site}")


if __name__ == "__main__":
    main()
