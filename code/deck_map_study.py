"""STS-130: the 'what build themes does the AI win with?' ad-hoc study (a write-up plus an interactive deck map).

    python deck_map_study.py <clone of the public repo>

Copies the map page (sts/analysis/sts130/deck-map.html) to docs/studies/deck-map-explorer.html, writes the study page
(studies/deck-map.md and its Pages copy), lists it in the studies index, the studies list on the front page and the
Pages home, and copies the analysis code to code/deck-map/. Safe to rerun."""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "analysis" / "sts130"
sys.path.insert(0, str(HERE))
NAME = "deck-map"
TITLE = "What build themes does the AI win with?"
BLURB = "the final decks of winning runs, grouped by what they contain, on an interactive map you can rotate, with the cards, relics and Neow choices that go with each group."
PAGES = "https://lock8586.github.io/sts-a20-ironclad-tier-lists/studies/deck-map-explorer.html"
CODE = ["extract.py", "cluster.py", "merge_groups.py", "points.py", "dump_decks.py", "pca_points.py", "scree.py",
        "umap_points.py", "ingredients.py", "group_overlap.py", "nmf.py", "build_html.py", "map_template.html"]


def page() -> list[str]:
    return [
        f"# {TITLE}", "", "[All studies](README.md) · [Main page](../README.md)", "",
        "For the Ascension 20 Ironclad AI, from its 5,000,000 published games. **This is a first look at the "
        "winning decks only.** It says which themes the winners ended up with. It does not yet say which themes win "
        "more often, or what leads the AI to each one.", "",
        f"**[Open the interactive deck map]({PAGES})**: one dot per winning deck, rotate it, click a group to hide it, hover a "
        "dot for its cards, and open \"Explore the ingredients\" under a group.", "",
        "## Short answer", "",
        "- **There are no sharp archetypes.** Winning decks form one continuous cloud. Groups are readable regions of it, "
        "not islands, and a deck near a border looks like both neighbours.",
        "- **Five groups describe it well enough to name.** Feel No Pain and Body Slam block is the biggest (30%), then "
        "Corruption, Reaper and strength, Small deck block and Exhaust and draw (16-20% each).",
        "- **Feel No Pain is the split between the two kinds of block deck.** It is in every deck of the big block group "
        "and in 0.2% of the small-deck block group, against about 75% of all winners.",
        "- **Some well-known themes barely win.** Perfected Strike is in about 1% of winning decks and Searing Blow in "
        "under 0.5%.",
        "- **Winners cut their Strikes.** Only a third of winning decks keep a starter Strike.",
        "- **Relics and Neow choices say little about the group.** Most link at 1.0 to 1.3 times the usual rate. The clear "
        "ones are Snecko Eye with Corruption (2.6 times) and Toxic Egg and Dead Branch with Exhaust and draw (1.7 times).", "",
        "## The five groups", "",
        "Share of winning decks, typical deck size (cards, without the Ascender's Bane curse) and the cards that most "
        "mark the group. \"Times\" is how much more common the card is in the group than in all winners.", "",
        "| Group | Share | Deck size | Marked by |", "|---|---|---|---|",
        "| Feel No Pain and Body Slam block | 30.4% | 28.3 | Feel No Pain (100%), Second Wind (84%), Body Slam (82%), Power Through (57%), Barricade, Juggernaut |",
        "| Corruption | 19.6% | 33.6 | Corruption (97%, 2.5 times), Flame Barrier (2.2 times), Spot Weakness, Sentinel, Iron Wave |",
        "| Small deck block (Body Slam) | 17.4% | 26.9 | Second Wind, Power Through, Rage, Body Slam, Evolve, Fire Breathing; almost never Feel No Pain |",
        "| Reaper and strength | 16.5% | 30.7 | Reaper (92%, 2.0 times), Inflame, Spot Weakness, Limit Break (2.2 times), Rupture |",
        "| Exhaust and draw | 16.0% | 33.0 | Havoc (2.5 times), True Grit (2.0 times), Warcry, Intimidate, Sever Soul |", "",
        "## How it was done", "",
        "- **Decks:** the final deck of every winning run (Heart killed) in 25 of the 500 parts of the published data, "
        "evenly spaced: 234,234 decks. A deck is the cards it ended with, upgrades counted as the base card.",
        "- **Features:** Ironclad cards only. The starting Strike, Defend and Bash, curses, and colorless cards "
        "are left out, so a one-off Neow card cannot form a group.",
        "- **Groups:** k-means on all the cards at once, then the two block groups merged (they matched on almost every card). "
        "The names are the AI's reading of each group's most typical cards.",
        "- **Map:** UMAP, a non-linear way to flatten the cards onto a picture, in 2D and 3D. It is for looking only. "
        "The PCA tabs use a straight-line method instead, with their own six groups.",
        "- **Ingredients:** computed over all 234,234 decks of the group, not only the dots shown. The page draws 10,000 of them.", "",
        "## What to be careful about", "",
        "- **Winners only.** Decks that died are not in this, so nothing here says a group wins more often. That needs "
        "losing decks and a comparison against similar decks.",
        "- **The groups are soft.** Starting the grouping again from a different random seed re-finds only 25-82% of "
        "each group's decks. The map is no sharper: 8 straight-line dimensions keep only 26% of how decks differ, and "
        "on both maps only half to two-thirds of a deck's 15 nearest neighbours share its group (21% by chance).",
        "- **Relics are what the run held at the end.** They go with a group; that does not show they caused it.",
        "- **Sample:** 234,234 winning decks, from 25 of the 500 parts of the data. I have not yet checked that the "
        "groups come out the same on the other parts.", "",
        "## Data and code", "",
        "5,000,000 games published by [StS-Apotheosis](https://sts-apotheosis.github.io/) "
        "([dataset](https://huggingface.co/datasets/StS-Apotheosis/Greedy5M-001), CC-BY-4.0). Code: "
        "[code/deck-map](../code/deck-map/). Run `extract.py` first, with `STS_INDEX` set to the folder of tables, "
        "then `cluster.py`, `merge_groups.py`, `points.py`, `ingredients.py` and `build_html.py`.",
    ]


def build(clone: Path) -> None:
    import charts
    import disclaimer

    lines = page()
    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")

    def href(target: str) -> str:
        if target.startswith("http"):
            return target.replace("studies/deck-map-explorer.html", "deck-map-explorer.html") if "lock8586.github.io" in target else target
        return "README.html" if target == "README.md" else charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    charts.write(clone / "docs" / "studies" / f"{NAME}.html", charts.to_html(lines, href, TITLE))
    shutil.copyfile(SRC / "deck-map.html", clone / "docs" / "studies" / f"{NAME}-explorer.html")

    def edit(path: Path, old: str, new: str) -> None:
        s = path.read_text(encoding="utf-8")
        if f"{NAME}.html" in s or f"({NAME}.md)" in s:
            return
        assert s.count(old) == 1, (path.name, old)
        path.write_text(s.replace(old, new), encoding="utf-8", newline="\n")

    index = clone / "studies" / "README.md"
    if f"({NAME}.md)" not in index.read_text(encoding="utf-8"):
        charts.write(index, index.read_text(encoding="utf-8").rstrip() + f"\n- **[{TITLE}]({NAME}.md)**: {BLURB}\n")
    edit(clone / "docs" / "studies" / "README.html", "</ul>",
         f'<li><strong><a href="{NAME}.html">{TITLE}</a></strong>: {BLURB}</li></ul>')
    edit(clone / "docs" / "index.html", '<a href="studies/deck-size.html">',
         f'<a href="studies/{NAME}.html">{TITLE}</a> · <a href="studies/deck-size.html">')
    edit(clone / "README.md", "- [How does the AI think about deck size?](studies/deck-size.md)",
         f"- [{TITLE}](studies/{NAME}.md)\n- [How does the AI think about deck size?](studies/deck-size.md)")

    out = clone / "code" / NAME
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "deck_map_study.py", clone / "code" / "deck_map_study.py")
    for f in CODE:
        shutil.copyfile(SRC / f, out / f)
    disclaimer.apply(clone)
    print(f"{NAME} -> {clone}")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
