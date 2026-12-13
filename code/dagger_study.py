"""Ad-hoc study: is Ritual Dagger any good, how big does it get, and when does growing it stop paying. Writes
studies/ (and its Pages copy) into a clone of the public repo, keeping the other studies. Does not commit or push.

    python dagger_study.py build <clone> --stats work/dagger/stats.json   (the numbers: dagger_extract.py, dagger_stats.py)
"""
from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "ritual-dagger"
TITLE = "Is Ritual Dagger worth it?"
BLURB = (f"- **[{TITLE}]({NAME}.md)**: when the AI takes the dagger from The Nest, how big it grows it, and what "
         "feeding it costs.")


def study(J: dict, save) -> list[str]:
    """The study page as markdown lines; save(name, svg) -> image path."""
    import charts
    from guidelib import num, plus, table

    def diff(r: dict, scale: float = 1, digits: int = 2):
        """A ratio() result as a charts number with its range."""
        v = charts.Num(scale * r["v"])
        v.text, v.err = plus(scale * r["v"], digits), scale * (r["hi"] - r["lo"]) / 2
        v.full = f"{v.text} (range {plus(scale * r['lo'], digits)} to {plus(scale * r['hi'], digits)})"
        return v

    def plain_number(x: float, text: str):
        v = charts.Num(x)
        v.text, v.err, v.full = text, 0, text
        return v

    sure = lambda r: r["lo"] > 0 or r["hi"] < 0
    span = lambda r, scale=1, d=2: (f"{plus(scale * r['v'], d)} ({plus(scale * r['lo'], d)} to {plus(scale * r['hi'], d)})"
                                    if sure(r) else
                                    f"({plus(scale * r['v'], d)}: {plus(scale * r['lo'], d)} to {plus(scale * r['hi'], d)})")

    def bars(suffix, name, rows, extra, what, saved=False):
        """rows: (label, ratio result, scale, digits, extra column, gap). saved: show the number as what is saved."""
        out = []
        for label, r, scale, digits, col, gap in rows:
            if saved:
                r = dict(v=-r["v"], lo=-r["hi"], hi=-r["lo"])
            v = diff(r, scale, digits)
            out.append((label, v, sure(r), col, f"{label}: {v.full}", "", gap))
        return f"![{name}]({save(suffix, charts.bars(name, out, extra, what=what))})"

    T, W = J["totals"], J["win"]
    visits = T["takes"] + T["passes"]
    groups = {(g["kind"], g["name"]): g for g in J["groups"]}
    size = {s["name"]: s for s in J["size"]}
    end = size["End of run, all"]["q"]
    wait = {r["name"]: r for r in J["wait"]["rows"]}
    w0 = wait["All sizes"]

    lines = [f"# {TITLE}", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             "Ritual Dagger is an attack that starts at 15 damage and grows for the rest of the run every time it lands the "
             "killing blow (+3, or +5 upgraded; minions do not count). It Exhausts, so it can be fed at most once per fight "
             "unless something brings it back. There is one way to get it: **The Nest**, an Act 2 event, where you pay 6 HP "
             "(\"Stay in Line\") instead of taking 50 gold (\"Smash and Grab\").", "",
             "These numbers come from 5,000,000 games by the Apotheosis AI.", "",
             "## The short answer", "",
             f"- **The AI almost never wants it.** It took the dagger {num(T['takes'])} times in {num(visits)} visits to The "
             f"Nest ({100 * T['takes'] / visits:.2f}%).",
             f"- **When it did, it did no better, and probably a little worse.** Those runs beat the Heart "
             f"{100 * W['take']:.1f}% of the time. Runs that passed on it in the same situation won {100 * W['expected']:.1f}%.",
             f"- **It usually stays modest.** Half the daggers end the run at {end[2]:.0f} damage or less, one in ten "
             f"reaches {end[4]:.0f}, and the biggest was {end[5]:.0f}.",
             "- **There is no size where more damage starts to hurt** that these games can show. Feeding costs a little "
             "time, and the measurable cost is in the early feeds, not the late ones.", "",
             "Read all of this as what happened in this AI's games, not as proof of cause: the AI chose when to take the "
             "dagger, and it picked unusual situations.", ""]

    # ---- 1
    def take_rows():
        rows = []
        for key, title in (("floor", "Floor"), ("hp", "HP"), ("deck", "Deck"), ("act1", "Act 1")):
            for i, (label, took, all_) in enumerate(J["rate"][key]):
                share = 100 * took / all_
                rows.append((label, plain_number(share, f"{share:.2f}%"), True, num(took), f"{label}: took {num(took)} of {num(all_)}",
                             "", i == 0 and bool(rows)))
        return rows

    lines += ["## When does the AI take it?", "",
              "Mostly when HP is full and before the late part of Act 2. With little HP to spare it says no.", "",
              f"![How often it takes the dagger]({save('taken', charts.bars('At The Nest', take_rows(), 'Takes', what='Share of visits it takes it'))})", ""]
    share = T["takes"] / visits
    lifts = sorted((g for g in J["groups"] if g["kind"] != "boss"), key=lambda g: -g["take_rate"])
    lines += ["It also takes it far more often with certain things already in hand:", "",
              table(["Holding", "Takes it", "Against all visits", "Takes"],
                    [[g["name"], f"{100 * g['take_rate']:.2f}%", f"{g['take_rate'] / share:.1f}x", num(g["takes"])]
                     for g in lifts[:7]]), ""]

    # ---- 2
    rows = [("All takes", W["all"], 100, 1, num(T["takes"]), False)]
    for key, title in (("floor", "floor"), ("hp", "HP")):
        for i, (label, r, _) in enumerate(J["win_by"][key]):
            rows.append((label, r, 100, 1, num(r["games"]), i == 0))
    for kind, head in (("boss", "Act 2 boss"), ("card", "with"), ("relic", "with")):
        first = True
        for g in sorted((g for g in J["groups"] if g["kind"] == kind), key=lambda g: -g["diff"]["v"]):
            rows.append((f"{head}: {g['name']}" if kind == "boss" else f"with {g['name']}", g["diff"], 100, 1,
                         num(g["takes"]), first and kind != "relic"))
            first = False
    lines += ["## When is it good?", "",
              "Each line compares runs that took the dagger with runs that passed on it **in the same situation** (floor, "
              "HP, deck size, HP lost in Act 1, and the card, relic or boss on that line). The number is extra Heart wins per "
              "100 runs. Grey means it cannot be told from zero.", "",
              bars("wins", "Takes against passes", rows, "Takes", "Extra wins per 100 runs"), "",
              "- Overall the takes came out behind, and no group is clearly and usefully ahead.",
              "- The best-looking lines (Question Card, Snecko Eye, Apotheosis) are small groups of runs that were winning "
              "nearly every game anyway. With this many lines a few will look good by luck.",
              "- The takes that look worst are early in Act 2 and below full HP, which suggests the 6 HP and the lost gold matter "
              "more than the card.",
              "- **Upgrading it** raises each feed from +3 to +5. Whether to upgrade was also the AI's choice, so no win rate "
              "is compared for it; sizes are below.", ""]

    lines += ["### What it does to the fights that follow", "",
              "The same comparison, fight by fight after The Nest: how much lower HP dips, and how many more turns the fight "
              "takes, than the same enemies cost the runs that passed.", "",
              bars("fight-hp", "HP lost per fight", [(r["name"], r["lost"], 1, 2, f"{r['pass_lost']:.1f}", r["name"] in
                                                     ("Hallway fights", "All fights after the Nest")) for r in J["fights"]],
                   "Passes lose", "HP saved with the dagger", saved=True), "",
              bars("fight-turns", "Turns per fight", [(r["name"], r["turns"], 1, 2, f"{r['pass_turns']:.1f}", r["name"] in
                                                      ("Hallway fights", "All fights after the Nest")) for r in J["fights"]],
                   "Passes take", "Turns saved with the dagger", saved=True), "",
              "Blue is better, red is worse: a minus means more HP lost, or more turns, than the runs that passed. In Acts 2 and 3 the dagger runs took slightly less damage but longer fights. In Act 4 they took "
              "more damage.", ""]

    # ---- 3
    hist = J["hist"]
    labels = ("15 (never fed)", "16-29", "30-44", "45-59", "60-79", "80-99", "100 or more")
    hbars = [(lab, plain_number(100 * n / sum(hist), f"{100 * n / sum(hist):.0f}%"), True, num(n), f"{lab}: {num(n)} runs", "", False)
             for lab, n in zip(labels, hist)]
    quart = lambda name, q, runs: [name, f"{q[2]:.0f}", f"{q[1]:.0f} to {q[3]:.0f}", f"{q[4]:.0f}", f"{q[5]:.0f}", num(runs)]
    lines += ["## How big does it get?", "",
              f"![Damage at the end of the run]({save('size', charts.bars('Damage at the end', hbars, 'Runs', what='Share of runs'))})", "",
              table(["When", "Middle run", "Middle half", "Top tenth from", "Biggest", "Runs"],
                    [quart(f"Entering the {a['name'].removeprefix('the ')}" if a["name"] != "the Heart" else "Entering the Heart", a["q"], a["runs"]) for a in J["at_boss"]]
                    + [quart(s["name"], s["q"], s["runs"]) for s in J["size"]]), "",
              f"- The middle run lands {J['kills']['q'][2]:.0f} kills with it (one in ten lands {J['kills']['q'][4]:.0f} or more, the "
              f"most was {J['kills']['q'][5]:.0f}). {100 * J['kills']['none']:.0f}% never land one.",
              "- In a fight where the dagger shows up, it gets the kill "
              + ", ".join(f"{100 * r['fed']:.0f}% of the time in {r['name']}" for r in J["feed_rate"]) + ".",
              "- Lost runs have smaller daggers mostly because they ended early. It is not a sign that a bigger dagger wins.", ""]

    # ---- 4
    wrows = [r for r in J["wait"]["rows"] if r["chances"] >= 100]
    lines += ["## What does feeding it cost?", "",
              "To get the dagger the kill, the AI sometimes has to hold off on finishing the enemy with something else. To "
              "measure that, take the first moment in each fight when **one enemy is left and another card in hand could "
              "finish it**. Then compare the fights where the dagger was in hand (it could be fed right now) with fights "
              "against the same enemies, at the same turn, where the dagger had already been used up. Those are the same "
              "runs, so deck strength mostly cancels.", "",
              table(["In that moment", "Dagger in hand", "Dagger used up"],
                    [["Did not end the fight right then", f"{100 * w0['wait_with']:.0f}%", f"{100 * w0['wait_without']:.0f}%"],
                     ["Extra turns after it", f"{w0['extra_with']:.2f}", f"{w0['extra_without']:.2f}"],
                     ["HP lost after it", f"{w0['lost_with']:.1f}", f"{w0['lost_without']:.1f}"]]), "",
              f"So holding out for the dagger happens in roughly 1 chance in {1 / w0['wait']['v']:.0f}, adds about "
              f"{w0['extra']['v']:.2f} turns per chance, and costs about {w0['lost']['v']:.1f} HP per chance "
              f"(range {w0['lost']['lo']:.1f} to {w0['lost']['hi']:.1f}).", "",
              "### Does the cost change as the dagger grows?", "",
              bars("wait-hp", "HP paid to feed", [(r["name"], r["lost"], 1, 1, num(r["chances"]), r["name"] != "All sizes" and
                                                  r["name"].endswith("15-29")) for r in wrows], "Chances",
                   "HP saved with the dagger in hand", saved=True), "",
              table(["Dagger size", "Extra times it held off, per 100", "Extra turns", "Extra HP lost", "Chances"],
                    [[r["name"].replace("Dagger at ", ""), span(r["wait"], 100, 0), span(r["extra"]), span(r["lost"], 1, 1),
                      num(r["chances"])] for r in wrows]), "",
              "The measurable cost is at small sizes. At 50 and up the extra waiting and HP loss are no longer visible, but "
              "those are far fewer fights, mostly in runs going very well, so read it as \"no cost shows\", not \"feeding helps\". (Only a handful of chances exist at 80 or more, "
              "too few to show.)", "",
              "A bigger dagger also gets the kill more often when it is played:", "",
              table(["Dagger size", "Fights it was drawn", "Plays that kill", "Fights it got a kill"],
                    [[u["name"], num(u["fights"]), f"{100 * u['killing']:.0f}%", f"{100 * u['fed']:.0f}%"] for u in J["use"]]), ""]

    # ---- 5
    payoff = lambda rows: table(["Damage entering Act 3", "Extra HP lost per fight", "Extra wins per 100", "Holds Feed", "Runs"],
                                [[r["name"], span(r["lost"]), span(r["win"], 100, 1),
                                  f"{100 * r['feed']:.0f}%", num(r["runs"])] for r in rows])
    lines += ["## Is there a point where more growth hurts?", "",
              "Not one that shows. To avoid the trap that long runs simply have more time to grow it, every run is measured "
              "from the same point, its first Act 3 fight, and compared with runs that passed on the dagger in the same "
              "situation. All three groups entered Act 3 with about the same share of their HP (96 to 98%).", "",
              payoff(J["payoff"]), "",
              "Smaller daggers look worse here partly because many of those runs also hold Feed, which competes for the same "
              "kills. Without the Feed runs:", "",
              payoff(J["payoff_no_feed"]), "",
              "The runs with bigger daggers did **better** afterwards, not worse. That does not show the growth caused it: a "
              "strong deck both kills more (so its dagger grows) and loses less HP. These games cannot separate the two, so "
              "they give no size to stop at. What they do show is that the price of feeding is small, and paid mostly while the "
              "dagger is still small.", "",
              "## Limits", "",
              f"- Only {num(T['takes'])} takes, and the AI chose them. Comparisons match the situation, not the AI's reason.",
              "- A human who plans around the dagger may get much more out of it than this AI does.",
              "- \"Another card could finish it\" uses the card's shown damage, so it misses some chances (multi-hit cards, "
              "Vulnerable). It misses them the same way in both columns. A fight where the dagger is used up also has a different hand.",
              "- Ranges are 95%, from resampling whole games. Numbers in brackets include zero.", "",
              "## How this was counted", "",
              f"All {num(T['takes'])} games that took the dagger were replayed from their seeds to read its damage at every "
              "step. Passing runs come from the 5M-game tables. HP lost means how far HP dipped during a fight. Code: "
              "[dagger_extract.py](../code/dagger_extract.py), [dagger_stats.py](../code/dagger_stats.py), "
              "[dagger_study.py](../code/dagger_study.py)."]
    return lines


def edit(path: Path, old: str, new: str, mark: str) -> None:
    s = path.read_text(encoding="utf-8")
    if mark in s:
        return
    assert s.count(old) == 1, (path.name, old)
    path.write_text(s.replace(old, new), encoding="utf-8", newline="\n")


def build(a) -> None:
    import sys
    clone = Path(a.clone).resolve()
    sys.path.append(str(clone / "code"))
    import charts

    J = json.loads(Path(a.stats).read_text(encoding="utf-8"))
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*.svg"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    lines = study(J, save)

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target == "README.md":
            return "README.html"
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")
    html_lines = []  # the Pages copy carries its charts inline, for the hover
    for line in "\n".join(lines).split("\n"):
        if line.startswith("![") and "](charts/" in line:
            line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
        html_lines.append(line)
    charts.write(clone / "docs" / "studies" / f"{NAME}.html", charts.to_html(html_lines, href, TITLE))

    index = clone / "studies" / "README.md"
    if f"({NAME}.md)" not in index.read_text(encoding="utf-8"):
        charts.write(index, index.read_text(encoding="utf-8").rstrip() + "\n" + BLURB + "\n")
    edit(clone / "docs" / "studies" / "README.html", "</li></ul>",
         f'</li><li><strong><a href="{NAME}.html">{TITLE}</a></strong>: when the AI takes the dagger from The Nest, how big '
         "it grows it, and what feeding it costs.</li></ul>", f"{NAME}.html")
    front = clone / "README.md"
    page = front.read_text(encoding="utf-8")
    if f"studies/{NAME}.md" not in page:  # a sentence at the end of the Ad-hoc Studies paragraph
        start = page.index("\n\n", page.index("## [Ad-hoc Studies]")) + 2
        end = page.index("\n\n", start)
        front.write_text(page[:end] + f" Also: [whether Ritual Dagger is worth it](studies/{NAME}.md)." + page[end:],
                         encoding="utf-8", newline="\n")
    for f in ("dagger_extract.py", "dagger_stats.py", "dagger_study.py"):
        shutil.copyfile(HERE / f, clone / "code" / f)
    edit(clone / "code" / "README.md", "## Differences from the images in this repo", """## Ad-hoc study: Ritual Dagger

Needs steps 2 and 3, and the DuckDB file. `gids.csv` lists part, seed and gid of the games that gained a Ritual Dagger.

```
python -I dagger_extract.py gids.csv work/dagger
python dagger_stats.py apotheosis.duckdb work/dagger work/dagger/stats.json
python dagger_study.py build .. --stats work/dagger/stats.json
```

## Differences from the images in this repo""", "## Ad-hoc study: Ritual Dagger")
    print(f"built studies/{NAME}.md")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--stats", default="work/dagger/stats.json")
    build(ap.parse_args())


if __name__ == "__main__":
    main()
