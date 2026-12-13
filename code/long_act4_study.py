"""Ad-hoc study (STS-85): which card / relic pairs go with long Act 4 fights, in turns.

    # 1. count every pair, part by part (where the index is; needs duckdb + numpy, ~1 GB)
    OPENBLAS_NUM_THREADS=2 python long_act4_study.py rows --index index --out long_act4.npz

    # 1b. the same with cards played as the length: count each run's Act 4 card plays from the raw decisions first
    python long_act4_study.py plays --data data --index index --out plays
    OPENBLAS_NUM_THREADS=2 python long_act4_study.py rows --index index --plays plays --long 110 --out long_act4_cards.npz
    # 2. the page, into a clone of the public repo (numpy; does not commit or push)
    python long_act4_study.py build <clone> --sums long_act4.npz --cards long_act4_cards.npz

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
LONG = 19   # both fights together, in turns: about the longest tenth of the wins (see `dist`)
BINS = 2048
KEYS_WIN = ("n", "total", "total2", "spear", "heart", "heart2", "long")
KEYS_LOST = ("n", "heart_n", "heart", "heart2")
NAME = "long-act4-fights"
TITLE = "Which combos make the Act 4 fights long?"
SUMMARY = "which card and relic pairs go with the longest Spire Shield and Spear and Heart fights, in cards played and turns."
BLURB = f"- **[{TITLE}]({NAME}.md)**: {SUMMARY}"
MIN_RUNS = 5000   # wins needed with both, and with each half without the other


def plays(a) -> None:
    """One row per run that fought in Act 4: cards played from hand in each of the two fights (actions 1-70 of a combat
    turn are "play this card at this target"; cards the game plays by itself are not decisions and are not counted)."""
    import duckdb

    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    Path(a.out).mkdir(parents=True, exist_ok=True)
    most = 0
    for k, p in enumerate(sorted(x.stem for x in Path(a.index, "games").glob("p*.parquet"))):
        raw = f"read_parquet('{a.data}/{p}/decisions.parquet')"
        con.execute(f"""CREATE OR REPLACE TEMP TABLE t AS SELECT g.gid, d.floor, d.turn, count(*) AS n
            FROM {raw} d JOIN read_parquet('{a.index}/games/{p}.parquet') g ON d.game = g.seed
            WHERE d.act = 4 AND d.in_combat AND d.kind = 1 AND d.action BETWEEN 1 AND 70 GROUP BY 1, 2, 3""")
        con.execute(f"""COPY (SELECT gid, coalesce(sum(n) FILTER (floor = 55), 0)::INT AS spear,
            coalesce(sum(n) FILTER (floor = 56), 0)::INT AS heart FROM t GROUP BY 1 ORDER BY 1)
            TO '{a.out}/{p}.parquet'""")
        # check of the decoding: Velvet Choker allows 6 cards a turn
        most = max(most, con.execute(f"""SELECT coalesce(max(n), 0) FROM t SEMI JOIN
            (SELECT gid FROM read_parquet('{a.index}/relics/{p}.parquet') WHERE relic = 'Velvet Choker'
             AND first_floor <= {ENTRY} AND last_floor >= {ENTRY}) c USING (gid)""").fetchone()[0])
        if k % 25 == 0:
            print(p, "most cards in a turn with Velvet Choker:", most, flush=True)
    assert most <= 6, most
    print("done; most cards in a turn with Velvet Choker:", most)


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
    dist = np.zeros((2, 3, BINS))  # [won, lost] x [spear, heart, total] x turns: how many fights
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
        reached = heart > 0
        if a.plays:  # cards played is the length instead of turns
            c = con.execute(f"SELECT * FROM '{a.plays}/{p}.parquet' ORDER BY gid").fetchnumpy()
            cg = np.asarray(c["gid"])
            i = np.searchsorted(cg, gid)
            ok = (i < len(cg)) & (cg[np.minimum(i, len(cg) - 1)] == gid)
            i = np.where(ok, i, 0)
            spear = np.where(ok, np.asarray(c["spear"])[i], 0).astype(np.float64)
            heart = np.where(ok, np.asarray(c["heart"])[i], 0).astype(np.float64)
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
        for j, v in enumerate((None, total, total ** 2, spear, heart, heart ** 2, (total >= a.long).astype(float))):
            win[half, j] += gram(won, v)
        at_heart = reached.astype(float)
        for j, v in enumerate((None, at_heart, heart, heart ** 2)):
            lost[half, j] += gram(~won, v)
        for w, mask in enumerate((won, ~won)):
            for j, v in enumerate((spear, heart, total)):
                m = mask & (reached if j == 1 else True)
                dist[w, j] += np.bincount(np.minimum(v[m].astype(int), BINS - 1), minlength=BINS)
        if k % 25 == 0:
            print(p, int(dist[0, 0].sum()), flush=True)
    n = len(names)
    np.savez_compressed(a.out, names=np.array(names), win=win[:, :, :n, :n], lost=lost[:, :, :n, :n], dist=dist,
                        half_totals=half_totals,
                        parts=len(parts), long=a.long)
    won_total = dist[0, 2].cumsum() / dist[0, 2].sum()
    print("done", n, "items; wins: median", int(np.searchsorted(won_total, .5)), "9 in 10 at most",
          int(np.searchsorted(won_total, .9)))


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
        self.long = int(z["long"])
        self.dist = z["dist"]                       # [won/lost, spear/heart/total, turns]
        t = np.arange(self.dist.shape[2])
        self.wins = float(self.dist[0, 0].sum())
        self.all = {k: float((self.dist[0, j] * t ** e).sum()) for k, j, e in
                    (("total", 2, 1), ("total2", 2, 2), ("spear", 0, 1), ("heart", 1, 1))}
        self.all["long"] = float(self.dist[0, 2][self.long:].sum())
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

def analyse(S: Sums, U: dict) -> dict:
    """Everything the page says about one way of measuring length (U: turns or cards)."""
    item = lambda i: S.names[i][2:]
    kind = lambda i: S.names[i][0]  # "c" or "r"

    def order(p: dict) -> dict:
        """Cards before relics, then by name; Velvet Choker first."""
        rank = lambda i: (item(i) != "Velvet Choker", kind(i), item(i))
        if rank(p["j"]) < rank(p["i"]):
            p = dict(p, i=p["j"], j=p["i"], a=p["b"], b=p["a"])
        return p

    pairs = [order(p) for p in S.pairs()]
    mean = S.all["total"] / S.wins
    longer = [p for p in pairs if p["both"][0] - max(p["a"][0], p["b"][0]) >= U["beats"]]
    longest = lambda f, n=6: sorted((p for p in longer if f(p)), key=lambda p: -p["both"][0])[:n]
    cards = lambda p: sum(kind(x) == "c" for x in (p["i"], p["j"]))
    best = {k: longest(lambda p, k=k: cards(p) == k, 1)[0] for k in (2, 1, 0)}  # two cards, card + relic, two relics
    if U["key"] == "turns":  # one relic would fill both relic lists, so it gets a group of its own
        choker = S.index["r:Velvet Choker"]
        has = lambda p: choker in (p["i"], p["j"])
        groups = [longest(lambda p: cards(p) == 2), longest(has), longest(lambda p: not has(p) and cards(p) < 2)]
    else:
        groups = [longest(lambda p: cards(p) == k) for k in (2, 1, 0)]
    more = sorted((p for p in pairs if p["both"][0] >= mean + U["beats"]), key=lambda p: -p["more"])[:10]
    for p in more:  # the gain must show in both halves of the games
        assert min(S.more_in_half(h, p["i"], p["j"]) for h in (0, 1)) > 0, (item(p["i"]), item(p["j"]))

    singles = []  # single items: length with minus without
    for i in range(len(S.names)):
        n, s = S.one("n", i), S.one("total", i)
        if n >= MIN_RUNS and S.wins - n >= MIN_RUNS:
            singles.append((s / n - (S.all["total"] - s) / (S.wins - n), i, s / n, n))
    singles.sort(reverse=True)
    return dict(S=S, U=U, pairs=pairs, mean=mean, groups=groups, listed=[p for g in groups for p in g], more=more,
                best=best, singles=singles)


def quant(S: Sums, w: int, j: int, q: float) -> int:
    d = S.dist[w, j]
    return int((d.cumsum() < q * d.sum()).sum())


def avg(S: Sums, w: int, j: int) -> float:
    d = S.dist[w, j]
    return float(sum(t * x for t, x in enumerate(d)) / d.sum())


def study(T: Sums, C: Sums, clone: Path, save) -> list[str]:
    import charts
    from guidelib import num, slug, table

    assert T.names == C.names and T.wins == C.wins
    S = T
    item = lambda i: S.names[i][2:]

    def link(i: int) -> str:
        folder = "cards" if S.names[i][0] == "c" else "relics"
        f = clone / folder / f"{slug(item(i))}.md"
        return f"[{item(i)}](../{folder}/{f.name})" if f.exists() else item(i)

    label = lambda p: f"{item(p['i'])} + {item(p['j'])}"
    linked = lambda p: f"{link(p['i'])} + {link(p['j'])}"
    turns = analyse(T, dict(key="turns", unit="turns", beats=1.0, long=T.long, Name="Turns"))
    cards = analyse(C, dict(key="cards", unit="cards", beats=6.0, long=C.long, Name="Cards played"))
    ways = (cards, turns)
    died = S.lost_runs / (S.lost_runs + S.wins)

    def number(x: float, se: float, text: str) -> "charts.Num":
        v = charts.Num(x)
        v.text, v.err = text, 2 * se
        v.full = f"{text} ±{2 * se:.1f}"
        return v

    def tip(p: dict, unit: str) -> str:
        return (f"{label(p)}: {p['both'][0]:.1f} {unit} with both, {item(p['i'])} without {item(p['j'])} {p['a'][0]:.1f}, "
                f"{item(p['j'])} without {item(p['i'])} {p['b'][0]:.1f}, neither {p['none'][0]:.1f}. {num(p['n'])} wins.")

    def full(A: dict, found: list[dict]) -> list[str]:
        unit = A["U"]["unit"]
        head = ["Pair", f"{unit.title()}, both", "First without second", "Second without first", "Neither",
                "More than adding up", "Shield and Spear", "Heart", f"{A['U']['long']}+ {unit}", "Lost in Act 4",
                f"Heart {unit} when lost", "Wins with both"]
        body = [[linked(p), f"{p['both'][0]:.1f} ±{2 * p['both'][1]:.1f}", f"{p['a'][0]:.1f}", f"{p['b'][0]:.1f}",
                 f"{p['none'][0]:.1f}", f"{p['more']:+.1f} ±{2 * p['more_se']:.1f}", f"{p['spear']:.1f}",
                 f"{p['heart']:.1f}", f"{100 * p['long']:.0f}%", f"{100 * p['died']:.1f}%",
                 "–" if p["lost_heart"] is None else f"{p['lost_heart']:.1f}", num(p["n"])] for p in found]
        return charts.details(table(head, body).split("\n"))

    def part(A: dict) -> list[str]:
        U, unit, key = A["U"], A["U"]["unit"], A["U"]["key"]
        rows = []
        for g, found in enumerate(A["groups"]):
            for k, p in enumerate(found):
                rows.append((label(p), number(*p["both"], f"{p['both'][0]:.1f}"), True,
                             f"{p['a'][0]:.1f} · {p['b'][0]:.1f}", tip(p, unit), "", g > 0 and k == 0))
        extra = [(label(p), number(p["more"], p["more_se"], f"+{p['more']:.1f}"), True, f"{p['both'][0]:.1f}",
                  tip(p, unit), "", False) for p in A["more"]]
        order = ("two cards, then pairs with Velvet Choker, then other pairs with a relic" if key == "turns"
                 else "two cards, then a card and a relic, then two relics")
        short = "1 turn" if key == "turns" else f"{U['beats']:.0f} cards"
        return [f"## Length in {U['Name'].lower()}", "",
                ("Turns in both fights together." if key == "turns" else
                 "Cards played from hand in both fights together. Cards the game plays by itself are not counted."), "",
                f"### Longest pairs, in {unit}", "",
                f"Runs that beat the Heart. The column on the right is each half without the other: a pair is listed only if "
                f"it takes at least {short} more than both. In order: {order}.", "",
                f"![Longest pairs in {unit}]({save(key + '-longest', charts.bars('Pair', rows, 'Each alone', what=unit.title() + ' with both'))})", "",
                *full(A, A["listed"]), "",
                f"### Pairs that add more than their parts, in {unit}", "",
                f"The number is what the pair adds on top of the two halves added up. Only pairs that are long overall "
                f"({A['mean'] + U['beats']:.1f}+ {unit}) are listed.", "",
                f"![Extra {unit}]({save(key + '-more', charts.bars('Pair', extra, unit.title() + ', both', what=unit.title() + ' beyond the sum'))})", "",
                *full(A, A["more"]), ""]

    choker = S.index["r:Velvet Choker"]
    with_without = {A["U"]["key"]: next(d for d, i, *_ in A["singles"] if i == choker) for A in ways}
    assert item(cards["singles"][0][1]) == "Bite", "the summary says it comes from the Vampires event"
    one = lambda A, k: f"{link(A['singles'][k][1])} ({A['singles'][k][0]:+.1f})"
    pair = lambda p: f"{linked(p)} ({p['both'][0]:.1f})"
    most = lambda A: f"{linked(A['more'][0])} ({A['more'][0]['more']:+.1f})"
    rows = [["Average win", *[f"{A['mean']:.1f}" for A in ways]],
            ["\"Long\" means", *[f"{A['U']['long']}+ (longest {100 * A['S'].all['long'] / A['S'].wins:.0f}%)" for A in ways]],
            ["Single item adding the most", *[one(A, 0) for A in ways]],
            ["Single item taking the most away", *[one(A, -1) for A in ways]],
            ["Longest two cards", *[pair(A["best"][2]) for A in ways]],
            ["Longest card and relic", *[pair(A["best"][1]) for A in ways]],
            ["Longest two relics", *[pair(A["best"][0]) for A in ways]],
            ["Adds the most beyond its parts", *[most(A) for A in ways]]]
    feed = [next((p for p in A["more"] if {item(p["i"]), item(p["j"])} == {"Feed", "Dead Branch"}), None) for A in ways]
    assert all(feed), "Feed + Dead Branch is named in the summary"
    assert with_without["turns"] > 0 > with_without["cards"], "the summary says Choker flips"

    lines = [f"# {TITLE}", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             f"Which two cards, two relics, or card and relic go with the longest Act 4 fights? Length is counted two ways: "
             f"**cards played** and **turns**, over Spire Shield and Spear plus the Corrupt Heart. From "
             f"{num(S.wins + S.lost_runs)} games of the Apotheosis AI that reached these fights. This is what goes together, "
             "not proof that the pair is the cause.", "",
             "## Summary", "",
             f"- **It depends on what you count.** [Velvet Choker](../relics/velvet-choker.md) (6 cards a turn) means "
             f"{with_without['turns']:+.1f} turns but {-with_without['cards']:.0f} fewer cards played: more turns, with less "
             "done in each.",
             f"- **Long both ways:** [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) adds "
             f"{feed[0]['more']:+.1f} cards and {feed[1]['more']:+.1f} turns beyond the two on their own.",
             f"- **Most cards played:** runs with {link(cards['singles'][0][1])} (from the Vampires event) play "
             f"{cards['singles'][0][0]:.0f} more, and it is in the longest pairs of cards.", "",
             table(["", "Cards played", "Turns"], rows), "",
             "In brackets, over both fights: for a single item, how much longer than without it; for a longest pair, the length "
             "with both; in the last row, the extra beyond the two halves.", "",
             *part(cards), *part(turns),
             "## Long does not mean losing", "",
             f"- Runs that die in Act 4 have *shorter* Heart fights than wins ({avg(C, 1, 1):.0f} cards against "
             f"{avg(C, 0, 1):.0f}, {avg(T, 1, 1):.1f} turns against {avg(T, 0, 1):.1f}), because dying cuts the fight off. "
             "That is why the lists count wins only.",
             f"- {100 * died:.1f}% of all runs that reach these fights lose one. Among the longest pairs above it is "
             f"{100 * min(p['died'] for A in ways for p in A['listed']):.1f}% to "
             f"{100 * max(p['died'] for A in ways for p in A['listed']):.1f}%. The tables show it for every pair.", "",
             "## The fights, and the single cards and relics", ""]
    for A in ways:
        X, unit = A["S"], A["U"]["unit"]
        fights = [[n, f"{avg(X, 0, j):.1f}", str(quant(X, 0, j, .5)), str(quant(X, 0, j, .9)), f"{avg(X, 1, j):.1f}"]
                  for j, n in enumerate(("Spire Shield and Spear", "Corrupt Heart", "Both together"))]
        lines += [f"### In {unit}", "",
                  table(["Fight", "Average, wins", "Half of wins take at most", "9 in 10 take at most", "Average, losses"],
                        fights), "",
                  "A lost run counts only the fights it got to. Alone, these add the most:", "",
                  table(["Card or relic", f"{unit.title()} with it", "More than without it", "Wins with it"],
                        [[link(i), f"{m:.1f}", f"{d:+.1f}", num(n)] for d, i, m, n in A["singles"][:8]]), ""]
    lines += ["## How this was counted", "",
              "- Cards and relics are the ones held on entering Act 4. Upgraded and plain copies count as one card, and a second "
              "copy changes nothing.",
              f"- A pair needs {MIN_RUNS:,} wins with both, and {MIN_RUNS:,} with each without the other.",
              "- ± and the whiskers are 2 standard errors, about a 95% range. The extra cards or turns in the second lists show "
              "up in both halves of the games.",
              "- The AI chose its cards and relics. A deck that wins slowly on purpose and a deck that just hits weakly both "
              "show up as long fights, and so does anything the AI picks more often with such decks. A deck that makes or "
              "draws many cheap cards plays more cards without the fight taking longer.",
              f"- {len(turns['pairs']):,} pairs were compared, so the top of a list is partly luck of which pairs happened to "
              "come out high.",
              "- Code: [long_act4_study.py](../code/long_act4_study.py)."]
    return lines


def build(a) -> None:
    clone = Path(a.clone).resolve()
    sys.path.append(str(clone / "code"))
    import charts

    T, C = Sums(a.sums), Sums(a.cards)
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*.svg"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    lines = study(T, C, clone, save)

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
python long_act4_study.py plays --data <dataset parts> --index index --out work/plays
python long_act4_study.py rows --index index --plays work/plays --long 110 --out work/long_act4_cards.npz
python long_act4_study.py build .. --sums work/long_act4.npz --cards work/long_act4_cards.npz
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
    r.add_argument("--plays", help="folder from `plays`: measure length in cards played")
    r.add_argument("--long", type=int, default=LONG)
    q = sub.add_parser("plays")
    q.add_argument("--data", default="data")
    q.add_argument("--index", default="index")
    q.add_argument("--out", default="plays")
    q.add_argument("--threads", type=int, default=2)
    q.add_argument("--memory", default="1GB")
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--sums", default="long_act4.npz", help="length in turns")
    b.add_argument("--cards", default="long_act4_cards.npz", help="length in cards played")
    a = ap.parse_args()
    {"plays": plays, "rows": rows, "build": build}[a.cmd](a)


if __name__ == "__main__":
    main()
