"""STS-107: the ad-hoc study "How does the AI think about deck size?".

    python deck_size_study.py data effects.json probe.json winners.csv deck_size.json     # trim the sums to what the page uses
    python deck_size_study.py build <clone of the public repo> deck_size.json  # studies/ and docs/studies/

The sums come from sts/analysis/sts107/: extract.py + combine.py over the 5,000,000 games, probe.py (the network asked
about edited states) + analyze_probe.py.
"""
from __future__ import annotations

import json
import shutil
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
NAME = "deck-size"
TITLE = "How does the AI think about deck size?"
BLURB = "whether it minds a big deck, and which relics, cards and events change how big its deck ends up."
UNIVERSES = ("card1", "relic1", "boss1", "event1", "event2", "act1boss")


def trim(effects: str, probe: str, winners: str, out: str) -> None:
    E, P = json.load(open(effects)), json.load(open(probe))
    keep = ("universe", "item", "offers", "got", "deck", "deck_se", "deck_per", "deck_per_se", "adds_per", "removes_per",
            "reached")
    rows = [{k: e[k] for k in keep if k in e} for e in E["effects"] if e["floor"] == 50 and e["universe"] in UNIVERSES]
    won = [[int(x) for x in line.split(",")] for line in open(winners).read().split()[1:]]  # deck size, runs
    json.dump({"winners": won, "games": E["games"], "effects": rows, "skip": E["skip"], "purge": E["purge"], "probe": P["all"]},
              open(out, "w"), separators=(",", ":"))


def movers(data: dict, universes: dict[str, str], n: int, min_offers: int = 50000, min_got: float = 0.15) -> list[dict]:
    """The n biggest ways up and down, per copy (or per relic, per visit) the AI ends up getting."""
    found = []
    for e in data["effects"]:
        if e["universe"] in universes and e["offers"] >= min_offers and e["got"] >= min_got and "deck_per" in e:
            found.append(dict(e, label=e["item"][2:] + universes[e["universe"]]))
    found.sort(key=lambda e: -e["deck_per"])
    up = [e for e in found[:n] if e["deck_per"] > 0]
    down = [e for e in found[-n:] if e["deck_per"] < 0]
    return up + down


def chart(name: str, rows: list[dict]) -> str:
    import charts

    out, previous = [], 1
    for e in rows:
        v = charts.Num(e["deck_per"])
        v.text, v.err = f"{e['deck_per']:+.1f}", 2 * e["deck_per_se"]
        v.full = f"{v.text} ±{v.err:.1f}"
        tip = (f"{e['label']}: {e['deck_per']:+.2f} cards in the deck at floor 50 "
               f"(added {e['adds_per']:+.2f}, removed {e['removes_per']:+.2f}); offered {e['offers']:,} times")
        out.append((e["label"], v, abs(v) > v.err, "", tip, "", previous > 0 > e["deck_per"]))
        previous = e["deck_per"]
    return charts.bars(name, out, "", what="Cards in the deck at floor 50")


def rates(rows: list, floor: int, bands: tuple, hit, total) -> list[str]:
    """One table row: the rate at one floor for each deck-size band, '–' where there are too few."""
    sums = defaultdict(lambda: [0, 0])
    for r in rows:
        f, deck = (r[1], r[3]) if len(r) == 7 else (r[0], r[1])
        if f == floor:
            s = sums[min(deck // 5 * 5, 40)]
            s[0] += hit(r)
            s[1] += total(r)
    return [f"{100 * sums[b][0] / sums[b][1]:.0f}%" if sums[b][1] >= 5000 else "–" for b in bands]


def mean_sd(won: list) -> tuple[float, float]:
    total = sum(n for _, n in won)
    mean = sum(size * n for size, n in won) / total
    return mean, (sum(n * (size - mean) ** 2 for size, n in won) / total) ** .5


def histogram(won: list, lo: int = 15, hi: int = 50) -> str:
    """Columns: winning runs at each deck size (the ends collect everything beyond them). Only the mean (solid line) and
    one standard deviation either side (dashed) are marked."""
    import charts

    total = sum(n for _, n in won)
    share = defaultdict(float)
    for size, n in won:
        share[min(max(size, lo), hi)] += 100 * n / total
    mean, sd = mean_sd(won)
    left, right, top, bottom = 16, charts.W - 16, 40, 264
    step, peak = (right - left) / (hi - lo + 1), 1.15 * max(share.values())
    at = lambda size: left + (size - lo + .5) * step  # the middle of that size's column
    body = [charts.text(left, 24, f"Mean {mean:.1f} cards, standard deviation {sd:.1f}", "head"),
            f'<line class="rule" x1="{left}" x2="{right}" y1="{bottom}" y2="{bottom}"/>']
    for i, size in enumerate(range(lo, hi + 1)):
        name = f"{size} or fewer" if size == lo else f"{size} or more" if size == hi else str(size)
        x, h = left + i * step, share[size] / peak * (bottom - top)
        body.append(f'<g class="mark"><title>{name} cards: {share[size]:.1f}% of winning runs</title>'
                    f'<rect class="hit" x="{x:.1f}" y="{top}" width="{step:.1f}" height="{bottom - top}"/>'
                    f'<rect class="pos" x="{x + 1:.1f}" y="{bottom - h:.1f}" width="{step - 2:.1f}" height="{h:.1f}"/></g>')
        if size % 5 == 0:
            body.append(charts.text(x + step / 2, bottom + 18, f"{size}{'+' if size == hi else ''}", "num", "middle"))
    for size, dash in ((mean - sd, "4 4"), (mean, ""), (mean + sd, "4 4")):
        body.append(f'<line class="zero" x1="{at(size):.1f}" x2="{at(size):.1f}" y1="{top - 6}" y2="{bottom}" '
                    f'style="stroke:var(--ink);stroke-width:{1.5 if dash else 2.5}" stroke-dasharray="{dash}"/>')
    body.append(charts.text((left + right) / 2, bottom + 40, "Cards in the deck at the end of the run", "dim small", "middle"))
    return charts.svg(bottom + 52, body, f"Deck size of winning runs: mean {mean:.1f}, standard deviation {sd:.1f}")


def page(data: dict, save) -> list[str]:
    P = {(r["kind"], r["variant"]): r for r in data["probe"]}
    skip = lambda v: f"{100 * P['reward', v]['value']:.1f}%"
    win = lambda v: f"{100 * P['map', v]['d']:+.1f}"
    bands = (10, 15, 20, 25, 30)
    heads = "| Floor | 10-14 cards | 15-19 | 20-24 | 25-29 | 30-34 |"
    rule = "|---|---|---|---|---|---|"
    table = lambda rows, hit, total: [heads, rule] + [
        f"| {f} | " + " | ".join(rates(rows, f, bands, hit, total)) + " |" for f in (13, 27, 45)]

    won = data["winners"]
    cards = movers(data, {"card1": ""}, 7, 300000, 0.4)
    relics = movers(data, {"relic1": ""}, 7)
    bosses = movers(data, {"boss1": ""}, 4, min_got=0.4)
    events = movers(data, {"event1": " (Act 1)", "event2": " (Act 2)"}, 7)
    per = {e["item"][2:]: e["deck_per"] for e in relics + cards}
    boss = {e["item"][2:]: e["deck"] for e in data["effects"] if e["universe"] == "act1boss"}
    reach = max(abs(e.get("reached", 0)) for e in cards + relics + bosses + events)

    return [
        f"# {TITLE}", "", "[All studies](README.md) · [Main page](../README.md)", "",
        "For the Ascension 20 Ironclad AI, from its 5,000,000 published games.", "",
        "## Short answer", "",
        f"- **It minds bad cards much more than it minds size.** Telling its network the deck is 5 cards bigger barely moves "
        f"its win estimate ({win('num+5')} points per 100). Adding one real Strike does ({win('strike+1')}), and three do "
        f"much more ({win('strike+3')}).",
        f"- **The biggest movers are a few relics and Corruption.** Prayer Wheel ({per['Prayer Wheel']:+.1f} cards), "
        f"Corruption ({per['Corruption']:+.1f}), Peace Pipe ({per['Peace Pipe']:+.1f}) and Toxic Egg "
        f"({per['Toxic Egg']:+.1f}) each do more than any ? room event or act boss.",
        "- **A bigger deck does not mean more skipping.** Late in the game, on the same floor, the AI skips *less* with a "
        "bigger deck.",
        "", "## How big is a winning deck?", "",
        f"Final deck size in the {sum(n for _, n in won):,} runs that killed the Heart.",
        "", f"![Deck size of winning runs]({save('winners', histogram(won))})",
        "", "It shows where winning decks end up, not which size wins most: runs that die early have had less time to add cards.",
        "", "## What the network thinks", "",
        "We took real positions from the games, changed the deck, and asked the network again. No new games were played.", "",
        "| Change | Skips the card | Win estimate |",
        "|---|---|---|",
        f"| Nothing | {skip('base')} | |",
        f"| Told 5 cards bigger | {skip('num+5')} | {win('num+5')} |",
        f"| Told 5 cards smaller | {skip('num-5')} | {win('num-5')} |",
        f"| One more Strike | {skip('strike+1')} | {win('strike+1')} |",
        f"| Three more Strikes | {skip('strike+3')} | {win('strike+3')} |",
        f"| One Strike fewer | {100 * P['reward', 'strike-1']['d']:+.1f} points | {win('strike-1')} |",
        "",
        "Deck size is one of the things the network is told, and it does use it: told the deck is bigger, it skips a little "
        "more. Real Strikes do the opposite. With more of them it skips *less*. Our guess is that it wants new cards to water them down. "
        "The rows marked Told change only the number the network sees, not the cards. Win estimates are changes in points per 100. "
        "The last row only covers decks that still had a Strike, so it shows the change instead of the chance.",
        "", "## What it does", "",
        "**Card rewards skipped**, by deck size, on the same floor:", "",
        *table(data["skip"], lambda r: r[5] + r[6], lambda r: r[4]), "",
        "Across a whole run bigger decks skip far more, but mostly because they are later in the game. On one floor the "
        "pattern is mixed early and turns around late. A deck that is big at floor 45 is a deck that kept finding cards "
        "it wanted.", "",
        "**Card removal bought**, when the shop visit could afford it:", "",
        *table(data["purge"], lambda r: r[3], lambda r: r[2]), "",
        "Up to Act 2 a bigger deck buys removal more often. By floor 45 the difference is small.",
        "", "## What changes deck size", "",
        "Which relics, cards and events turn up is mostly luck. So we compare runs that were offered something with runs "
        "at the same floor and deck size that were offered something else, then scale by how often the offer ends with the AI "
        "getting it. "
        "Each bar is the change in the number of cards at floor 50 (the Act 3 boss). Hover on the web page for cards added "
        "and removed.", "",
        "### Relics from elites and chests (Act 1)", "", f"![Relics]({save('relics', chart('Relics', relics))})", "",
        "### Boss relics after Act 1", "", f"![Boss relics]({save('bosses', chart('Boss relics', bosses))})", "",
        "### Cards offered in Act 1, per copy", "", f"![Cards]({save('cards', chart('Cards', cards))})", "",
        "Only cards the AI ends up with at least 4 times in 10 are shown, and boss relics likewise. A card it takes rarely "
        "cannot be measured well this way. Decks with Corruption end about 3 cards bigger, far more than the card itself.", "",
        "### ? room events", "", f"![Events]({save('events', chart('Events', events))})", "",
        "### Bosses", "",
        f"Act bosses matter little. The most is the Act 1 boss: with The Guardian the deck ends {boss['The Guardian']:+.1f} "
        f"cards, Hexaghost {boss['Hexaghost']:+.1f}, Slime Boss {boss['Slime Boss']:+.1f}.",
        "", "## How much to trust this", "",
        "- The changed positions are questions to the network, not tests of what wins. A deck size that disagrees with the "
        "cards never happens in a real game.",
        "- The two tables under \"What it does\" compare different decks, so they show habits, not cause.",
        "- The charts compare runs by what they were offered. That is close to a fair test for relics and events. For cards, "
        "being offered one also means not being offered some other card. A card the AI never takes still shows about +0.05, "
        "so allow for an error of roughly 0.15 cards on the card chart.",
        f"- Only runs that reached floor 50 are counted. What was offered changed that share by at most "
        f"{100 * reach:.0f} points for anything charted.",
        "",
        "Code: [deck_size_study.py](../code/deck_size_study.py), with the data passes in "
        "[code/deck-size](../code/deck-size/).",
    ]


def build(clone: Path, data_path: str) -> None:
    import charts
    import disclaimer

    data = json.load(open(data_path))

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    lines = page(data, save)
    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")

    def href(target: str) -> str:
        if target == "README.md":
            return "README.html"
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    html_lines = []  # the Pages copy carries its charts inline, for the hover
    for line in lines:
        if line.startswith("![") and "](charts/" in line:
            line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
        html_lines.append(line)
    charts.write(clone / "docs" / "studies" / f"{NAME}.html", charts.to_html(html_lines, href, TITLE))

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
    edit(clone / "docs" / "index.html", '<a href="studies/smoke-bomb.html">',
         f'<a href="studies/{NAME}.html">{TITLE}</a> · <a href="studies/smoke-bomb.html">')

    shutil.copyfile(HERE / "deck_size_study.py", clone / "code" / "deck_size_study.py")
    (clone / "code" / "deck-size").mkdir(exist_ok=True)
    for f in ("extract.py", "combine.py", "probe.py", "analyze_probe.py"):
        shutil.copyfile(HERE.parents[1] / "analysis" / "sts107" / f, clone / "code" / "deck-size" / f)
    disclaimer.apply(clone)
    print(f"{NAME} -> {clone}")


if __name__ == "__main__":
    if sys.argv[1] == "data":
        trim(*sys.argv[2:6])
    else:
        build(Path(sys.argv[2]), sys.argv[3])
