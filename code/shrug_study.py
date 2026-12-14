"""STS-80, the ad-hoc study "Shrug It Off with Corruption: can you have too many?" (CW-12).

    # where the games are (needs polars; then duckdb): every number on the page
    python shrug_study.py games --runs work/runs --out shrug_games.json       # games of shrug_games.py
    python shrug_study.py cells --cells work/cells --out shrug_cells.json     # sums of shrug_cells.py
    # anywhere (standard library): the page into studies/ and docs/studies/ of a clone of the public repo
    python shrug_study.py build <clone>

Does not commit or push.
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "shrug-it-off-corruption"
TITLE = "Shrug It Off with Corruption: can you have too many?"
TEASER = "the same positions played on with 0 to 8 extra copies, with and without Corruption."
ARMS = (0, 1, 2, 4, 8)


# ---- sums ----

def games(a) -> None:
    import shrug_stats

    g = shrug_stats.load(a.runs)
    out: dict = {"positions": g.select("gid", "t").n_unique(), "games": g.height, "sides": {}}
    for corr, side in ((True, "corr"), (False, "plain")):
        part = g.filter(g["corr"] == corr)
        S: dict = {"positions": part.height // len(ARMS), "arms": {}, "held": {}}
        for value in ("win", "lost", "turns6"):
            for row in shrug_stats.table(part, ["corr"], value).iter_rows(named=True):
                S["arms"].setdefault(str(row["extra"]), {})[value] = [row["mean"], row["diff"], row["ci"], row["n"]]
            for row in shrug_stats.table(part, ["held"], value).iter_rows(named=True):
                S["held"].setdefault(str(row["held"]), {}).setdefault(str(row["extra"]), {})[value] = [
                    row["mean"], row["diff"], row["ci"], row["n"]]
        out["sides"][side] = S
    Path(a.out).write_text(json.dumps(out, indent=1), encoding="utf-8")


def cells(a) -> None:
    import duckdb
    import shrug_cells

    con = duckdb.connect()
    con.execute(f"CREATE TABLE cells AS SELECT * FROM read_parquet('{a.cells}/*.parquet')")
    out: dict = {"offers": {}, "rows": []}
    for corr, n in con.execute("SELECT corr, sum(n) FROM cells WHERE item = 'Shrug It Off' GROUP BY 1").fetchall():
        out["offers"]["corr" if corr else "plain"] = int(n)
    for corr, k, extra, ci, taken, skipped, _ in shrug_cells.effect(con, "item = 'Shrug It Off'", "corr, k"):
        out["rows"].append({"corr": bool(corr), "held": k, "extra": extra, "ci": ci, "taken": int(taken), "skipped": int(skipped)})
    Path(a.out).write_text(json.dumps(out, indent=1), encoding="utf-8")


# ---- build ----

def build(a) -> None:
    import charts
    from colorless_study import edit, grid, number
    from guidelib import num, signed, table

    G = json.loads((HERE / "shrug_games.json").read_text(encoding="utf-8"))
    C = json.loads((HERE / "shrug_cells.json").read_text(encoding="utf-8"))
    clone = Path(a.clone)
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*.svg"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    def diff(m: list, k: int) -> str:
        return "–" if k == 0 else signed(m[1], m[2] / 1.96, 1)

    def case(side: str, title: str, lead: str) -> list[str]:
        arms = G["sides"][side]["arms"]
        rows, cells_ = [], []
        for k in ARMS:
            win, lost = arms[str(k)]["win"], arms[str(k)]["lost"]
            label = "None added" if k == 0 else f"{k} added"
            v = number(win[1], win[2] / 1.96, 1)
            tip = f"{label}: {win[0]:.1f}% of runs kill the Heart, {lost[0]:.1f}% of max HP lost in the next 6 fights"
            rows.append((label, v, k == 0 or abs(win[1]) >= win[2], f"{lost[0]:.1f}%", tip, "", False))
            cells_.append([label, f"{win[0]:.1f}%", diff(win, k), f"{lost[0]:.1f}%", diff(lost, k),
                           f"{arms[str(k)]['turns6'][0]:.2f}"])
        return [f"## {title}", "", lead, "",
                f"![{title}]({save(side, charts.bars('Shrug It Offs', rows, 'HP lost', None, 'Extra Heart wins per 100 runs'))})", "",
                f"{num(G['sides'][side]['positions'])} positions. **HP lost** = damage over the next six fights, as a share "
                "of max HP (lower is better).", "",
                *charts.details(table(["Copies added", "Heart win rate", "Against none", "HP lost", "Against none",
                                       "Turns per fight"], cells_).split("\n")), ""]

    held = G["sides"]["corr"]["held"]
    lines_ = []
    for h in sorted(held):
        label = f"Had {h}{'+' if h == '3' else ''}"
        lines_.append((label, [{"extra": held[h][str(k)]["win"][1], "se": held[h][str(k)]["win"][2] / 1.96,
                                "offered": held[h][str(k)]["win"][3]} for k in ARMS[1:]]))
    picture = save("held", grid("Already in the deck", [f"+{k}" for k in ARMS[1:]], lines_, "Extra Heart wins per 100 runs", 1,
                                tail="positions:"))

    A, P = G["sides"]["corr"]["arms"], G["sides"]["plain"]["arms"]
    lines = [f"# {TITLE}", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             "A popular saying: with Corruption (every Skill costs 0 and is exhausted) you cannot have too many Shrug It Offs "
             "(8 Block, draw a card). It is ticket CW-12 of [Test Conventional Wisdom](../future-work/README.md).", "",
             "## The short answer", "",
             f"- **With Corruption it holds, as far as we tested.** Up to 8 extra copies never made things measurably worse. From none "
             f"added to 8 added, Heart kills went from {A['0']['win'][0]:.1f}% to {A['8']['win'][0]:.1f}% and damage taken "
             f"from {A['0']['lost'][0]:.1f}% to {A['8']['lost'][0]:.1f}% of max HP. Most of the win rate gain is in by 4; "
             "damage keeps falling after that.",
             f"- **Without Corruption there is a limit.** The gain was largest at about 2 added ({P['2']['win'][0]:.1f}% "
             f"against {P['0']['win'][0]:.1f}% with none) and gone at 8 ({P['8']['win'][0]:.1f}%).",
             "- **The price** is slightly longer fights.", ""]
    lines += case("corr", "With Corruption", "Each bar is the same positions with more copies, against adding none.")
    lines += ["### By copies already in the deck", "",
              "Still no harm when the deck already had three or more.", "",
              f"![By copies already held]({picture})", "",
              *charts.details(table(["Already had", *[f"+{k}" for k in ARMS[1:]], "Positions"],
                                    [[h + ("+" if h == "3" else ""), *[diff(held[h][str(k)]["win"], k) for k in ARMS[1:]],
                                      num(held[h]["0"]["win"][3])] for h in sorted(held)]).split("\n")), ""]
    lines += case("plain", "Without Corruption", "The same test on decks that did not hold Corruption.")

    by = {(r["corr"], r["held"]): r for r in C["rows"]}
    rows = [[str(h), *[signed(by[c, h]["extra"], by[c, h]["ci"] / 1.96, 2) for c in (True, False)]] for h in range(6)]
    lines += ["## What the 5,000,000 games show", "",
              f"Card rewards that offered Shrug It Off ({num(C['offers']['corr'])} with Corruption in the deck, "
              f"{num(C['offers']['plain'])} without): runs that took it against runs that did not, at the same floor, act, HP "
              "and deck size. Heart wins per 100 runs.", "",
              *table(["Copies already held", "With Corruption", "Without"], rows).split("\n"), "",
              "Every number is below zero, which does **not** show that Shrug It Off hurts. The AI chooses when to take a card, "
              "and it takes a block card more when its deck needs help. Most other Skills look the same way. What can be read "
              "is the shape: with Corruption the gap stays the same however many copies are held; without it, the gap grows.", ""]

    lines += ["## How the test works", "",
              f"Take a published game at a card reward where the AI picked Shrug It Off, and rebuild it exactly. Then give "
              "copies of it a deck with no new Shrug It Off (as if skipped), or with 1, 2, 4 or 8 more than it had, and let "
              f"the same AI play the rest of the run. {num(G['positions'])} positions, {num(G['games'])} runs. Every "
              "comparison is between runs from the same position and seed.", "",
              "## Limits", "",
              "- The extra copies are free. In a real run each one costs a card pick that could have gone to something else.",
              "- The positions are ones where the AI wanted a Shrug It Off.",
              "- Win rates here are already near 98% with Corruption, so there is little room left to move them.",
              "- Copies were tested at 0, 1, 2, 4 and 8 added, not beyond.",
              "- One AI, playing without search. ± is about a 95% range.", "",
              "Code: [shrug_games.py](../code/shrug_games.py), [shrug_stats.py](../code/shrug_stats.py), "
              "[shrug_cells.py](../code/shrug_cells.py), [shrug_study.py](../code/shrug_study.py)."]

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target == "README.md":
            return "README.html"
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")
    html_lines = []
    for line in "\n".join(lines).split("\n"):
        if line.startswith("![") and "](charts/" in line:
            line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
        html_lines.append(line)
    charts.write(clone / "docs" / "studies" / f"{NAME}.html", charts.to_html(html_lines, href, TITLE))

    # the lists of studies: add this one, keep the others as they are
    index = clone / "studies" / "README.md"
    if f"({NAME}.md)" not in index.read_text(encoding="utf-8"):
        charts.write(index, index.read_text(encoding="utf-8").rstrip() + f"\n- **[{TITLE}]({NAME}.md)**: {TEASER}\n")
    edit(clone / "docs" / "studies" / "README.html", "</li></ul>",
         f'</li><li><strong><a href="{NAME}.html">{TITLE}</a></strong>: {TEASER}</li></ul>', f"{NAME}.html")
    last = "- [Does the AI really throw Smoke Bomb at once?](studies/smoke-bomb.md)\n"
    edit(clone / "README.md", last, f"{last}- [{TITLE}](studies/{NAME}.md)\n", f"(studies/{NAME}.md)")
    mark = '</a></li><li><strong><a href="why/index.html">'
    edit(clone / "docs" / "index.html", mark, f'</a> · <a href="studies/{NAME}.html">{TITLE}{mark}', f"studies/{NAME}.html")

    for f in ("shrug_games.py", "shrug_stats.py", "shrug_cells.py", "shrug_study.py", "shrug_games.json", "shrug_cells.json"):
        shutil.copyfile(HERE / f, clone / "code" / f)
    edit(clone / "code" / "README.md", "## Differences from the images in this repo", """## Ad-hoc study: Shrug It Off with Corruption

Needs the index (step 5), the [Apotheosis repo](https://github.com/StS-Apotheosis/Apotheosis) at v1.2.0 and a GPU.

```
python shrug_cells.py cells --index index --out work/cells
python shrug_games.py find --data <dataset parts> --index index --out work/sites --parts 40
python shrug_games.py run --data <dataset parts> --sites work/sites --out work/runs --ckpt pi3c10.pt
python shrug_study.py games --runs work/runs --out shrug_games.json
python shrug_study.py cells --cells work/cells --out shrug_cells.json
python shrug_study.py build ..
```

## Differences from the images in this repo""", "## Ad-hoc study: Shrug It Off")
    print(f"built studies/{NAME}.md")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("games")
    g.add_argument("--runs", default="work/runs")
    g.add_argument("--out", default="shrug_games.json")
    c = sub.add_parser("cells")
    c.add_argument("--cells", default="work/cells")
    c.add_argument("--out", default="shrug_cells.json")
    b = sub.add_parser("build")
    b.add_argument("clone")
    a = ap.parse_args()
    {"games": games, "cells": cells, "build": build}[a.cmd](a)


if __name__ == "__main__":
    main()
