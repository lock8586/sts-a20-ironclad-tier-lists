"""Ad-hoc study: the colorless cards Neow can offer on floor 1. Writes studies/ (and its Pages copy) into a clone of the
public repo. Does not commit or push.

    # 1. one row per run that took a colorless option, and its fights (where the index is; needs duckdb)
    python colorless_study.py rows --options work/neow --index index --out work/colorless
    # 2. the pages (duckdb + numpy + pillow; --sums and --subs from neow_extract.py)
    python colorless_study.py build <clone> --rows work/colorless --sums work/neow_sums.pkl --subs work/neow_subs.pkl

Neow has two sources of colorless cards, each a "choose 1 of 3" screen: "choose a colorless card" (uncommon cards, no
drawback) and "choose a rare colorless card" (rare cards, with a drawback). The three cards are random, so among runs that
took an option, the runs shown card X are compared with the runs not shown it. Those numbers are against an average card of
the same option, so they cannot be merged into one list. The combined list uses Runs.picked(): the chance of beating the
Heart after picking the card, drawback included.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPTIONS = {"choose a colorless card": "uncommon", "choose a rare colorless card": "rare"}
COSTS = ("lose 10% max HP", "take 30% damage", "lose all gold", "a curse")
NAME = "neow-colorless"
MIN_TAKE = .05  # picked less often than this: no value for picking it can be estimated


def rows(a) -> None:
    import duckdb

    base = lambda x: rf"regexp_replace({x}, '\+[0-9]*$', '')"
    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    con.execute("CREATE TABLE r(gid INT, took VARCHAR, dr VARCHAR, boss VARCHAR, win BOOLEAN, offered VARCHAR[], choice VARCHAR)")
    con.execute("CREATE TABLE f(gid INT, act INT, encounter VARCHAR, died BOOLEAN)")
    for p in sorted(x.stem for x in Path(a.options).glob("p*.parquet")):
        con.execute(f"""INSERT INTO r
            SELECT n.gid, CASE n.taken WHEN 0 THEN n.a ELSE n.c END, CASE WHEN n.taken = 2 THEN n.drawback ELSE '' END,
                n.boss, g.heart_killed, list_transform(c.offered, lambda x: {base('x')}), {base('c.choice')}
            FROM read_parquet('{a.options}/{p}.parquet') n
            JOIN read_parquet('{a.index}/games/{p}.parquet') g USING (gid)
            JOIN read_parquet('{a.index}/card_rewards/{p}.parquet') c USING (gid)
            WHERE c.floor = 0 AND CASE n.taken WHEN 0 THEN n.a WHEN 2 THEN n.c END IN ({", ".join(f"'{o}'" for o in OPTIONS)})""")
        con.execute(f"""INSERT INTO f SELECT gid, act, encounter, died FROM read_parquet('{a.index}/fights/{p}.parquet')
            SEMI JOIN r USING (gid) WHERE room = 'BOSS'""")
    Path(a.out).mkdir(parents=True, exist_ok=True)
    con.execute(f"COPY r TO '{a.out}/runs.parquet'")
    con.execute(f"COPY f TO '{a.out}/fights.parquet'")
    print(con.execute("SELECT took, count(*) FROM r GROUP BY 1").fetchall())


# ---- numbers ----

class Runs:
    def __init__(self, folder: str):
        import duckdb
        import numpy as np

        con = duckdb.connect()
        self.runs = con.execute(f"SELECT * FROM '{folder}/runs.parquet' ORDER BY gid").fetchnumpy()
        self.gid = np.asarray(self.runs["gid"])
        self.took, self.dr, self.boss = (np.asarray(self.runs[k], dtype=str) for k in ("took", "dr", "boss"))
        self.win = np.asarray(self.runs["win"], float)
        self.offered = [set(x) for x in self.runs["offered"]]
        self.skipped = np.array([c not in o for c, o in zip(self.runs["choice"], self.offered)])
        self.fights = con.execute(f"SELECT * FROM '{folder}/fights.parquet'").fetchnumpy()

    def shown(self, card: str):
        import numpy as np
        return np.array([card in o for o in self.offered])

    def picked(self, option: str, boss: str | None = None) -> dict[str, dict]:
        """card -> {win: Heart wins per 100 runs after picking it from this option, se}. The drawback paid for the option is
        in the number, so cards of both options are on one scale. The three cards shown are random, so they serve as
        instruments for which one was picked (two-stage least squares within drawback and Act 1 boss); this takes out the
        difference between the screens a card is picked from."""
        import numpy as np

        on = self.took == option
        if boss:
            on &= self.boss == boss
        i = np.flatnonzero(on)
        cards = sorted(set().union(*(self.offered[k] for k in i)))
        Z = np.array([[c in self.offered[k] for c in cards] for k in i], float)
        choice = self.runs["choice"]
        D = np.array([[choice[k] == c and c in self.offered[k] for c in cards] for k in i], float)
        keep = np.flatnonzero(D.sum(0) >= MIN_TAKE * Z.sum(0))
        _, s = np.unique(np.char.add(self.dr[i], self.boss[i]), return_inverse=True)
        picks, y_all, xbar = D.sum(0), self.win[i], D[:, keep].mean(0)

        def within(M):
            mean = np.zeros((s.max() + 1, M.shape[1]))
            np.add.at(mean, s, M)
            return M - (mean / np.bincount(s)[:, None])[s]

        # (one card column is dropped: every screen shows three, so they add up to a constant)
        Z, X, y = within(Z)[:, :-1], within(D[:, keep]), within(self.win[i][:, None])[:, 0]
        fit = Z @ np.linalg.solve(Z.T @ Z, Z.T @ X)
        Q = np.linalg.inv(fit.T @ X)
        b = Q @ (fit.T @ y)
        e = y - X @ b
        V = Q @ ((fit * e[:, None] ** 2).T @ fit) @ Q.T
        out = {}
        for k, j in enumerate(keep):
            d = np.eye(len(keep))[k] - xbar  # from the average run of this option to a run that picked this card
            out[cards[j]] = dict(item=cards[j], win=100 * (y_all.mean() + d @ b), se=100 * (y_all.var() / len(i) + d @ V @ d) ** .5,
                                 offered=float(picks[j]))
        return out

    def by_cost(self, card: str, cost: str) -> dict | None:
        """Extra Heart wins per 100 runs shown the card, among runs that paid this drawback (same Act 1 boss)."""
        on = (self.took == "choose a rare colorless card") & (self.dr == cost)
        return compare(self.shown(card)[on], self.win[on], self.boss[on])

    def deaths(self, option: str, card: str, act: int) -> dict | None:
        """Deaths avoided per 100 boss fights of this act, shown the card against not (same boss fought, same drawback)."""
        import numpy as np

        f = self.fights
        on = (np.asarray(f["act"]) == act)
        i = np.searchsorted(self.gid, np.asarray(f["gid"])[on])
        mine = self.took[i] == option
        i = i[mine]
        enc = np.asarray(f["encounter"], dtype=str)[on][mine]
        r = compare(self.shown(card)[i], np.asarray(f["died"], float)[on][mine],
                    np.char.add(np.char.add(enc, "|"), np.char.add(self.dr[i], np.char.add("|", self.boss[i]))))
        return r and dict(r, extra=-r["extra"])


def compare(x, y, strata) -> dict | None:
    """100 * (mean of y where x) - (mean where not), within strata. -> {extra, se, offered}."""
    import numpy as np
    from guidelib import effect

    _, s = np.unique(strata, return_inverse=True)
    n, total = np.bincount(s), np.bincount(s, y)
    n1, s1 = np.bincount(s, x.astype(float), len(n)), np.bincount(s, x * y, len(n))
    cells = [(a, b, c - a, d - b, d / c * (1 - d / c)) for a, b, c, d in zip(n1, s1, n, total)]
    e, se, shown = effect(cells)
    return dict(extra=100 * e, se=100 * se, offered=shown) if shown else None


# ---- charts ----

def number(x: float, se: float, digits: int = 2):
    import charts
    from guidelib import plus

    v = charts.Num(x)
    v.text, v.err = plus(x, digits), 2 * se
    v.full = f"{v.text} ±{v.err:.{digits}f}"
    return v


def grid(name: str, columns: list[str], lines: list[tuple], what: str, digits: int = 2,
         note: str = "Blue = better, red = worse, darker = bigger. Grey = may be no effect.", tail: str = "shown in",
         left: int = 170) -> str:
    """One coloured box per card and column. lines: (card, [result or None per column]). Grey = may be no effect."""
    import charts
    from guidelib import plus

    top = 58
    cw = (charts.W - 16 - left) / len(columns)
    big = max((abs(r["extra"]) for _, cells in lines for r in cells if r and abs(r["extra"]) >= 2 * r["se"]), default=1)
    body = [charts.text(16, 22, name, "head"), charts.text(charts.W - 16, 22, what, "dim small", "end")]
    body += [charts.text(left + cw * (k + .5), 46, c, "small", "middle") for k, c in enumerate(columns)]
    y = top
    for card, cells in lines:
        body.append(charts.text(16, y + 19, card))
        for k, r in enumerate(cells):
            x = left + cw * k
            if not r:
                body.append(charts.text(x + cw / 2, y + 19, "–", "dim", "middle"))
                continue
            sure = abs(r["extra"]) >= 2 * r["se"]
            cls = "unsure" if not sure else "pos" if r["extra"] >= 0 else "neg"
            alpha = .28 if not sure else .22 + .4 * min(abs(r["extra"]) / big, 1)
            tip = f"{card}, {columns[k]}: {plus(r['extra'], digits)} ±{2 * r['se']:.{digits}f}, {tail} {r['offered']:,.0f}"
            body.append(f'<g class="mark"><title>{charts.esc(tip)}</title><rect class="{cls}" x="{x + 2:.1f}" y="{y + 2}" '
                        f'width="{cw - 4:.1f}" height="24" rx="4" opacity="{alpha:.2f}"/>'
                        + charts.text(x + cw / 2, y + 19, plus(r["extra"], digits), "num", "middle") + "</g>")
        y += 28
    body += [charts.text(16, y + 22, note, "dim small")]
    return charts.svg(y + 34, body, f"{name}: {what}")


# ---- pages ----

def combined(D, R: Runs, clone: Path, save, data: dict) -> tuple[list[str], list[dict]]:
    """The one list of all cards: page lines and the ranked rows."""
    import charts
    import tierdraw
    from guidelib import CUTS, num, plus, signed, table
    from neow_guides import BOSSES, took

    average = 100 * D.rate  # of all games
    ranked, skipped = [], []
    for option, rarity in OPTIONS.items():
        value = R.picked(option)
        for r in data[option][0]:
            if r["item"] in value:
                ranked.append(dict(value[r["item"]], rarity=rarity, take=r["take"]))
            else:
                skipped.append(dict(item=r["item"], rarity=rarity, take=r["take"]))
    assert len(ranked) + len(skipped) == 35
    for r in ranked:
        r["extra"] = r["win"] - average
    ranked.sort(key=lambda r: -r["extra"])
    xs = [r["extra"] for r in ranked]
    mean = sum(xs) / len(xs)
    sd = (sum((x - mean) ** 2 for x in xs) / len(xs)) ** .5
    for r in ranked:
        r["tier"] = next(t for t, c in CUTS if (r["extra"] - mean) / sd > c)

    image = f"study-{NAME}.jpg"
    chip = lambda r: (r["item"], f"{r['rarity']} · wins {r['win']:.1f}%", False)
    rows = [(t, [chip(r) for r in ranked if r["tier"] == t]) for t, _ in CUTS]
    rows = [(t, c) for t, c in rows if c]
    rows.append(("Skip", [(r["item"], f"{r['rarity']} · {took(r['take'])}", True) for r in skipped]))
    tierdraw.draw(str(clone / "images" / image), "Neow: every colorless card, uncommon and rare",
                  "Ranked by how often runs that pick it go on to beat the Heart. A20 Ironclad.", rows,
                  [f"Win rate after picking it, drawback included (rare cards cost one). An average run wins {average:.1f}%.",
                   "Skip = the AI picks it under 5% of the time, so its win rate cannot be measured.", tierdraw.CREDIT], chip_w=206)

    bar_rows, points = [], []
    for r in ranked:
        v, sure = number(r["extra"], r["se"]), abs(r["extra"]) >= 2 * r["se"]
        label = r["item"] + (" (rare)" if r["rarity"] == "rare" else "")
        tip = (f"{label}: wins {r['win']:.1f}% ±{2 * r['se']:.1f} after picking it, {v.full} against an average run. "
               f"Picked {took(r['take'])} of the time, {num(r['offered'])} picks")
        bar_rows.append((label, v, sure, f"{r['win']:.1f}%", tip, "", False))
        points.append((r["item"], 100 * r["take"], v, sure, tip, ""))
    by_boss = {b: {} for b in BOSSES[1]}
    for b in by_boss:
        usual = 100 * D.w[D.boss1 == b].sum() / D.n[D.boss1 == b].sum()
        for option in OPTIONS:
            by_boss[b].update({c: dict(r, extra=r["win"] - usual) for c, r in R.picked(option, b).items()})
    boss_grid = [(r["item"], [by_boss[b].get(r["item"]) for b in BOSSES[1]]) for r in ranked]
    body = [[r["item"], r["rarity"], r["tier"], f"{r['win']:.1f}%", signed(r["extra"], r["se"]), took(r["take"]),
             num(r["offered"])] for r in ranked]
    body += [[r["item"], r["rarity"], "Skip", "–", "–", took(r["take"]), "–"] for r in skipped]
    lines = ["## The tier list: all 35 cards together", "",
             f"![All colorless cards from Neow](../images/{image})", "",
             "Uncommon and rare cards are ranked by the same thing: **of the runs that pick this card from Neow, how many beat "
             "the Heart.** A rare card's number already includes the drawback paid to get it, so it has to be good enough to "
             "make up for that.", "",
             "### Ranking", "",
             f"Bars show the difference from an average run, which wins {average:.1f}%. Cards not marked (rare) are uncommon.",
             "", f"![Ranking of all cards]({save('all-ranking', charts.bars('Card', bar_rows, 'Win rate', what='Against an average run, per 100'))})", "",
             *charts.details(table(["Card", "Rarity", "Tier", "Win rate", "Against average", "Picked", "Times picked"], body).split("\n")), "",
             "The [detail by rarity](#detail-by-rarity) asks a different question, what being *shown* a card is worth, so its "
             "order differs.", "",
             "### Value against how often it is picked", "",
             f"![All cards: value and pick rate]({save('all-taken', charts.scatter('All cards', points, 'takes', True).replace('>Extra wins per 100 runs<', '>Against an average run, per 100<'))})", "",
             "### By the Act 1 boss on the map", "",
             "You can see the boss while you choose. Each column uses a third of the runs, so it is much less certain than the "
             "ranking.", "",
             f"![All cards by Act 1 boss]({save('all-act1-boss', grid('All cards', list(BOSSES[1]), boss_grid, 'Against an average run with that boss', 1, 'Blue = above average, red = below, darker = bigger. Grey = may be average.'))})", "",
             *charts.details(table(["Card", *BOSSES[1]],
                                   [[c, *[signed(x["extra"], x["se"], 1) if x else "–" for x in cells]]
                                    for c, cells in boss_grid]).split("\n")), ""]
    return lines, ranked


def study(D, R: Runs, clone: Path, save) -> list[str]:
    """The study page as markdown lines; save(name, svg) -> image path."""
    import numpy as np

    import charts
    import tierdraw
    from guidelib import TIER_ORDER, num, plus, signed, slug, table, tiers
    from neow_guides import BOSSES, DRAWBACKS, took

    data = {}
    for option in OPTIONS:
        found = D.inside("offered", option)
        T = tiers(found)
        data[option] = sorted(found, key=lambda r: (TIER_ORDER.index(T[r["item"]]), -r["extra"])), T
    assert len(data["choose a colorless card"][0]) == 20 and len(data["choose a rare colorless card"][0]) == 15
    ran = {o: int((R.took == o).sum()) for o in OPTIONS}
    whole = {o: D.rating(o) for o in OPTIONS}
    for o in OPTIONS:  # the two sets of files must cover the same runs
        assert ran[o] == sum(v[0] for (k, t, *_), v in D.sub["runs"].items() if (k, t) == ("offered", o))
    pick = lambda o, good: [r["item"] for r in sorted(data[o][0], key=lambda r: -r["extra"] if good else r["extra"])
                            if (r["extra"] > 0) == good and abs(r["extra"]) >= 2 * r["se"]][:3]
    link = lambda o: f"(../neow/{slug(o)}.md)"
    together, ranked = combined(D, R, clone, save, data)
    lines = ["# Which colorless card from Neow?", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             f"One tier list of all the colorless cards, uncommon and rare, that Neow can offer on floor 1, from {num(D.games)} "
             f"games by the Apotheosis AI (it wins {100 * D.rate:.1f}% of them). These are that AI's results, not a human's.", "",
             "## The short answer", "",
             f"- **Best five:** " + ", ".join(f"{r['item']}{' (rare)' if r['rarity'] == 'rare' else ''} {r['win']:.1f}%"
                                             for r in ranked[:5]) + ".",
             f"- An average run wins {100 * D.rate:.1f}%. The percentages are how often runs win after picking the card.",
             "- Rare cards cost a drawback, and most of them do not make up for it. Apotheosis does by a wide margin.", "",
             *together,
             "## Where these cards come from", "",
             table(["Neow option", "Cards", "What you pay", "AI takes it", "Offering it, wins per 100", "Runs that took it"],
                   [[f"[{o[0].upper() + o[1:]}]{link(o)}", f"{len(data[o][0])} {OPTIONS[o]}",
                     "nothing" if OPTIONS[o] == "uncommon" else "a drawback", took(whole[o]["take"]),
                     signed(whole[o]["extra"], whole[o]["se"]), num(ran[o])] for o in OPTIONS]), "",
             "Both show 3 random cards and you pick 1 or none. \"Offering it\" compares the option with other options in the same "
             "place on Neow's screen, so the two rows have different baselines. They cannot be subtracted from each other.", "",
             "## How to read the numbers", "",
             "- **Win rate** (the combined list): Heart kills per 100 runs that picked the card from Neow, drawback included. It "
             "is corrected for which other cards were on the screen (the three are random), which changes the popular cards by "
             "very little.",
             "- Whether to take the colorless option at all was the AI's choice, made before seeing the cards.",
             "- **Wins per 100** in the detail by rarity = extra Heart kills per 100 runs *shown* the card, against runs that took the same option and "
             "were shown other cards. The cards are random, so this is a fair comparison.",
             "- 0 is an average card from that option. A minus means worse than the other cards, not worse than nothing.",
             "- It counts every run shown the card, whether or not the AI picked it. A card it never picks ends up below "
             "average because it wasted one of the three places. That says nothing about how good the card would be if picked.",
             "- **Taken** = how often the AI picked the card when it was one of the three.",
             "- ± = 2 standard errors, about a 95% range. (Brackets) = that range includes zero.", ""]

    lines += ["## Detail by rarity", "",
              "Here each card is compared with the other cards of its own rarity, counting every run that was shown it. The ranges "
              "are much smaller, but the two rarities cannot be compared with each other.", ""]
    for option, rarity in OPTIONS.items():
        found, T = data[option]
        Rarity = rarity.title()
        ranked = sorted(found, key=lambda r: -r["extra"])
        bar_rows = []
        points = []
        for r in ranked:
            v, sure = number(r["extra"], r["se"]), abs(r["extra"]) >= 2 * r["se"]
            tip = f"{r['item']}: {v.full} wins per 100, taken {took(r['take'])}, shown in {num(r['offered'])} runs"
            bar_rows.append((r["item"], v, sure, took(r["take"]), tip, "", False))
            points.append((r["item"], 100 * r["take"], v, sure, tip, ""))
        by_boss = {b: {r["item"]: r for r in D.inside("offered", option, b)} for b in BOSSES[1]}
        boss_grid = [(r["item"], [by_boss[b].get(r["item"]) for b in BOSSES[1]]) for r in ranked]
        fights = [(r["item"], [R.deaths(option, r["item"], act) for act in (1, 2, 3, 4)]) for r in ranked]
        lines += [f"### {Rarity} cards", "",
                  f"From [{option[0].upper() + option[1:]}]{link(option)}: {len(found)} cards, {num(ran[option])} runs. The AI took "
                  f"none of the three {100 * R.skipped[R.took == option].mean():.0f}% of the time.", "",
                  f"#### {Rarity}: ranking", "",
                  f"![{Rarity} ranking]({save(rarity + '-ranking', charts.bars('Card', bar_rows, 'Taken'))})", "",
                  *charts.details(table(["Card", "Tier", "Wins per 100", "Taken", "n shown"],
                                        [[r["item"], T[r["item"]], signed(r["extra"], r["se"]), took(r["take"]), num(r["offered"])]
                                         for r in found]).split("\n")), "",
                  f"#### {Rarity}: value against how often it is taken", "",
                  "The AI's favourites should sit top right. A card taken often but scoring low is one it may overrate.", "",
                  f"![{Rarity}: value and take rate]({save(rarity + '-taken', charts.scatter(Rarity + ' cards', points, 'takes', True))})", "",
                  f"#### {Rarity}: by the Act 1 boss", "",
                  "Each column uses only runs with that boss, so it is about 1.7 times less "
                  "certain than the ranking.", "",
                  f"![{Rarity} by Act 1 boss]({save(rarity + '-act1-boss', grid(Rarity + ' cards', list(BOSSES[1]), boss_grid, 'Wins per 100, by Act 1 boss'))})", "",
                  *charts.details(table(["Card", *BOSSES[1], "n shown"],
                                        [[c, *[signed(x["extra"], x["se"]) if x else "–" for x in cells],
                                          num(next(r["offered"] for r in ranked if r["item"] == c))]
                                         for c, cells in boss_grid]).split("\n")), "",
                  f"#### {Rarity}: in the boss fights", "",
                  "Deaths avoided per 100 boss fights when shown the card, among runs that reached that fight. Plus is good.", "",
                  f"![{Rarity} boss fights]({save(rarity + '-boss-fights', grid(Rarity + ' cards', ['Act 1', 'Act 2', 'Act 3', 'Heart'], fights, 'Deaths avoided per 100 fights'))})", "",
                  *charts.details(table(["Card", "Act 1", "Act 2", "Act 3", "Heart"],
                                        [[c, *[signed(x["extra"], x["se"]) if x else "–" for x in cells]]
                                         for c, cells in fights]).split("\n")), ""]

    rare = "choose a rare colorless card"
    cost_rows, cost_bars = [], []
    for cost in DRAWBACKS:
        r = D.rating(rare, drawback=cost)
        on = (R.took == rare) & (R.dr == cost)
        share = took(r["take"])
        cost_rows.append([cost[0].upper() + cost[1:], signed(r["extra"], r["se"]), share, num(r["offered"]), num(on.sum())])
        v = number(r["extra"], r["se"])
        cost_bars.append((cost[0].upper() + cost[1:], v, abs(r["extra"]) >= 2 * r["se"], share,
                          f"{cost}: {v.full} wins per 100, taken {share}, offered {num(r['offered'])} times", "", False))
    paid = [c for c in DRAWBACKS if ((R.took == rare) & (R.dr == c)).any()]
    cost_grid = [(r["item"], [R.by_cost(r["item"], c) for c in paid])
                 for r in sorted(data[rare][0], key=lambda r: -r["extra"])]
    short = [{"lose 10% max HP": "-10% max HP", "take 30% damage": "30% damage", "lose all gold": "Lose all gold",
              "a curse": "A curse"}[c] for c in paid]
    never = [c for c in DRAWBACKS if c not in paid]
    lines += ["## What the drawback costs", "",
              "The rare cards are never free. Below, the rare colorless option is compared with the other bonuses that carry the "
              "same drawback: a minus means the other bonuses did better on average.", "",
              f"![The rare option by drawback]({save('drawbacks', charts.bars('Drawback', cost_bars, 'AI takes it', what='Extra wins per 100 runs offered'))})", "",
              *charts.details(table(["Drawback", "Wins per 100", "AI takes it", "n offered", "Runs that took it"], cost_rows)
                              .split("\n")), "",
              *([f"The AI never paid {' or '.join(never)} for a rare colorless card, so no card data exists for "
                 f"{'it' if len(never) == 1 else 'them'}.", ""] if never else []),
              "Does a good card stay good whatever you paid? Each card against the other rare colorless cards, among runs that "
              "paid that drawback:", "",
              f"![Rare cards by drawback]({save('rare-by-drawback', grid('Rare cards', short, cost_grid, 'Wins per 100, by what was paid'))})", "",
              *charts.details(table(["Card", *short], [[c, *[signed(x["extra"], x["se"]) if x else "–" for x in cells]]
                                                       for c, cells in cost_grid]).split("\n")), "",
              "## Limits", "",
              "- Which option to take was the AI's choice. The comparisons are only between runs that made the same choice, so "
              "they hold for how this AI plays, after taking that option.",
              "- The combined list's correction assumes a card left on the screen does nothing and that a pick is worth the same "
              "whatever the other two cards were. The uncommon cards fit that well, the rare ones a little less.",
              "- A card picked only when the other two are bad (a low pick rate) is measured on those screens only.",
              "- In the detail by rarity, a card's number mixes how often it is picked with what it does when picked.",
              "- With 35 cards and several splits, a few small differences will be luck.",
              "- Colorless cards bought in shops have their [own tier list](../tier-lists/README.md#colorless-cards): a different "
              "question (paying gold later in the run).", "",
              "## How this was counted", "",
              "The combined list is a two-stage least squares estimate: the cards shown are the instruments, the card picked "
              "(or none) is what they move. "
              "Neow's four options and the three cards on the colorless screen were rebuilt for every game by replaying it from "
              "its seed. Comparisons are matched on the drawback and on the Act 1 boss shown on the map. As a check, adding the "
              "first two fights to the matching moves no card's value by more than 0.02. Code: "
              "[colorless_study.py](../code/colorless_study.py)."]
    return lines


INDEX = ["# Ad-hoc studies: A20 Ironclad", "", "[Main page](../README.md)", "",
         "One-off questions, answered from the same 5,000,000 games. These are an AI's results, not a human's.", "",
         f"- **[Which colorless card from Neow?]({NAME}.md)**: one tier list of all the uncommon and rare colorless cards "
         "Neow can offer on floor 1, with pick rates, bosses and what the drawback costs.",
         "- **[Clumsy or a Strike: which should you remove?](clumsy-or-strike.md)**: what the AI removes when it holds "
         "Clumsy, by act, and both choices played out."]


def edit(path: Path, old: str, new: str, mark: str) -> None:
    s = path.read_text(encoding="utf-8")
    if mark in s:
        return
    assert s.count(old) == 1, (path.name, old)
    path.write_text(s.replace(old, new), encoding="utf-8", newline="\n")


def build(a) -> None:
    import charts
    from neow_guides import Data

    clone = Path(a.clone)
    D, R = Data(a.sums, a.subs, str(clone / "cards")), Runs(a.rows)
    for f in (clone / "images").glob(f"study-{NAME}*.jpg"):
        f.unlink()
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*"):  # this study's own files: other studies share the folders
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    pages = {NAME: study(D, R, clone, save), "README": INDEX}
    built = {f"{n}.md" for n in pages}

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target in built:
            return target[:-3] + ".html"
        if target.startswith("../neow/"):
            return target.replace(".md", ".html")
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    for name, lines in pages.items():
        text = "\n".join(lines).rstrip() + "\n"
        charts.write(clone / "studies" / f"{name}.md", text)
        html_lines = []  # the Pages copy carries its charts inline, for the hover
        for line in text.split("\n"):
            if line.startswith("![") and "](charts/" in line:
                line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
            html_lines.append(line)
        page = charts.to_html(html_lines, href, lines[0].lstrip("# "))
        page = page.replace("<h2>Detail by rarity", '<h2 id="detail-by-rarity">Detail by rarity')
        page = page.replace("<h2>What the drawback costs", '<h2 id="what-the-drawback-costs">What the drawback costs')
        charts.write(clone / "docs" / "studies" / f"{name}.html", page)

    edit(clone / "README.md", "## How the numbers are made", """## [Ad-hoc Studies](studies/README.md)

One-off questions answered from the same games. First: which colorless card to take from Neow.

## How the numbers are made""", "## [Ad-hoc Studies]")
    edit(clone / "docs" / "index.html", "boss.</li></ul>",
         'boss.</li><li><strong><a href="studies/README.html">Ad-hoc studies</a></strong>: one-off questions, such as which '
         "colorless card to take from Neow.</li></ul>", "studies/README.html")
    shutil.copyfile(HERE / "colorless_study.py", clone / "code" / "colorless_study.py")
    edit(clone / "code" / "README.md", "## Differences from the images in this repo", """## Ad-hoc study: Neow's colorless cards

Needs steps 2 and 7.

```
python colorless_study.py rows --options work/neow --index index --out work/colorless
python neow_extract.py subs --options work/neow --index index --out work/neow_subs.pkl
python colorless_study.py build .. --rows work/colorless --sums work/neow_sums.pkl --subs work/neow_subs.pkl
```

## Differences from the images in this repo""", "## Ad-hoc study: Neow's colorless")
    print(f"{len(pages)} pages -> {clone / 'studies'} and {clone / 'docs' / 'studies'}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rows")
    r.add_argument("--options", default="work/neow")
    r.add_argument("--index", default="index")
    r.add_argument("--out", default="work/colorless")
    r.add_argument("--threads", type=int, default=2)
    r.add_argument("--memory", default="2GB")
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--rows", default="work/colorless")
    b.add_argument("--sums", default="work/neow_sums.pkl")
    b.add_argument("--subs", default="work/neow_subs.pkl")
    a = ap.parse_args()
    {"rows": rows, "build": build}[a.cmd](a)


if __name__ == "__main__":
    main()
