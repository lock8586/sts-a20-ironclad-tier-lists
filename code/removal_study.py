"""STS-70, ad-hoc study: the deck holds Clumsy and there is a card removal. Remove a Strike, or the Clumsy? Writes the
study into studies/ (and its Pages copy) of a clone of the public repo. Does not commit or push.

    # what the AI removes, by the curse held: removal_curses.py
    python removal_study.py build <clone> --curses curses.json
    # with the forced test (removal_games.py find, then run), which adds "Playing both choices out"
    python removal_study.py build <clone> --curses curses.json --sites work/sites --pairs work/pairs

The first part counts what the AI chose. The second plays every situation twice from the same position, once per choice;
its differences are "Clumsy removed" minus "Strike removed": plus means removing Clumsy was better.
"""
from __future__ import annotations

import argparse
import json
import shutil
from collections import Counter
from pathlib import Path

import numpy as np
import polars as pl

import charts
from guidelib import num, plus, signed, slug, table

HERE = Path(__file__).resolve().parent
NAME = "clumsy-or-strike"
ACTS = (1, 2, 3, 4)
COLUMNS = ["Act 1", "Act 2", "Act 3", "Act 4", "All"]
SOURCES = {"SHOP": "In a shop", "EVENT": "At an event", "CAMPFIRE": "At a campfire (Peace Pipe)"}
LEAST = 200  # fewer situations than this: no number
PAGES: dict[str, set[str]] = {"cards": set(), "relics": set()}  # names with a guide page in the clone


def load(sites: str, pairs: str) -> tuple[pl.DataFrame, pl.DataFrame]:
    """(every situation found, the situations played with both results and a weight)."""
    every = pl.read_parquet(f"{sites}/*.parquet")
    d = pl.read_parquet(f"{pairs}/*.parquet").unique(["gid", "t"]).join(every, on=["gid", "t", "act"])
    pop = dict(every.group_by("act").len().iter_rows())
    got = dict(d.group_by("act").len().iter_rows())
    # the same number is played in each act, so a mix of acts counts each act as often as it comes up
    d = d.with_columns(pl.col("act").replace_strict({a: pop[a] / got[a] for a in got}, return_dtype=pl.Float64).alias("weight"),
                       (pl.col("win_clumsy").cast(pl.Float64) - pl.col("win_strike").cast(pl.Float64)).alias("d_win"),
                       (pl.col("act_hp_clumsy") - pl.col("act_hp_strike")).cast(pl.Float64).alias("d_hp"))
    return every, d


def mean(d: pl.DataFrame, column: str, scale: float = 1.0) -> dict | None:
    """Weighted mean of a column with its standard error, clustered by game (one game can hold several situations)."""
    if d.height < LEAST:
        return None
    w, y = d["weight"].to_numpy(), d[column].to_numpy() * scale
    m = float((w * y).sum() / w.sum())
    _, g = np.unique(d["gid"].to_numpy(), return_inverse=True)
    e = np.bincount(g, w * (y - m))
    se = float(np.sqrt((e ** 2).sum()) / w.sum())
    return dict(extra=m, se=se, offered=d.height)


def number(r: dict, digits: int = 2) -> charts.Num:
    v = charts.Num(r["extra"])
    v.text, v.err = plus(r["extra"], digits), 2 * r["se"]
    v.full = f"{v.text} ±{v.err:.{digits}f}"
    return v


def sure(r: dict) -> bool:
    return abs(r["extra"]) >= 2 * r["se"]


def cell(r: dict | None, digits: int = 2) -> str:
    return signed(r["extra"], r["se"], digits) if r else "–"


def grid(name: str, lines: list[tuple], what: str) -> str:
    """One coloured box per row and act. lines: (label, [result or None per column]). Grey = may be no difference."""
    left, top = 232, 58
    cw = (charts.W - 16 - left) / len(COLUMNS)
    big = max((abs(r["extra"]) for _, cells in lines for r in cells if r and sure(r)), default=1)
    body = [charts.text(16, 22, name, "head"), charts.text(charts.W - 16, 22, what, "dim small", "end")]
    body += [charts.text(left + cw * (k + .5), 46, c, "small", "middle") for k, c in enumerate(COLUMNS)]
    y = top
    for label, cells in lines:
        body.append(charts.text(16, y + 19, label))
        for k, r in enumerate(cells):
            x = left + cw * k
            if not r:
                body.append(charts.text(x + cw / 2, y + 19, "–", "dim", "middle"))
                continue
            cls = "unsure" if not sure(r) else "pos" if r["extra"] >= 0 else "neg"
            alpha = .28 if not sure(r) else .22 + .4 * min(abs(r["extra"]) / big, 1)
            tip = f"{label}, {COLUMNS[k]}: {plus(r['extra'])} ±{2 * r['se']:.2f} wins per 100, {r['offered']:,} situations"
            body.append(f'<g class="mark"><title>{charts.esc(tip)}</title><rect class="{cls}" x="{x + 2:.1f}" y="{y + 2}" '
                        f'width="{cw - 4:.1f}" height="24" rx="4" opacity="{alpha:.2f}"/>'
                        + charts.text(x + cw / 2, y + 19, plus(r["extra"]), "num", "middle") + "</g>")
        y += 28
    body += [charts.text(16, y + 22, "Blue = remove Clumsy, red = remove Strike, grey = may be no difference.", "dim small")]
    return charts.svg(y + 34, body, f"{name}: {what}")


def cut(d: pl.DataFrame, rows: list[tuple]) -> list[tuple]:
    """rows: (label, polars filter) -> (label, [win difference per act and for all])."""
    out = []
    for label, on in rows:
        part = d.filter(on)
        cells = [mean(part.filter(pl.col("act") == a), "d_win", 100) for a in ACTS] + [mean(part, "d_win", 100)]
        if any(cells):
            out.append((label, cells))
    return out


def linked(label: str) -> str:
    """"With Feel No Pain" -> the same with a link to the card's or relic's guide."""
    if not label.startswith("With "):
        return label
    for folder in ("cards", "relics"):
        if label[5:] in PAGES[folder]:
            return f"With [{label[5:]}](../{folder}/{slug(label[5:])}.md)"
    return label


def cut_table(d: pl.DataFrame, head: str, rows: list[tuple]) -> list[str]:
    body = []
    for label, on in rows:
        for a in (*ACTS, None):
            part = d.filter(on if a is None else on & (pl.col("act") == a))
            win, hp = mean(part, "d_win", 100), mean(part, "d_hp")
            if win:
                body.append([linked(label), f"Act {a}" if a else "All", cell(win), cell(hp, 2), num(part.height)])
    return charts.details(table([head, "Act", "Wins per 100", "HP", "Situations"], body).split("\n"))


def has(card: str):
    return pl.col("deck").list.eval(pl.element().str.replace(r"\+\d*$", "") == card).list.any()


def relic(name: str):
    return pl.col("relics").list.contains(name)


def forced(every: pl.DataFrame, d: pl.DataFrame, save) -> list[str]:
    """The section on the forced test; its own headings are one level down."""
    d = d.with_columns(
        pl.col("deck").list.len().alias("size"),
        pl.col("deck").list.eval(pl.element().str.replace(r"\+\d*$", "") == "Strike").list.sum().alias("strikes"),
        (pl.col("hp") / pl.col("max_hp")).alias("health"))

    # ---- headline, by act
    acts = []
    for a in (*ACTS, None):
        part = d if a is None else d.filter(pl.col("act") == a)
        chose = Counter(dict((every if a is None else every.filter(pl.col("act") == a)).group_by("chose").len().iter_rows()))
        acts.append(dict(label=f"Act {a}" if a else "All acts", n=part.height, pop=sum(chose.values()), chose=chose,
                         strike=mean(part, "win_strike", 100), clumsy=mean(part, "win_clumsy", 100),
                         win=mean(part, "d_win", 100), hp=mean(part, "d_hp"),
                         differ=100 * float((part["d_win"] != 0).mean())))

    def bar_rows(key: str, unit: str) -> list[tuple]:
        return [(x["label"], number(x[key]), sure(x[key]), num(x["n"]),
                 f"{x['label']}: {number(x[key]).full} {unit} with Clumsy removed instead of a Strike, {x['n']:,} situations",
                 "", x["label"] == "All acts") for x in acts]

    # ---- the cuts
    where = [(v, pl.col("source") == k) for k, v in SOURCES.items()]
    sizes = [("Deck of 14 or fewer", pl.col("size") <= 14), ("Deck of 15-19", pl.col("size").is_between(15, 19)),
             ("Deck of 20-24", pl.col("size").is_between(20, 24)), ("Deck of 25-29", pl.col("size").is_between(25, 29)),
             ("Deck of 30 or more", pl.col("size") >= 30)]
    strikes = [(f"{k} Strike{'s' if k > 1 else ''} left", pl.col("strikes") == k) for k in (1, 2, 3, 4)]
    strikes.append(("5 or more Strikes", pl.col("strikes") >= 5))
    health = [("HP under 50%", pl.col("health") < .5), ("HP 50-79%", (pl.col("health") >= .5) & (pl.col("health") < .8)),
              ("HP 80% or more", pl.col("health") >= .8)]
    exhaust = [(f"With {c}", has(c)) for c in ("Feel No Pain", "Dark Embrace", "Corruption", "Second Wind", "Fire Breathing")]
    exhaust += [(f"With {r}", relic(r)) for r in ("Dead Branch", "Du-Vu Doll", "Blue Candle")]
    strike_cards = [(f"With {c}", has(c)) for c in ("Perfected Strike",)] + [("With Strike Dummy", relic("Strike Dummy"))]
    plain = [("None of the above", ~pl.any_horizontal([f for _, f in exhaust + strike_cards]))]
    combo = plain + exhaust + strike_cards

    # ---- bosses
    boss_rows, boss_table = [], []
    for a in (1, 2, 3):
        part = d.filter(pl.col("act") == a)
        for k, boss in enumerate(sorted(x for x in part["boss"].unique().to_list() if x)):
            sub = part.filter(pl.col("boss") == boss)
            win, hp = mean(sub, "d_win", 100), mean(sub, "d_hp")
            if not win:
                continue
            boss_rows.append((f"Act {a}: {boss}", number(win), sure(win), num(sub.height),
                              f"{boss}: {number(win).full} wins per 100, {sub.height:,} situations", "", k == 0 and a > 1))
            boss_table.append([f"Act {a}", boss, cell(win), cell(hp), num(sub.height)])

    total = acts[-1]
    lines = ["## Playing both choices out", "",
             "What the AI chooses is not proof of what wins. So here both choices are played out from the same position.", "",
             "## By act", "",
             "Plus means removing **Clumsy** was better, minus means removing a **Strike** was better.", "",
             f"![Heart wins by act]({save('by-act-wins', charts.bars('Act of the removal', bar_rows('win', 'Heart wins per 100 runs'), 'Situations', what='Heart wins per 100 runs'))})", "",
             f"![HP by act]({save('by-act-hp', charts.bars('Act of the removal', bar_rows('hp', 'HP'), 'Situations', what='HP left at the end of the act'))})", "",
             *charts.details(table(["Act", "Wins: Strike removed", "Wins: Clumsy removed", "Difference", "HP difference", "Situations"],
                                   [[x["label"], f"{x['strike']['extra']:.2f}%", f"{x['clumsy']['extra']:.2f}%", cell(x["win"]),
                                     cell(x["hp"]), num(x["n"])] for x in acts]).split("\n")), "",
             "HP is counted after the act's boss and before the heal; a run that dies earlier counts as 0.", "",
             "## Where the removal happens", "",
             f"![By place]({save('where', grid('Where', cut(d, where), 'Heart wins per 100'))})", "",
             *cut_table(d, "Where", where), "",
             "## Deck size", "",
             f"![By deck size]({save('deck-size', grid('Deck size', cut(d, sizes), 'Heart wins per 100'))})", "",
             *cut_table(d, "Deck size", sizes), "",
             "## Strikes left", "",
             "Counting the one that would be removed.", "",
             f"![By Strikes left]({save('strikes', grid('Strikes in the deck', cut(d, strikes), 'Heart wins per 100'))})", "",
             *cut_table(d, "Strikes", strikes), "",
             "## HP at the removal", "",
             f"![By HP]({save('hp', grid('HP at the removal', cut(d, health), 'Heart wins per 100'))})", "",
             *cut_table(d, "HP", health), "",
             "## Cards and relics that change the answer", "",
             "Clumsy is Ethereal: unplayed, it exhausts at the end of the turn, which triggers anything that reacts to "
             "exhaust. A row needs 200 situations in a box; rarer combinations show as –.", "",
             f"![By cards and relics]({save('combos', grid('Also in the deck', cut(d, combo), 'Heart wins per 100'))})", "",
             *cut_table(d, "Also in the deck", combo), "",
             "## Against the act's boss", "",
             "The boss is shown on the map, so you know it when you choose.", "",
             f"![By boss]({save('boss', charts.bars('Boss of the act', boss_rows, 'Situations', what='Heart wins per 100 runs'))})", "",
             *charts.details(table(["Act", "Boss", "Wins per 100", "HP", "Situations"], boss_table).split("\n")), ""]

    orig = {c: every.filter(pl.col("chose") == c) for c in ("Strike", "Clumsy")}
    same = [d.filter(pl.col("chose") == c) for c in ("Strike", "Clumsy")]
    agree = sum((x[f"win_{c}"] == x["orig_win"]).sum() for c, x in zip(("strike", "clumsy"), same)) / sum(x.height for x in same)
    lines += ["## How this was tested", "",
              "The published games were played by a public network that always takes its top choice, and each game can be "
              "rebuilt exactly from its seed. For each situation:", "",
              "1. Replay the published game up to the removal, with the deck holding Clumsy and at least one Strike.",
              "2. Make two copies. Remove a Strike in one and Clumsy in the other.",
              "3. Let the same network play both to the end.", "",
              f"{num(d.height)} situations were played, drawn at random from the {num(every.height)} found, about the same "
              "number from each act. The \"All\" numbers weight the acts by how often they come up.", "",
              f"As a check, the copy that makes the same choice as the published game ends the same way (win or loss) "
              f"{100 * agree:.1f}% of the time.", "",
              f"The two copies part ways at once, so single runs differ a lot: the result changed in {total['differ']:.1f}% of "
              "situations. Only the average over many is meaningful. The network rarely removes Clumsy, so it has less "
              "practice with what follows than with keeping it. With many splits, a few small differences will be luck.", ""]
    for x in acts:
        print(f"{x['label']:9} n={x['n']:6} strike {x['strike']['extra']:.3f} clumsy {x['clumsy']['extra']:.3f} "
              f"win {cell(x['win'])} hp {cell(x['hp'])} differ {x['differ']:.1f}%")
    for label, rows in (("where", where), ("size", sizes), ("strikes", strikes), ("hp", health), ("combo", combo)):
        print(f"--- {label}")
        for name, cells in cut(d, rows):
            print(f"{name:30}", " | ".join(cell(c) + (f" n={c['offered']}" if c else "") for c in cells))
    print("--- boss", *[" ".join(r) for r in boss_table], sep="\n")
    print(f"agree {agree:.4f}")
    head = lines.index("## By act")
    return lines[:head] + [("#" + x if x.startswith("## ") else x) for x in lines[head:]]


# ---- what the AI removes, by the curse in the deck ----

def shares(t: dict, curse: str, act: int, of: str) -> dict | None:
    """Share (0-100) of removals that took a Strike ("strike") or the curse ("curse"), with its standard error,
    clustered by game."""
    v = t.get(f"{curse}|{act}")
    if not v:
        return None
    n, n2, ks, ks2, nks, kc, kc2, nkc, games = v
    k, k2, nk = (ks, ks2, nks) if of == "strike" else (kc, kc2, nkc)
    p = k / n
    return dict(p=100 * p, se=100 * max(k2 - 2 * p * nk + p * p * n2, 0) ** .5 / n, n=n)


def percent(x: float) -> str:
    digits = 2 if 0 < x < 1 or 99 < x < 100 else 1
    return f"{x:.{digits}f}%"


def ranged(r: dict) -> str:
    return f"{percent(r['p'])} ±{2 * r['se']:.{2 if 2 * r['se'] < 1 else 1}f}"


def share_bars(name: str, rows: list[tuple], what: str) -> str:
    """rows: (label, share, gap above)."""
    data = []
    for label, r, gap in rows:
        v = charts.Num(r["p"])
        v.text, v.err, v.full = percent(r["p"]), 2 * r["se"], ranged(r)
        data.append((label, v, True, num(r["n"]), f"{label}: {v.full}, {r['n']:,} removals", "", gap))
    return charts.bars(name, data, "Removals", domain=[0, 100], what=what)


def heat(name: str, lines: list[tuple], what: str) -> str:
    """One box per curse and act, darker = a higher share."""
    left, top = 170, 58
    cw = (charts.W - 16 - left) / 4
    body = [charts.text(16, 22, name, "head"), charts.text(charts.W - 16, 22, what, "dim small", "end")]
    body += [charts.text(left + cw * (a - .5), 46, f"Act {a}", "small", "middle") for a in ACTS]
    y = top
    for label, cells in lines:
        body.append(charts.text(16, y + 19, label))
        for k, r in enumerate(cells):
            x = left + cw * k
            if not r:
                body.append(charts.text(x + cw / 2, y + 19, "–", "dim", "middle"))
                continue
            tip = f"{label}, Act {k + 1}: {ranged(r)}, {r['n']:,} removals"
            body.append(f'<g class="mark"><title>{charts.esc(tip)}</title><rect class="pos" x="{x + 2:.1f}" y="{y + 2}" '
                        f'width="{cw - 4:.1f}" height="24" rx="4" opacity="{.06 + .5 * r["p"] / 100:.2f}"/>'
                        + charts.text(x + cw / 2, y + 19, percent(r["p"]), "num", "middle") + "</g>")
        y += 28
    return charts.svg(y + 10, body, f"{name}: {what}")


def chosen(t: dict, save, tested: bool) -> tuple[list[str], list[str]]:
    """-> (the short answer's points, the section's lines)."""
    curses = sorted({k.split("|")[0] for k in t} - {"", "2+"}, key=lambda c: shares(t, c, 0, "curse")["p"])
    cl, base, took = shares(t, "Clumsy", 0, "curse"), shares(t, "", 0, "strike"), shares(t, "Clumsy", 0, "strike")
    others = [shares(t, c, 0, "curse")["p"] for c in curses if c != "Clumsy"]
    points = [f"- **The AI almost never removes Clumsy:** {percent(cl['p'])} of the removals where it could have taken a "
              f"Strike instead. Every other curse is removed far more often, from {percent(min(others))} to "
              f"{percent(max(others))} of the time.",
              f"- With Clumsy in the deck it removes a Strike {percent(took['p'])} of the time, about as often as with no "
              f"curse at all ({percent(base['p'])}). It treats Clumsy almost as if it were not there."]
    by_act = []
    for a in ACTS:
        by_act += [(f"Act {a}, no curse", shares(t, "", a, "strike"), a > 1),
                   (f"Act {a}, Clumsy", shares(t, "Clumsy", a, "strike"), False)]
    body = [[c, ranged(shares(t, c, 0, "curse")), ranged(shares(t, c, 0, "strike")),
             percent(100 - shares(t, c, 0, "curse")["p"] - shares(t, c, 0, "strike")["p"]), num(shares(t, c, 0, "curse")["n"])]
            for c in curses]
    body.append(["No curse", "–", ranged(base), percent(100 - base["p"]), num(base["n"])])
    acts = [[c, *[ranged(shares(t, c, a, "curse")) for a in ACTS]] for c in curses]
    lines = ["## Clumsy against the other curses", "",
             "Every removal in the 5,000,000 games where at least one Strike could have been taken and the deck held one "
             "removable curse (or none). What did the AI take?", "",
             "### How often it removes the curse", "",
             f"![How often the curse is removed]({save('curse-removed', share_bars('Only curse in the deck', [(c, shares(t, c, 0, 'curse'), False) for c in reversed(curses)], 'Removes the curse'))})", "",
             "### How often it removes a Strike instead", "",
             f"![How often a Strike is removed]({save('strike-removed', share_bars('Only curse in the deck', [(c, shares(t, c, 0, 'strike'), False) for c in curses] + [('No curse', base, True)], 'Removes a Strike'))})", "",
             *charts.details(table(["Curse", "Removes the curse", "Removes a Strike", "Something else", "Removals"], body).split("\n")), "",
             "### By act", "",
             "How often the curse is removed.", "",
             f"![Curse removal by act]({save('curse-by-act', heat('Only curse in the deck', [(c, [shares(t, c, a, 'curse') for a in ACTS]) for c in reversed(curses)], 'Removes the curse'))})", "",
             *charts.details(table(["Curse", "Act 1", "Act 2", "Act 3", "Act 4"], acts).split("\n")), "",
             "### A Strike: with Clumsy and without", "",
             "How often a Strike is removed, act by act.", "",
             f"![Strike removal with and without Clumsy]({save('strike-clumsy-by-act', share_bars('Deck', by_act, 'Removes a Strike'))})", ""]
    return points, lines


def study_page(t: dict, sites: str | None, pairs: str | None, save) -> list[str]:
    points, lines = chosen(t, save, bool(pairs))
    test = []
    if pairs:
        every, d = load(sites, pairs)
        test = forced(every, d, save)
    said = HERE / "removal_answer.md"  # what the forced test showed, written after reading it
    points += said.read_text(encoding="utf-8").strip().split("\n") if pairs and said.exists() else []
    if not pairs:
        points += ["- So the AI's answer is **remove the Strike**. That is what it chooses, not yet proof of what wins: a test "
                   "that plays both choices out from the same position is running, and will be added here."]
    out = ["# Clumsy or a Strike: which should you remove?", "",
           "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
           *([] if pairs else ["**Preliminary.**", ""]),
           "Your deck holds the curse Clumsy and a [Strike](../cards/strike.md), and you get to remove a card. These are one "
           "AI's results, from 5,000,000 games, not a human's.", "",
           "## The short answer", "", *points, "", *lines, *test,
           "## Limits", "",
           "- The first part shows what this AI prefers. Its habit can be wrong, and a rate does not say how many wins the "
           "choice is worth.",
           "- Clumsy is Ethereal: unplayed, it exhausts by itself at the end of the turn. Most other curses do not.",
           "- Removing Parasite costs 3 Max HP, which is one reason to leave it.",
           "- Rows count decks whose only removable curse is that one. Curses that cannot be removed do not count.",
           "- Relics that remove two cards at once (Empty Cage) and the Neow removal are left out.",
           "- ± = 2 standard errors, about a 95% range. With this many removals most ranges are too small to see.", "",
           "## How this was counted", "",
           "Code: [removal_curses.py](../code/removal_curses.py) counts the removals"
           + (", [removal_games.py](../code/removal_games.py) plays both choices" if pairs else "")
           + ", [removal_study.py](../code/removal_study.py) makes this page."]
    return out


def build(a) -> None:
    import colorless_study  # the shared index of the studies

    clone = Path(a.clone)
    for folder in PAGES:
        for f in (clone / folder).glob("*.md"):
            PAGES[folder].add(f.read_text(encoding="utf-8").split("\n")[0].lstrip("# ").strip())
    charts_dir = clone / "studies" / "charts"
    for f in charts_dir.glob(f"{NAME}-*"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(charts_dir / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    lines = study_page(json.loads(Path(a.curses).read_text(encoding="utf-8")), a.sites, a.pairs, save)
    pages = {NAME: lines, "README": colorless_study.INDEX}

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target in {f"{n}.md" for n in (*pages, colorless_study.NAME)} or target.startswith(("../cards/", "../relics/")):
            return target.replace(".md", ".html")
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    for name, page in pages.items():
        text = "\n".join(page).rstrip() + "\n"
        charts.write(clone / "studies" / f"{name}.md", text)
        html_lines = []  # the Pages copy carries its charts inline, for the hover
        for line in text.split("\n"):
            if line.startswith("![") and "](charts/" in line:
                line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
            html_lines.append(line)
        charts.write(clone / "docs" / "studies" / f"{name}.html", charts.to_html(html_lines, href, page[0].lstrip("# ")))
    for f in ("removal_curses.py", "removal_games.py", "removal_study.py", "colorless_study.py"):
        shutil.copyfile(HERE / f, clone / "code" / f)
    colorless_study.edit(clone / "code" / "README.md", "## Differences from the images in this repo", """## Ad-hoc study: Clumsy or a Strike

The counts need steps 1 and 2 (the raw games and their index).

```
python removal_curses.py index > curses.json
python removal_study.py build .. --curses curses.json
```

The forced test also needs a GPU, PyTorch and `python/` from the
[Apotheosis repository](https://github.com/StS-Apotheosis/Apotheosis) at v1.2.0 with its `pi3c10.pt` network.

```
python removal_games.py find --data data --index index --out work/sites
python removal_games.py run --data data --sites work/sites --ckpt pi3c10.pt --out work/pairs
python removal_study.py build .. --curses curses.json --sites work/sites --pairs work/pairs
```

## Differences from the images in this repo""", "## Ad-hoc study: Clumsy")
    print(f"{len(pages)} pages -> {clone / 'studies'} and {clone / 'docs' / 'studies'}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--curses", required=True)
    b.add_argument("--sites")
    b.add_argument("--pairs")
    a = ap.parse_args()
    build(a)


if __name__ == "__main__":
    main()
