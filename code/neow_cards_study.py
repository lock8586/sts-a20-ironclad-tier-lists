"""Ad-hoc study: every Ironclad card Neow can give on floor 1, on one tier list. Writes studies/ (and its Pages copy) into a
clone of the public repo. Does not commit or push.

    # 1. one row per run that took a card option, and its fights (where the index is; needs duckdb)
    python neow_cards_study.py rows --options work/neow --index index --out work/neowcards
    # 2. the page (duckdb + numpy + pillow; --sums and --subs from neow_extract.py, tierdraw.py from the clone's code/)
    python neow_cards_study.py build <clone> --rows work/neowcards --sums work/neow_sums.pkl --subs work/neow_subs.pkl

Neow has three sources of red cards: "choose a card" (1 of 3 common or uncommon, no drawback), "choose a rare card"
(1 of 3 rare, with a drawback) and "a random rare card" (given, no choice, no drawback). The list has one entry per card,
ranked by the runs that beat the Heart after getting it for free: commons and uncommons from "choose a card", rares from
"a random rare card", so all 16 rares are measured alike, also those the AI never picks. What a rare did when picked with a
drawback is in a side table: averaging the two would charge the drawback only to the rares the AI picks.
Transform results are left out (the card comes with losing another one, which the AI chose).

Runs after colorless_study.py: it adds itself to the studies index without removing the other studies.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

from colorless_study import Runs, compare, edit, grid, number

HERE = Path(__file__).resolve().parent
NAME = "neow-ironclad"
TITLE = "Which Ironclad card from Neow?"
CHOOSE, RARE, RANDOM = "choose a card", "choose a rare card", "a random rare card"
SOURCES = (CHOOSE, RARE, RANDOM)
WIDEST = 4  # a win rate with a range wider than this (±, points) is too uncertain to rank
BLURB = (f"- **[{TITLE}]({NAME}.md)**: one tier list of all the Ironclad cards Neow can give on floor 1, "
         "from every source, with pick rates, bosses and what the drawback costs.")


def rows(a) -> None:
    import duckdb

    base = lambda x: rf"regexp_replace({x}, '\+[0-9]*$', '')"
    con = duckdb.connect()
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    con.execute("CREATE TABLE r(gid INT, took VARCHAR, dr VARCHAR, boss VARCHAR, win BOOLEAN, offered VARCHAR[], choice VARCHAR)")
    con.execute("CREATE TABLE f(gid INT, act INT, encounter VARCHAR, died BOOLEAN)")
    names = ", ".join(f"'{o}'" for o in SOURCES)
    for p in sorted(x.stem for x in Path(a.options).glob("p*.parquet")):
        read = lambda t: f"read_parquet('{a.index}/{t}/{p}.parquet')"
        con.execute(f"""CREATE OR REPLACE TEMP TABLE n AS SELECT n.gid, CASE n.taken WHEN 0 THEN n.a ELSE n.c END AS took,
            CASE WHEN n.taken = 2 THEN n.drawback ELSE '' END AS dr, n.boss, g.heart_killed AS win
            FROM read_parquet('{a.options}/{p}.parquet') n JOIN {read("games")} g USING (gid)
            WHERE n.taken IN (0, 2) AND CASE n.taken WHEN 0 THEN n.a ELSE n.c END IN ({names})""")
        con.execute(f"""INSERT INTO r SELECT n.*, list_transform(c.offered, lambda x: {base('x')}), {base('c.choice')}
            FROM n JOIN {read("card_rewards")} c USING (gid) WHERE c.floor = 0 AND n.took <> '{RANDOM}'""")
        # the random card is in the deck changes of floor 1; it counts as shown and picked
        con.execute(f"""INSERT INTO r SELECT n.*, [{base('d.card')}], {base('d.card')}
            FROM n JOIN {read("deck_changes")} d USING (gid) WHERE d.floor = 1 AND d.delta > 0 AND n.took = '{RANDOM}'""")
        con.execute(f"""INSERT INTO f SELECT gid, act, encounter, died FROM {read("fights")}
            SEMI JOIN n USING (gid) WHERE room = 'BOSS'""")
    assert con.execute("SELECT count(*) = count(DISTINCT gid) FROM r").fetchone()[0]
    Path(a.out).mkdir(parents=True, exist_ok=True)
    con.execute(f"COPY r TO '{a.out}/runs.parquet'")
    con.execute(f"COPY f TO '{a.out}/fights.parquet'")
    print(con.execute("SELECT took, count(*) FROM r GROUP BY 1").fetchall())


class Cards(Runs):
    def picked(self, option: str, boss: str | None = None) -> dict[str, dict]:
        """As Runs.picked(). The random card needs no correction: it is the average over runs that got it, the three Act 1
        bosses weighted as they are among all runs of that option."""
        import numpy as np

        if option != RANDOM:
            return super().picked(option, boss)
        on = self.took == option
        if boss:
            on &= self.boss == boss
        got = np.asarray(self.runs["choice"], dtype=str)[on]
        b, y = self.boss[on], self.win[on]
        out = {}
        for card in np.unique(got):
            win = var = 0.0
            for x in np.unique(b):
                w, mine = (b == x).mean(), y[(b == x) & (got == card)]
                p = mine.mean()
                win, var = win + w * p, var + w * w * p * (1 - p) / len(mine)
            out[str(card)] = dict(item=str(card), win=100 * win, se=100 * var ** .5, offered=float((got == card).sum()))
        return out

    def by_cost(self, card: str, cost: str) -> dict | None:
        on = (self.took == RARE) & (self.dr == cost)
        return compare(self.shown(card)[on], self.win[on], self.boss[on])


# ---- page ----

def study(D, R: Cards, clone: Path, save) -> list[str]:
    """The study page as markdown lines; save(name, svg) -> image path."""
    import charts
    import tierdraw
    from guidelib import CUTS, TIER_ORDER, num, plus, signed, slug, table, tiers
    from neow_guides import BOSSES, DRAWBACKS, took

    average = 100 * D.rate  # of all games
    kinds = {CHOOSE: "offered", RARE: "offered", RANDOM: "got"}
    data = {}
    for o in SOURCES:
        found = D.inside(kinds[o], o)
        T = tiers(found)
        data[o] = sorted(found, key=lambda r: (TIER_ORDER.index(T[r["item"]]), -r["extra"])), T
    ran = {o: int((R.took == o).sum()) for o in SOURCES}
    for o in SOURCES:  # the two sets of files must cover the same runs
        assert ran[o] == sum(v[0] for (k, t, *_), v in D.sub["runs"].items() if (k, t) == (kinds[o], o)), o
    # a common is offered far more often than an uncommon
    seen = {r["item"]: r["offered"] for r in data[CHOOSE][0]}
    cut = (max(seen.values()) + min(seen.values())) / 2
    rarity = {c: "common" if n > cut else "uncommon" for c, n in seen.items()}
    rares = {r["item"] for r in data[RARE][0]}
    assert sorted(rarity.values()).count("common") == 20 and len(rarity) == 56 and len(rares) == 16
    assert rares == {r["item"] for r in data[RANDOM][0]} and not rares & set(rarity)
    rarity.update({c: "rare" for c in rares})

    label = lambda r: r["item"] + (" (rare)" if r["item"] in rares else "")
    kind = lambda r: rarity[r["item"]]
    name = lambda c: f"[{c}](../cards/{slug(c)}.md)" if slug(c) in D.cards_dir else c

    listed = (CHOOSE, RANDOM)  # one entry per card, both free
    ranked, unsure, skipped = [], [], []
    for o in listed:
        value = R.picked(o)
        for r in data[o][0]:
            e = dict(item=r["item"], source=o, take=None if o == RANDOM else r["take"])
            v = value.get(r["item"])
            if not v:
                skipped.append(e)
            else:
                e.update(win=v["win"], se=v["se"], offered=v["offered"], extra=v["win"] - average)
                (ranked if 2 * e["se"] <= WIDEST else unsure).append(e)
    assert len(ranked) + len(unsure) + len(skipped) == 56 + 16
    assert rares <= {r["item"] for r in ranked}
    ranked.sort(key=lambda r: -r["extra"])
    unsure.sort(key=lambda r: -r["extra"])
    skipped.sort(key=lambda r: r["item"])
    xs = [r["extra"] for r in ranked]
    mean = sum(xs) / len(xs)
    sd = (sum((x - mean) ** 2 for x in xs) / len(xs)) ** .5
    for r in ranked:
        r["tier"] = next(t for t, c in CUTS if (r["extra"] - mean) / sd > c)

    image = f"study-{NAME}.jpg"
    chip = lambda r: (r["item"], f"{kind(r)} · {r['win']:.1f}%", False)
    lines_of = [(t, [chip(r) for r in ranked if r["tier"] == t]) for t, _ in CUTS]
    lines_of = [(t, c) for t, c in lines_of if c]
    lines_of.append(("Too few\nto rank", [(r["item"], f"{kind(r)} · {r['win']:.0f}% ±{2 * r['se']:.0f}", True) for r in unsure]))
    lines_of.append(("Skip", [(r["item"], f"{kind(r)} · {took(r['take'])} picked", True) for r in skipped]))
    tierdraw.COL["Too few\nto rank"] = "#aaaaaa"
    free = {r["item"]: r for r in ranked if r["source"] == RANDOM}
    paid_for = R.picked(RARE)  # rares picked from "choose a rare card", the drawback in the number
    gaps = [free[c]["win"] - v["win"] for c, v in paid_for.items()]
    assert min(gaps) > 0
    span = f"{min(gaps):.1f} to {max(gaps):.1f}"
    tierdraw.draw(str(clone / "images" / image), "Neow: every Ironclad card, one entry each",
                  "Ranked by how often runs that get it from Neow for free go on to beat the Heart. A20 Ironclad.", lines_of,
                  [f"Win rate after getting it from Neow. An average run wins {average:.1f}%.",
                   "Common and uncommon: picked from 'choose a card'. Rare: from 'a random rare card'. Neither costs anything.",
                   f"A rare picked from 'choose a rare card' costs a drawback and scored {span} points lower (see the page).",
                   f"Too few to rank = the range is wider than ±{WIDEST}. Skip = the AI picks it under 5% of the time.",
                   tierdraw.CREDIT], chip_w=206)

    bar_rows, points = [], []
    for r in ranked:
        v, sure = number(r["extra"], r["se"]), abs(r["extra"]) >= 2 * r["se"]
        picks = "" if r["take"] is None else f" Picked {took(r['take'])} of the time."
        tip = (f"{label(r)}: wins {r['win']:.1f}% ±{2 * r['se']:.1f}, {v.full} against an average run, {num(r['offered'])} "
               f"runs.{picks}")
        bar_rows.append((label(r), v, sure, f"{r['win']:.1f}%", tip, "", False))
        if r["source"] == CHOOSE:
            points.append((label(r), 100 * r["take"], v, sure, tip, ""))

    by_boss = {b: {} for b in BOSSES[1]}
    for b in by_boss:
        usual = 100 * D.w[D.boss1 == b].sum() / D.n[D.boss1 == b].sum()
        for o in listed:
            by_boss[b].update({(c, o): dict(r, extra=r["win"] - usual) for c, r in R.picked(o, b).items()})
    boss_grid = [(label(r), [by_boss[b].get((r["item"], r["source"])) for b in BOSSES[1]]) for r in ranked]

    body = [[name(r["item"]), kind(r), r["tier"], f"{r['win']:.1f}%", signed(r["extra"], r["se"]),
             "–" if r["take"] is None else took(r["take"]), num(r["offered"])] for r in ranked]
    body += [[name(r["item"]), kind(r), "Too few", f"{r['win']:.1f}%", signed(r["extra"], r["se"]), took(r["take"]),
              num(r["offered"])] for r in unsure]
    body += [[name(r["item"]), kind(r), "Skip", "–", "–", took(r["take"]), "–"] for r in skipped]

    best = lambda rs, n: ", ".join(f"{r['item']} {r['win']:.1f}%" for r in rs[:n])
    plain = [r for r in ranked if r["source"] == CHOOSE]
    rare_first = [r for r in ranked if r["source"] == RANDOM]
    takes = {r["item"]: r["take"] for r in data[RARE][0]}
    side = []
    for r in rare_first:
        v = paid_for.get(r["item"])
        side.append([name(r["item"]), f"{r['win']:.1f}% ±{2 * r['se']:.1f}",
                     f"{v['win']:.1f}% ±{2 * v['se']:.1f}" if v else "–",
                     f"{v['win'] - r['win']:+.1f}" if v else "–", took(takes[r["item"]])])
    drawn = sorted(paid_for.values(), key=lambda v: -v["win"])
    whole = {o: D.rating(o) for o in SOURCES}

    lines = [f"# {TITLE}", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             f"One tier list of all the Ironclad cards Neow can give on floor 1, one entry per card, from {num(D.games)} games by "
             f"the Apotheosis AI (it wins {100 * D.rate:.1f}% of them). These are that AI's results, not a human's.", "",
             "## The short answer", "",
             f"- **Best five:** " + ", ".join(f"{label(r)} {r['win']:.1f}%" for r in ranked[:5]) + ".",
             f"- **Best common or uncommon:** {best(plain, 5)}.",
             f"- **Paying a drawback for a rare** (\"choose a rare card\"): {best(drawn, 3)}. The same cards did {span} points "
             "[better when given free](#rare-cards-picked-with-a-drawback).",
             f"- An average run wins {100 * D.rate:.1f}%. The percentages are how often runs win after getting the card.", "",
             "## The tier list", "",
             f"![All Ironclad cards from Neow](../images/{image})", "",
             "Every card is ranked by the same thing: **of the runs that get it from Neow without paying anything, how many beat "
             "the Heart.**", "",
             table(["Cards", "Neow option", "How the card is decided"],
                   [["56 common and uncommon", "Choose a card", "pick 1 of 3, or none"],
                    ["16 rare", "A random rare card", "given to you"]]), "",
             "Commons and uncommons are cards the AI chose to take, while a random rare card is forced on it, so the two groups "
             "are not measured in quite the same way.", "",
             "### Ranking", "",
             f"Bars show the difference from an average run, which wins {average:.1f}%.", "",
             f"![Ranking of all cards]({save('all-ranking', charts.bars('Card', bar_rows, 'Win rate', what='Against an average run, per 100'))})", "",
             *charts.details(table(["Card", "Rarity", "Tier", "Win rate", "Against average", "Picked", "Runs that got it"], body).split("\n")), "",
             "### Rare cards picked with a drawback", "",
             "\"Choose a rare card\" lets you pick 1 of 3 rares, but costs a drawback. The same card usually comes out lower that "
             "way. The two numbers come from different runs, so the gap may not be the drawback alone.", "",
             table(["Card", "Free (on the list)", "Picked, with drawback", "Difference", "AI picks it"], side), "",
             "The AI never or almost never picks the cards with a dash.", "",
             "The [detail by source](#detail-by-source) asks a different question, what being *shown* a card is worth, so its "
             "order differs.", "",
             "### Value against how often it is picked", "",
             "Common and uncommon cards. Rares have their pick rate in the table above.", "",
             f"![Value and pick rate]({save('all-taken', charts.scatter('Common and uncommon cards', points, 'takes', True).replace('>Extra wins per 100 runs<', '>Against an average run, per 100<'))})", "",
             "### By the Act 1 boss on the map", "",
             "You can see the boss while you choose. Each column uses a third of the runs, so it is much less certain than the "
             "ranking.", "",
             f"![All cards by Act 1 boss]({save('all-act1-boss', grid('All cards', list(BOSSES[1]), boss_grid, 'Against an average run with that boss', 1, 'Blue = above average, red = below, darker = bigger. Grey = may be average.', left=195))})", "",
             *charts.details(table(["Card", *BOSSES[1]],
                                   [[c, *[signed(x["extra"], x["se"], 1) if x else "–" for x in cells]]
                                    for c, cells in boss_grid]).split("\n")), "",
             "## The three sources", "",
             table(["Neow option", "AI takes it", "Offering it, wins per 100", "Runs", "Took no card"],
                   [[f"[{o[0].upper() + o[1:]}](../neow/{slug(o)}.md)", took(whole[o]["take"]),
                     signed(whole[o]["extra"], whole[o]["se"]), num(ran[o]),
                     "–" if o == RANDOM else f"{100 * R.skipped[R.took == o].mean():.0f}%"] for o in SOURCES]), "",
             "\"Offering it\" compares the option with other options in the same place on Neow's screen. \"Choose a card\" and "
             "\"a random rare card\" share a place; \"choose a rare card\" is in another, so its number cannot be subtracted "
             "from theirs.", "",
             "## How to read the numbers", "",
             "- **Win rate** (the list and the side table): Heart kills per 100 runs that got the card from that Neow option, any "
             "drawback included. Where you pick from three it is corrected for which other cards were on the screen (the three "
             "are random). The random card needs no correction.",
             "- Whether to take that option at all was the AI's choice, made before seeing the cards.",
             "- **Wins per 100** in the detail by source = extra Heart kills per 100 runs *shown* (or given) the card, against "
             "runs that took the same option and saw other cards. The cards are random, so this is a fair comparison.",
             "- 0 is an average card from that source. A minus means worse than the other cards, not worse than nothing.",
             "- **Taken** = how often the AI picked the card when it was one of the three.",
             "- ± = 2 standard errors, about a 95% range. (Brackets) = that range includes zero.", "",
             "## Detail by source", "",
             "Here each card is compared with the other cards of its own source, counting every run that was shown it. The "
             "ranges are smaller, but the sources cannot be compared with each other.", ""]

    for o in SOURCES:
        found, T = data[o]
        Source = o[0].upper() + o[1:]
        key = slug(o)
        given = o == RANDOM
        order = sorted(found, key=lambda r: -r["extra"])
        bar_rows, points = [], []
        for r in order:
            v, sure = number(r["extra"], r["se"]), abs(r["extra"]) >= 2 * r["se"]
            tail = f"{num(r['offered'])} runs" if given else took(r["take"])
            tip = (f"{r['item']}: {v.full} wins per 100, " +
                   (f"given in {num(r['offered'])} runs" if given else f"taken {took(r['take'])}, shown in {num(r['offered'])} runs"))
            bar_rows.append((r["item"], v, sure, tail, tip, "", False))
            points.append((r["item"], 100 * r["take"], v, sure, tip, ""))
        boss = {b: {r["item"]: r for r in D.inside(kinds[o], o, b)} for b in BOSSES[1]}
        boss_cells = [(r["item"], [boss[b].get(r["item"]) for b in BOSSES[1]]) for r in order]
        fights = [(r["item"], [R.deaths(o, r["item"], act) for act in (1, 2, 3, 4)]) for r in order]
        lines += [f"### {Source}", "",
                  f"[{Source}](../neow/{key}.md): {len(found)} cards, {num(ran[o])} runs.", "",
                  f"#### {Source}: ranking", "",
                  f"![{Source} ranking]({save(key + '-ranking', charts.bars('Card', bar_rows, 'Runs' if given else 'Taken'))})", "",
                  *charts.details(table(["Card", "Tier", "Wins per 100"] + ([] if given else ["Taken"]) + ["n shown"],
                                        [[r["item"], T[r["item"]], signed(r["extra"], r["se"])]
                                         + ([] if given else [took(r["take"])]) + [num(r["offered"])] for r in found]).split("\n")), "",
                  *([] if given else
                    [f"#### {Source}: value against how often it is taken", "",
                     "The AI's favourites should sit top right. A card taken often but scoring low is one it may overrate.", "",
                     f"![{Source}: value and take rate]({save(key + '-taken', charts.scatter(Source, points, 'takes', True))})", ""]),
                  f"#### {Source}: by the Act 1 boss", "",
                  "Each column uses only runs with that boss, so it is about 1.7 times less certain than the ranking.", "",
                  f"![{Source} by Act 1 boss]({save(key + '-act1-boss', grid(Source, list(BOSSES[1]), boss_cells, 'Wins per 100, by Act 1 boss'))})", "",
                  *charts.details(table(["Card", *BOSSES[1]],
                                        [[c, *[signed(x["extra"], x["se"]) if x else "–" for x in cells]]
                                         for c, cells in boss_cells]).split("\n")), "",
                  f"#### {Source}: in the boss fights", "",
                  "Deaths avoided per 100 boss fights with the card shown, among runs that reached that fight. Plus is good.", "",
                  f"![{Source} boss fights]({save(key + '-boss-fights', grid(Source, ['Act 1', 'Act 2', 'Act 3', 'Heart'], fights, 'Deaths avoided per 100 fights'))})", "",
                  *charts.details(table(["Card", "Act 1", "Act 2", "Act 3", "Heart"],
                                        [[c, *[signed(x["extra"], x["se"]) if x else "–" for x in cells]]
                                         for c, cells in fights]).split("\n")), ""]

    cost_rows, cost_bars = [], []
    for cost in DRAWBACKS:
        r = D.rating(RARE, drawback=cost)
        on = (R.took == RARE) & (R.dr == cost)
        if not r:
            continue
        share = took(r["take"])
        cost_rows.append([cost[0].upper() + cost[1:], signed(r["extra"], r["se"]), share, num(r["offered"]), num(on.sum())])
        v = number(r["extra"], r["se"])
        cost_bars.append((cost[0].upper() + cost[1:], v, abs(r["extra"]) >= 2 * r["se"], share,
                          f"{cost}: {v.full} wins per 100, taken {share}, offered {num(r['offered'])} times", "", False))
    enough = {c: int(((R.took == RARE) & (R.dr == c)).sum()) for c in DRAWBACKS}
    paid = [c for c in DRAWBACKS if enough[c] >= 1000]
    short_of = {"lose 10% max HP": "-10% max HP", "take 30% damage": "30% damage", "lose all gold": "Lose all gold",
                "a curse": "A curse"}
    cost_grid = [(r["item"], [R.by_cost(r["item"], c) for c in paid])
                 for r in sorted(data[RARE][0], key=lambda r: -r["extra"])]
    short = [short_of[c] for c in paid]
    lines += ["## What the drawback costs", "",
              "A picked rare card is never free. Below, \"choose a rare card\" is compared with the other bonuses that carry "
              "the same drawback: a minus means the other bonuses did better on average.", "",
              f"![The rare option by drawback]({save('drawbacks', charts.bars('Drawback', cost_bars, 'AI takes it', what='Extra wins per 100 runs offered'))})", "",
              *charts.details(table(["Drawback", "Wins per 100", "AI takes it", "n offered", "Runs that took it"], cost_rows)
                              .split("\n")), "",
              *[f"The AI paid {c} for a rare card in only {num(enough[c])} runs, too few to show card by card."
                for c in DRAWBACKS if c not in paid], "",
              "Does a good card stay good whatever you paid? Each card against the other rare cards, among runs that paid that "
              "drawback:", "",
              f"![Rare cards by drawback]({save('rare-by-drawback', grid('Rare cards', short, cost_grid, 'Wins per 100, by what was paid'))})", "",
              *charts.details(table(["Card", *short], [[c, *[signed(x["extra"], x["se"]) if x else "–" for x in cells]]
                                                       for c, cells in cost_grid]).split("\n")), "",
              "## What is not on this list", "",
              "- **Transform** (one or two cards): you give up cards of your choice at the same time, so the new card's value "
              "cannot be told apart from the removal. See [Transform a card](../neow/transform-a-card.md) and "
              "[Transform two cards](../neow/transform-two-cards.md).",
              "- **Colorless cards** have their [own study](neow-colorless.md).",
              "- Cards you get later in the run: see the [tier lists](../tier-lists/README.md).", "",
              "## Limits", "",
              "- Which option to take was the AI's choice. The numbers hold for how this AI plays, after taking that option. The "
              "three sources are taken by different runs, so small gaps between sources may come from that.",
              "- The correction for the two \"choose\" sources assumes a card left on the screen does nothing and that a pick is "
              "worth the same whatever the other two cards were.",
              "- A card picked only when the other two are bad (a low pick rate) is measured on those screens only.",
              "- The AI rarely takes \"choose a card\", so uncommon cards have the fewest runs. That is why many are not ranked.",
              "- With this many cards and splits, a few small differences will be luck.", "",
              "## How this was counted", "",
              "Neow's four options and the three cards on the choice screen were rebuilt for every game by replaying it from "
              "its seed. For the \"choose\" sources the estimate is two-stage least squares: the cards shown are the instruments, "
              "the card picked (or none) is what they move, within the same drawback and Act 1 boss. For the random card it is "
              "the win rate of the runs that got it, with the three bosses weighted as in all runs that took the option. Code: "
              "[neow_cards_study.py](../code/neow_cards_study.py)."]
    return lines


def build(a) -> None:
    clone = Path(a.clone).resolve()
    sys.path.append(str(clone / "code"))  # tierdraw.py
    import charts
    from neow_guides import Data

    D, R = Data(a.sums, a.subs, str(clone / "cards")), Cards(a.rows)
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*.svg"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    lines = study(D, R, clone, save)

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target in ("README.md", "neow-colorless.md"):
            return target[:-3] + ".html"
        if target.startswith("../neow/"):
            return target.replace(".md", ".html")
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")
    html_lines = []  # the Pages copy carries its charts inline, for the hover
    for line in "\n".join(lines).split("\n"):
        if line.startswith("![") and "](charts/" in line:
            line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
        html_lines.append(line)
    page = charts.to_html(html_lines, href, TITLE)
    for head, ident in (("Detail by source", "detail-by-source"),
                        ("Rare cards picked with a drawback", "rare-cards-picked-with-a-drawback"),):
        for h in ("h2", "h3"):
            page = page.replace(f"<{h}>{head}<", f'<{h} id="{ident}">{head}<')
    charts.write(clone / "docs" / "studies" / f"{NAME}.html", page)

    # the lists of studies and the front pages: add this one, keep the others as they are
    index = clone / "studies" / "README.md"
    if f"({NAME}.md)" not in index.read_text(encoding="utf-8"):
        charts.write(index, index.read_text(encoding="utf-8").rstrip() + "\n" + BLURB + "\n")
    edit(clone / "docs" / "studies" / "README.html", "</li></ul>",
         f'</li><li><strong><a href="{NAME}.html">{TITLE}</a></strong>: one tier list of all the Ironclad cards Neow can give '
         "on floor 1, from every source.</li></ul>", f"{NAME}.html")
    edit(clone / "README.md", "First: which colorless card to take from Neow.",
         f"First: which colorless card to take from Neow. Also: [which Ironclad card](studies/{NAME}.md) Neow can give is best.",
         f"studies/{NAME}.md")
    edit(clone / "docs" / "index.html", "which colorless card to take from Neow",
         f'which colorless card to take from Neow, <a href="studies/{NAME}.html">which Ironclad card from Neow is best</a>',
         f"studies/{NAME}.html")
    shutil.copyfile(HERE / "neow_cards_study.py", clone / "code" / "neow_cards_study.py")
    edit(clone / "code" / "README.md", "## Differences from the images in this repo", """## Ad-hoc study: Neow's Ironclad cards

Needs steps 2 and 7.

```
python neow_cards_study.py rows --options work/neow --index index --out work/neowcards
python neow_extract.py subs --options work/neow --index index --out work/neow_subs.pkl
python neow_cards_study.py build .. --rows work/neowcards --sums work/neow_sums.pkl --subs work/neow_subs.pkl
```

## Differences from the images in this repo""", "## Ad-hoc study: Neow's Ironclad cards")
    print(f"built studies/{NAME}.md")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rows")
    r.add_argument("--options", default="work/neow")
    r.add_argument("--index", default="index")
    r.add_argument("--out", default="work/neowcards")
    r.add_argument("--threads", type=int, default=2)
    r.add_argument("--memory", default="2GB")
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--rows", default="work/neowcards")
    b.add_argument("--sums", default="work/neow_sums.pkl")
    b.add_argument("--subs", default="work/neow_subs.pkl")
    a = ap.parse_args()
    {"rows": rows, "build": build}[a.cmd](a)


if __name__ == "__main__":
    main()
