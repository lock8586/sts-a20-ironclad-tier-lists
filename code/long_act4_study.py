"""Ad-hoc study (STS-85): which card / relic pairs go with long Act 4 fights, in turns.

    # 1. count every pair, part by part (where the index is; needs duckdb + numpy, ~1 GB)
    OPENBLAS_NUM_THREADS=2 python long_act4_study.py rows --index index --out long_act4.npz

    # 2. the page, into a clone of the public repo (numpy; does not commit or push)
    python long_act4_study.py build <clone> --sums long_act4.npz

A run's cards and relics are the ones held on entering Act 4 (floor 53). Upgraded and plain copies are one card, and
holding two copies counts the same as one. For every pair of items the sums are kept as matrices X' diag(v) X, where X is
runs x items; "A without B" and "neither" then follow by subtraction.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ENTRY = 53  # first floor of Act 4
HERE = Path(__file__).resolve().parent
LONG = 19   # both fights together, in turns: the longest tenth of the wins (see `dist`)
KEYS_WIN = ("n", "total", "total2", "spear", "heart", "heart2", "long")
KEYS_LOST = ("n", "heart_n", "heart", "heart2")
NAME = "long-act4-fights"
TITLE = "Which combos make the Act 4 fights long?"
SUMMARY = "which card and relic pairs go with the most turns against Spire Shield and Spear and the Heart."
BLURB = f"- **[{TITLE}]({NAME}.md)**: {SUMMARY}"
MIN_RUNS = 5000   # wins needed with both, and with each half without the other
BEATS = 1.0       # a "longest" pair must average this many turns more than either half alone


def rows(a) -> None:
    import duckdb
    import numpy as np

    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    parts = sorted(x.stem for x in Path(a.index, "games").glob("p*.parquet"))
    read = lambda t, p: f"read_parquet('{a.index}/{t}/{p}.parquet')"
    base = r"regexp_replace(card, '\+[0-9]*$', '')"

    def held(p: str):
        return con.execute(f"""
            SELECT gid, 'c:' || {base} AS item FROM {read('deck_changes', p)} WHERE floor <= {ENTRY}
                GROUP BY 1, 2 HAVING sum(delta) > 0
            UNION ALL
            SELECT DISTINCT gid, 'r:' || relic FROM {read('relics', p)} WHERE first_floor <= {ENTRY} AND last_floor >= {ENTRY}
        """).fetchnumpy()

    names = sorted({x for p in parts[::25] for x in held(p)["item"]})
    index = {x: i for i, x in enumerate(names)}
    M = len(names) + 40  # room for items too rare to be in the sampled parts
    win = np.zeros((2, len(KEYS_WIN), M, M))
    lost = np.zeros((2, len(KEYS_LOST), M, M))
    half_totals = np.zeros((2, 2))
    dist = np.zeros((2, 3, 64))  # [won, lost] x [spear, heart, total] x turns: how many fights
    for k, p in enumerate(parts):
        f = con.execute(f"""SELECT f.gid, g.heart_killed AS won,
                max(turns) FILTER (encounter = 'Shield and Spear') AS spear,
                max(turns) FILTER (encounter = 'The Heart') AS heart
            FROM {read('fights', p)} f JOIN {read('games', p)} g USING (gid) WHERE f.act = 4
            GROUP BY 1, 2 ORDER BY 1""").fetchnumpy()
        gid = np.asarray(f["gid"])
        won = np.asarray(f["won"], bool)
        spear = np.ma.filled(f["spear"], 0).astype(np.float64)
        heart = np.ma.filled(f["heart"], 0).astype(np.float64)  # 0 = never got there
        h = held(p)
        for x in set(h["item"]) - index.keys():
            index[x] = len(names)
            names.append(x)
        assert len(names) <= M
        hg = np.asarray(h["gid"])
        col = np.array([index[x] for x in h["item"]], np.int64)
        i = np.searchsorted(gid, hg)
        ok = (i < len(gid)) & (gid[np.minimum(i, len(gid) - 1)] == hg)
        X = np.zeros((len(gid), M), np.float32)
        X[i[ok], col[ok]] = 1
        half = k % 2

        def gram(mask, v):
            A = X[mask]
            return A.T @ A if v is None else (A * v[mask, None].astype(np.float32)).T @ A

        total = spear + heart
        half_totals[half] += won.sum(), total[won].sum()
        for j, v in enumerate((None, total, total ** 2, spear, heart, heart ** 2, (total >= LONG).astype(float))):
            win[half, j] += gram(won, v)
        at_heart = (heart > 0).astype(float)
        for j, v in enumerate((None, at_heart, heart, heart ** 2)):
            lost[half, j] += gram(~won, v)
        for w, mask in enumerate((won, ~won)):
            for j, v in enumerate((spear, heart, total)):
                m = mask & ((heart > 0) if j else True)
                dist[w, j] += np.bincount(np.minimum(v[m].astype(int), 63), minlength=64)
        if k % 25 == 0:
            print(p, int(dist[0, 0].sum()), flush=True)
    n = len(names)
    np.savez_compressed(a.out, names=np.array(names), win=win[:, :, :n, :n], lost=lost[:, :, :n, :n], dist=dist,
                        half_totals=half_totals,
                        parts=len(parts))
    print("done", n, "items")


# ---- numbers ----

class Sums:
    def __init__(self, path: str):
        import numpy as np

        z = np.load(path)
        self.names = [str(x) for x in z["names"]]
        self.halves = z["win"]                      # [half, key, item, item]
        self.half_totals = z["half_totals"]         # [half] (wins, their turns)
        self.win = dict(zip(KEYS_WIN, z["win"].sum(0)))
        self.lost = dict(zip(KEYS_LOST, z["lost"].sum(0)))
        self.dist = z["dist"]                       # [won/lost, spear/heart/total, turns]
        t = np.arange(64)
        self.wins = float(self.dist[0, 0].sum())
        self.all = {k: float((self.dist[0, j] * t ** e).sum()) for k, j, e in
                    (("total", 2, 1), ("total2", 2, 2), ("spear", 0, 1), ("heart", 1, 1))}
        self.all["long"] = float(self.dist[0, 2][LONG:].sum())
        self.lost_runs = float(self.dist[1, 0].sum())
        self.index = {x: i for i, x in enumerate(self.names)}

    def one(self, key: str, i: int) -> float:
        return float(self.win[key][i, i])

    def cell(self, key: str, i: int, j: int, which: str) -> tuple[float, float]:
        """(sum, wins) of the runs with both / only i / only j / neither."""
        n, v = self.win["n"], self.win[key]
        both = float(v[i, j]), float(n[i, j])
        a = float(v[i, i]) - both[0], float(n[i, i]) - both[1]
        b = float(v[j, j]) - both[0], float(n[j, j]) - both[1]
        if which == "both":
            return both
        if which == "a":
            return a
        if which == "b":
            return b
        total = self.wins if key == "n" else self.all[key]
        return total - both[0] - a[0] - b[0], self.wins - both[1] - a[1] - b[1]

    def turns(self, i: int, j: int, which: str) -> tuple[float, float]:
        """Mean turns of both fights together, and its standard error."""
        s, n = self.cell("total", i, j, which)
        s2 = self.cell("total2", i, j, which)[0]
        m = s / n
        return m, (max(s2 / n - m * m, 0) / n) ** .5

    def pair(self, i: int, j: int) -> dict:
        r = {w: self.turns(i, j, w) for w in ("both", "a", "b", "none")}
        n = float(self.win["n"][i, j])
        lost = float(self.lost["n"][i, j])
        at_heart = float(self.lost["heart_n"][i, j])
        r.update(i=i, j=j, n=n, spear=float(self.win["spear"][i, j]) / n, heart=float(self.win["heart"][i, j]) / n,
                 long=float(self.win["long"][i, j]) / n, died=lost / (n + lost),
                 lost_heart=float(self.lost["heart"][i, j]) / at_heart if at_heart else None,
                 more=r["both"][0] - r["a"][0] - r["b"][0] + r["none"][0],
                 more_se=sum(r[w][1] ** 2 for w in ("both", "a", "b", "none")) ** .5)
        return r

    def more_in_half(self, h: int, i: int, j: int) -> float:
        """`more` from one half of the games."""
        k = dict(zip(KEYS_WIN, self.halves[h]))
        n, v = k["n"], k["total"]
        wins, total = self.half_totals[h]
        both = v[i, j], n[i, j]
        a, b = ((v[x, x] - both[0], n[x, x] - both[1]) for x in (i, j))
        none = total - both[0] - a[0] - b[0], wins - both[1] - a[1] - b[1]
        return float(both[0] / both[1] - a[0] / a[1] - b[0] / b[1] + none[0] / none[1])

    def pairs(self) -> list[dict]:
        import numpy as np

        n = self.win["n"]
        alone = np.diag(n)[:, None] - n  # row item without the column item
        ok = np.triu((n >= MIN_RUNS) & (alone >= MIN_RUNS) & (alone.T >= MIN_RUNS), 1)
        return [self.pair(int(i), int(j)) for i, j in zip(*np.nonzero(ok))]


# ---- page ----

def study(S: Sums, clone: Path, save) -> list[str]:
    import charts
    from guidelib import num, slug, table

    kind = lambda i: S.names[i][0]  # "c" or "r"
    item = lambda i: S.names[i][2:]

    def link(i: int) -> str:
        folder = "cards" if kind(i) == "c" else "relics"
        f = clone / folder / f"{slug(item(i))}.md"
        return f"[{item(i)}](../{folder}/{f.name})" if f.exists() else item(i)

    def order(p: dict) -> dict:
        """Cards before relics, then by name; Velvet Choker first."""
        rank = lambda i: (item(i) != "Velvet Choker", kind(i), item(i))
        if rank(p["j"]) < rank(p["i"]):
            p = dict(p, i=p["j"], j=p["i"], a=p["b"], b=p["a"])
        return p

    label = lambda p: f"{item(p['i'])} + {item(p['j'])}"
    linked = lambda p: f"{link(p['i'])} + {link(p['j'])}"
    pairs = [order(p) for p in S.pairs()]
    mean = S.all["total"] / S.wins
    died = S.lost_runs / (S.lost_runs + S.wins)
    choker = S.index["r:Velvet Choker"]
    has_choker = lambda p: choker in (p["i"], p["j"])
    longer = [p for p in pairs if p["both"][0] - max(p["a"][0], p["b"][0]) >= BEATS]
    longest = lambda f: sorted((p for p in longer if f(p)), key=lambda p: -p["both"][0])[:6]
    groups = [("Two cards", longest(lambda p: kind(p["i"]) == kind(p["j"]) == "c")),
              ("Velvet Choker and one more card or relic", longest(has_choker)),
              ("Other pairs with a relic", longest(lambda p: not has_choker(p) and "r" in (kind(p["i"]), kind(p["j"]))))]
    more = sorted((p for p in pairs if p["both"][0] >= mean + BEATS), key=lambda p: -p["more"])[:10]
    for p in more:  # the gain must show in both halves of the games
        assert min(S.more_in_half(h, p["i"], p["j"]) for h in (0, 1)) > 0, label(p)

    def number(x: float, se: float, text: str) -> "charts.Num":
        v = charts.Num(x)
        v.text, v.err = text, 2 * se
        v.full = f"{text} ±{2 * se:.1f}"
        return v

    def tip(p: dict) -> str:
        return (f"{label(p)}: {p['both'][0]:.1f} turns with both, {item(p['i'])} without {item(p['j'])} {p['a'][0]:.1f}, "
                f"{item(p['j'])} without {item(p['i'])} {p['b'][0]:.1f}, neither {p['none'][0]:.1f}. {num(p['n'])} wins.")

    bar_rows = []
    for g, (_, found) in enumerate(groups):
        for k, p in enumerate(found):
            bar_rows.append((label(p), number(*p["both"], f"{p['both'][0]:.1f}"), True,
                             f"{p['a'][0]:.1f} · {p['b'][0]:.1f}", tip(p), "", g > 0 and k == 0))
    more_rows = [(label(p), number(p["more"], p["more_se"], f"+{p['more']:.1f}"), True, f"{p['both'][0]:.1f}", tip(p), "", False)
                 for p in more]

    def full(found: list[dict]) -> list[str]:
        head = ["Pair", "Turns, both", "First without second", "Second without first", "Neither", "More than adding up",
                "Shield and Spear", "Heart", f"{LONG}+ turns", "Lost in Act 4", "Heart turns when lost", "Wins with both"]
        body = [[linked(p), f"{p['both'][0]:.1f} ±{2 * p['both'][1]:.1f}", f"{p['a'][0]:.1f}", f"{p['b'][0]:.1f}",
                 f"{p['none'][0]:.1f}", f"{p['more']:+.1f} ±{2 * p['more_se']:.1f}", f"{p['spear']:.1f}",
                 f"{p['heart']:.1f}", f"{100 * p['long']:.0f}%", f"{100 * p['died']:.1f}%",
                 "–" if p["lost_heart"] is None else f"{p['lost_heart']:.1f}", num(p["n"])] for p in found]
        return charts.details(table(head, body).split("\n"))

    # single items: turns with minus without
    singles = []
    for i in range(len(S.names)):
        n, s = S.one("n", i), S.one("total", i)
        if n >= MIN_RUNS and S.wins - n >= MIN_RUNS:
            singles.append((s / n - (S.all["total"] - s) / (S.wins - n), i, s / n, n))
    singles.sort(reverse=True)

    def quant(w: int, j: int, q: float) -> int:
        d, run = S.dist[w, j], 0.0
        for t, x in enumerate(d):
            run += x
            if run >= q * d.sum():
                return t

    def avg(w: int, j: int) -> float:
        return sum(t * x for t, x in enumerate(S.dist[w, j])) / S.dist[w, j].sum()

    fight_rows = [[n, f"{avg(0, j):.1f}", str(quant(0, j, .5)), f"{quant(0, j, .9)}", f"{avg(1, j):.1f}"]
                  for j, n in enumerate(("Spire Shield and Spear", "Corrupt Heart", "Both together"))]
    share_long = S.all["long"] / S.wins
    listed = [p for _, found in groups for p in found]
    worst = max(listed, key=lambda p: p["died"])
    top_card = groups[0][1][0]

    lines = [f"# {TITLE}", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             f"Which two cards, two relics, or card and relic go with the longest Act 4 fights, counted in turns? From "
             f"{num(S.wins + S.lost_runs)} games of the Apotheosis AI that reached Spire Shield and Spear. This is what goes "
             "together, not proof that the pair is the cause.", "",
             "## The short answer", "",
             f"- **[{item(choker)}](../relics/velvet-choker.md) is the big one.** Runs holding it take "
             f"{S.one('total', choker) / S.one('n', choker) - (S.all['total'] - S.one('total', choker)) / (S.wins - S.one('n', choker)):+.1f} "
             "turns across the two fights (it allows only 6 cards a turn). The longest pairs with a relic nearly all include it.",
             f"- **Longest two cards:** " + ", ".join(f"{linked(p)} ({p['both'][0]:.1f} turns)" for p in groups[0][1][:3]) + ".",
             f"- **Most more than the sum of its parts:** " + ", ".join(
                 f"{linked(p)} ({p['more']:+.1f})" for p in more[:3]) + ".",
             f"- An average win takes {mean:.1f} turns over both fights. **Long** here means {LONG} or more, about the longest "
             f"{100 * share_long:.0f}% of wins.", "",
             "## The longest pairs", "",
             f"Turns in both fights together, in runs that beat the Heart. The column on the right is each half without the "
             f"other: a pair is listed only if it takes at least {BEATS:.0f} turn longer than both. Top six of two cards, then "
             f"of pairs with {item(choker)}, then of other pairs with a relic.", "",
             f"![Longest pairs]({save('longest', charts.bars('Pair', bar_rows, 'Each alone', what='Turns with both'))})", "",
             *full(listed), "",
             "## Pairs that add more than their parts", "",
             "If one card adds 2 turns and another adds 1, you would expect 3 together. These add more than that: the number "
             f"is the extra. Only pairs that are long overall ({mean + BEATS:.1f}+ turns) are listed.", "",
             f"![Pairs that add more than their parts]({save('more', charts.bars('Pair', more_rows, 'Turns, both', what='Turns beyond the sum'))})", "",
             *full(more), "",
             "## Long does not mean losing", "",
             f"- Runs that die in Act 4 have *shorter* Heart fights ({avg(1, 1):.1f} turns against {avg(0, 1):.1f} in wins), "
             "because dying cuts the fight off. That is why the lists above count wins only.",
             f"- {100 * died:.1f}% of all runs that reach these fights lose one. Among the pairs under *The longest pairs* it is "
             f"{100 * min(p['died'] for p in listed):.1f}% to {100 * worst['died']:.1f}% (highest: {linked(worst)}). The tables "
             "show it for every pair.", "",
             "## The turns, and the single cards and relics", "",
             table(["Fight", "Average, wins", "Half of wins take at most", "9 in 10 take at most", "Average, losses"],
                   fight_rows), "",
             "A lost run counts only the fights it got to. Alone, these add the most turns:", "",
             table(["Card or relic", "Turns with it", "More than without it", "Wins with it"],
                   [[link(i), f"{m:.1f}", f"{d:+.1f}", num(n)] for d, i, m, n in singles[:8]]), "",
             "## How this was counted", "",
             "- Cards and relics are the ones held on entering Act 4. Upgraded and plain copies count as one card, and a second "
             "copy changes nothing.",
             f"- A pair needs {MIN_RUNS:,} wins with both, and {MIN_RUNS:,} with each without the other.",
             "- ± and the whiskers are 2 standard errors, about a 95% range. The extra turns in the second list show up in both "
             "halves of the games.",
             "- The AI chose its cards and relics. A deck that wins slowly on purpose and a deck that just hits weakly both show "
             "up as long fights, and so does anything the AI picks more often with such decks.",
             f"- {len(pairs):,} pairs were compared, so the top of a list is partly luck of which pairs happened to come out high.",
             "- Code: [long_act4_study.py](../code/long_act4_study.py)."]
    return lines


def build(a) -> None:
    clone = Path(a.clone).resolve()
    sys.path.append(str(clone / "code"))
    import charts

    S = Sums(a.sums)
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*.svg"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    lines = study(S, clone, save)

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target == "README.md":
            return "README.html"
        if target.startswith(("../cards/", "../relics/")):
            return target.replace(".md", ".html")
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")
    html_lines = []  # the Pages copy carries its charts inline, for the hover
    for line in "\n".join(lines).split("\n"):
        if line.startswith("![") and "](charts/" in line:
            line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
        html_lines.append(line)
    charts.write(clone / "docs" / "studies" / f"{NAME}.html", charts.to_html(html_lines, href, TITLE))

    def add(path: Path, after, new: str) -> None:
        s = path.read_text(encoding="utf-8")
        if NAME not in s:
            charts.write(path, after(s, new))

    def before_end(s: str, new: str) -> str:
        assert s.count("</li></ul>") >= 1
        return s.replace("</li></ul>", new + "</li></ul>", 1)

    add(clone / "studies" / "README.md", lambda s, new: s.rstrip() + "\n" + new + "\n", BLURB)
    add(clone / "docs" / "studies" / "README.html", before_end,
        f'</li><li><strong><a href="{NAME}.html">{TITLE}</a></strong>: {SUMMARY}')

    def in_list(s: str, new: str) -> str:  # the last line of the front page's Ad-hoc Studies list
        start = s.index("## [Ad-hoc Studies]")
        end = s.index("\n## ", start + 3)
        return s[:end].rstrip() + "\n" + new + "\n" + s[end:]

    add(clone / "README.md", in_list, f"- [{TITLE}](studies/{NAME}.md)")

    def in_line(s: str, new: str) -> str:  # after the last study linked on the Pages front page
        start = s.rindex('href="studies/')
        end = s.index("</a>", start) + 4
        return s[:end] + new + s[end:]

    add(clone / "docs" / "index.html", in_line, f' · <a href="studies/{NAME}.html">{TITLE}</a>')
    shutil.copyfile(HERE / "long_act4_study.py", clone / "code" / "long_act4_study.py")
    add(clone / "code" / "README.md",
        lambda s, new: s.replace("## Differences from the images in this repo", new + "\n## Differences from the images in this repo"),
        f"""## Ad-hoc study: {NAME}

Needs the index (step 5).

```
python long_act4_study.py rows --index index --out work/long_act4.npz
python long_act4_study.py build .. --sums work/long_act4.npz
```
""")
    print(f"built studies/{NAME}.md")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rows")
    r.add_argument("--index", default="index")
    r.add_argument("--out", default="long_act4.npz")
    r.add_argument("--threads", type=int, default=2)
    r.add_argument("--memory", default="1GB")
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--sums", default="long_act4.npz")
    a = ap.parse_args()
    {"rows": rows, "build": build}[a.cmd](a)


if __name__ == "__main__":
    main()
