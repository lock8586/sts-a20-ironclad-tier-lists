"""STS-99: adds "Tested in each fight" to the card pages of a clone of the public repo, from card_fights.py's report.

    python card_fight_pages.py <clone folder>

Edits cards/*.md in place (takes the charts out first; safe to rerun), adds a few lines to cards/README.md, METHOD.md and
code/README.md, and copies the scripts into code/. Run it after card_guides.py, then charts.py, which
draws the charts and rebuilds docs/. Does not commit or push. Standard library only."""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

from charts import strip
from guidelib import signed, slug, table

HEADING = "## Tested in each fight"
BULLET = "- **Best against (tested):**"
BEST = 8
# STS-158: a card can be #1 in a fight and still have a low tier; the two compare it with different things
BASELINE = ("This compares a deck with one copy of the card to the same deck without it, in one fight, as this AI plays it. "
            "The tier at the top asks something else: when this card is offered instead of another one, does the run kill the "
            "Heart more often? So a card can place first in a fight and still have a low tier.")
SHORT = "These compare having the card with not having it, not with another card you could have picked."
BOSS_HEADING = "## Against the bosses"
BOSSES = {1: ("Slime Boss", "The Guardian", "Hexaghost"), 2: ("Bronze Automaton", "The Champ", "The Collector"),
          3: ("Awakened One", "Time Eater", "Donu and Deca"), 4: ("Shield and Spear", "The Heart")}


def cell(x: float, se: float, digits: int) -> str:
    return "0" if x == 0 and se == 0 else signed(x, se, digits)


def where(group: str) -> str:
    act, kind = group.split("-")
    if act == "4":
        return "Act 4"
    return f"Act {act} {kind if kind in ('boss', 'elite') else 'hallway'}"


def rows_for(tested: dict, card: str) -> list[dict]:
    """One per fight, with the signs turned round (positive = the card helps), best place first. place: where the card
    comes on HP saved among all the cards tested in that fight (1 = saves the most), so every fight is on one scale."""
    out = []
    for enc, cards in tested.items():
        v = cards.get(card)
        if v:
            place = 1 + sum(x["lost"][0] < v["lost"][0] for x in cards.values())
            out.append(dict(enc=enc, group=v["group"], n=v["n"], place=place, of=len(cards), hp=-v["lost"][0],
                            hp_se=v["lost"][1], dead=-v["dead"][0], dead_se=v["dead"][1]))
    return sorted(out, key=lambda r: (r["place"] / r["of"], -r["hp"]))


def clear(x: float, se: float) -> bool:
    return x != 0 and abs(x) >= 2 * se


def link(enc: str) -> str:
    return f"[{enc}](../enemies/{slug(enc)}.md)"


def fight_table(rows: list[dict], head: str) -> str:
    body = [[link(r["enc"]), where(r["group"]), f"{r['place']} of {r['of']}", cell(r["hp"], r["hp_se"], 2),
             cell(r["dead"], r["dead_se"], 2), f"{r['n']:,}"] for r in rows]
    return table([head, "Where", "Place among cards", "HP saved", "Deaths avoided per 100", "Decks tested"], body)


def split(rows: list[dict]) -> tuple[list, list]:
    """(fights it clearly helps in, best place first; fights it clearly costs HP in, worst place first)."""
    hit = [r for r in rows if clear(r["hp"], r["hp_se"])]
    return [r for r in hit if r["hp"] > 0], [r for r in hit if r["hp"] < 0][::-1]


def section(rows: list[dict]) -> list[str]:
    helps, hurts = split(rows)
    decks = sorted(r["n"] for r in rows)[len(rows) // 2]
    out = [HEADING, "",
           f"Real decks from the published games fought each enemy twice: as they were, and with one copy of this card taken "
           f"out, played by the same AI ({decks:,} decks for most fights). **HP saved** is how much less HP the fight cost "
           "with the card, in points of max HP: above zero it helped, below zero it cost HP. **Deaths avoided** is per 100 "
           "fights.", "",
           "**Place among cards** is what the fights are ranked by: every card was tested the same way, and this is where "
           "this one comes on HP saved in that fight (1 = saves the most). Ranking by HP saved alone would put the long, "
           "dangerous fights first for nearly every card, because they have the most HP to save.", "",
           f"Out of {len(rows)} fights it clearly helps in {len(helps)} and clearly costs HP in {len(hurts)}. \"Clearly\" = at "
           "least two standard errors from zero; with this many tests, a few will still be chance, and cards close in HP "
           "saved can swap places. " + BASELINE, ""]
    out += ["### Best against", ""]
    if helps:
        out += [fight_table(helps[:BEST], "Fight it helps most in"), ""]
    else:
        out += ["It clearly saved HP in no fight.", ""]
    if hurts:
        out += ["### Where it hurts", "", fight_table(hurts[:BEST], "Fight it hurts most in"), ""]
    out += ["### Every fight", "", "Best place first. (Brackets) = cannot be told from zero.", "",
            fight_table(rows, "Every fight"), ""]
    return out


def bullet(rows: list[dict]) -> str:
    helps, hurts = split(rows)
    best = ", ".join(f"{link(r['enc'])} (#{r['place']} of {r['of']} cards)" for r in helps[:4]) if helps else "no fight"
    return (f"{BULLET} {best}. Clearly helps in {len(helps)} of {len(rows)} tested fights, costs HP in {len(hurts)} "
            f"(see Tested in each fight). {SHORT}")


def boss_section(rows: list[dict]) -> list[str]:
    """Every boss and Act 4 fight, good or bad: it takes the place of card_guides.py's offered-against-not table."""
    by = {r["enc"]: r for r in rows}
    body = [[f"Act {act}: {link(b)}", f"{r['place']} of {r['of']}", cell(r["hp"], r["hp_se"], 2),
             cell(r["dead"], r["dead_se"], 2), f"{r['n']:,}"]
            for act, bosses in BOSSES.items() for b in bosses if (r := by.get(b))]
    return [BOSS_HEADING, "",
            "The same test for every boss and Act 4 fight, whether the card does well there or not. Act 3 has two boss fights "
            "in a row: only the first is tested, and on fewer decks. (Brackets) = cannot be told from zero.", "",
            table(["Boss tested", "Place among cards", "HP saved", "Deaths avoided per 100", "Decks tested"], body), ""]


def drop(lines: list[str], heading: str) -> None:
    """Takes out a "## " section, if it is there."""
    if heading in lines:
        a = lines.index(heading)
        del lines[a:next(i for i in range(a + 1, len(lines)) if lines[i].startswith("## "))]


def add(page: str, rows: list[dict]) -> str:
    """The page without charts, with the two sections and the summary bullet put in (or replaced)."""
    lines = page.split("\n")
    for i in reversed([i for i, x in enumerate(lines) if x.startswith(BULLET)]):
        del lines[i]
        if lines[i - 1] == "" and lines[i] == "":  # a starting card: the bullet stood alone
            del lines[i]
    drop(lines, HEADING)
    drop(lines, BOSS_HEADING)
    at = lines.index("## Events")
    lines[at:at] = section(rows) + boss_section(rows)
    second = next(i for i, x in enumerate(lines) if x.startswith("## "))
    first = next((i for i in range(second) if lines[i].startswith("- ")), None)
    if first is None:
        lines[second:second] = [bullet(rows), ""]
    else:
        lines.insert(first, bullet(rows))
    return "\n".join(lines)


def edit(path: Path, before: str, new: str) -> None:
    """Puts new in front of the line starting with before, once."""
    s = path.read_text(encoding="utf-8")
    if new in s:
        return
    assert s.count("\n" + before) == 1, (path.name, before)
    path.write_text(s.replace("\n" + before, "\n" + new + before), encoding="utf-8", newline="\n")


def replace(path: Path, start: str, end: str, new: str) -> None:
    """Puts new where the text from start up to end is, once."""
    s = path.read_text(encoding="utf-8")
    if new in s:
        return
    assert s.count(start) == 1, (path.name, start)
    a = s.index(start)
    path.write_text(s[:a] + new + s[s.index(end, a):], encoding="utf-8", newline="\n")


def notes(clone: Path) -> None:
    replace(clone / "METHOD.md", "- **Bosses:** HP lost in the fight (dying counts", "- **Events:**",
            "- **Bosses:** tested, not compared between runs (see below).\n")
    for enc in (b for bosses in BOSSES.values() for b in bosses):
        replace(clone / "enemies" / f"{slug(enc)}.md", "Each [card](../cards/README.md), [relic]", " See also [events" if
                " See also [events" in (clone / "enemies" / f"{slug(enc)}.md").read_text(encoding="utf-8") else "\n",
                "Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a "
                "table against every boss. Card pages use the same test as above. The relic tables compare runs that were "
                "offered the relic with runs that were not, which is a fairer test than the one for relics above.")
    edit(clone / "cards" / "README.md", "- **Tiers** (S to F)",
         "- **Tested in each fight** (on every card page) = what one copy of the card does in each fight, from fights played "
         "with and without it: the fights where it places highest among all cards, and where it hurts.\n")
    edit(clone / "METHOD.md", "## Enemy guides",
         "**Tested in each fight** on a card page is not a comparison of runs: real decks fight each enemy with the card and "
         "with one copy of it removed (`code/card_fights.py`), and the page shows the difference in HP and deaths. It says "
         "nothing about what else could have been in that slot.\n\n")
    edit(clone / "code" / "README.md", "## Differences from the images in this repo",
         "## 11. Card pages: tested in each fight\n\nAfter `card_guides.py`, and before `charts.py`:\n\n```\n"
         "python card_fight_pages.py ..\n```\n\n")
    for f in ("card_fight_pages.py", "charts.py"):
        shutil.copyfile(Path(__file__).with_name(f), clone / "code" / f)


def main() -> None:
    clone = Path(sys.argv[1])
    tested = json.loads(Path(__file__).with_name("card_fights.json").read_text())["cards"]
    names = {slug(c): c for v in tested.values() for c in v}
    missing = [e for e in tested if not (clone / "enemies" / f"{slug(e)}.md").exists()]
    assert not missing, missing
    done, untested = 0, []
    for f in sorted((clone / "cards").glob("*.md")):
        if f.stem == "README":
            continue
        if f.stem not in names:
            untested.append(f.stem)
            continue
        page = strip(f.read_text(encoding="utf-8"))
        f.write_text(add(page, rows_for(tested, names[f.stem])), encoding="utf-8", newline="\n")
        done += 1
    notes(clone)
    print(f"{done} card pages; no test results for: {untested or 'none'}")


if __name__ == "__main__":
    main()
