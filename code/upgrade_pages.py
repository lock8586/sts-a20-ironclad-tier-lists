"""STS-89: the upgrade tier list and the "Upgrade" section of every card guide, written into a clone of the public repo.

    python upgrade_pages.py <clone> --work work/upgrades [--tierdraw <folder holding tierdraw.py>]

--work is upgrade_extract.py's output. Needs numpy and Pillow. Safe to rerun: what an earlier run added is taken out first.
Run it after card_guides.py / publish.py (they rewrite cards/) and before charts.py. Does not commit or push."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from guidelib import STARTERS, num, plus, signed, slug, table
from upgrade_stats import CAMPFIRE, EVENT, MIN_SCREENS, NEOW, Upgrades

HERE = Path(__file__).parent
BOSSES = {1: ["Slime Boss", "The Guardian", "Hexaghost"], 2: ["Bronze Automaton", "The Champ", "The Collector"],
          3: ["Awakened One", "Time Eater", "Donu and Deca"]}
MARK = "- **Upgrade:**"
HEAD = "## Upgrade"
FEW = "too few runs"
RATIO, MOVED = 1.25, 0.03  # "goes with": picked this many times more (or less) than expected, and this far apart


def share(screens: tuple[int, int]) -> str:
    n, k = screens
    if not n:
        return "–"
    p = 100 * k / n
    return "<0.1%" if 0 < p < 0.095 else f"{p:.1f}%" if p < 10 else f"{p:.0f}%"


def gain(r: dict | None) -> str:
    return signed(r["gain"], r["se"]) if r else FEW


def card_link(U: Upgrades, name: str, pages: set) -> str:
    if name in U.ci:
        return f"[{name}]({slug(name)}.md)" if slug(name) in pages else name
    return f"[{name}](../relics/{slug(name)}.md)"


def goes_with(U: Upgrades, card: str, pages: set) -> list[str]:
    rows = [(y, s, w, n) for y, s, w, n in U.held(card) if w > 0 and y not in (*STARTERS, "Burning Blood")]
    up = sorted((r for r in rows if r[1] >= RATIO * r[2] and r[1] - r[2] >= MOVED), key=lambda r: -r[1] / r[2])[:6]
    down = sorted((r for r in rows if r[1] * RATIO <= r[2] and r[2] - r[1] >= MOVED), key=lambda r: r[1] / r[2])[:4]
    if not up and not down:
        return ["Nothing the run holds moves how often it is picked by much (a quarter more or less, and 3 points).", ""]
    out = []
    for title, group in (("Upgraded more often when the run also holds", up), ("Upgraded less often when it holds", down)):
        if group:
            out += [f"**{title}:**", "",
                    table(["Also held", "Picked with it", "Expected", "n with it"],
                          [[card_link(U, y, pages), f"{100 * s:.0f}%", f"{100 * w:.0f}%", num(n)] for y, s, w, n in group]), ""]
    return out + ["\"Expected\" = how often it is picked in the same acts without that card or relic. This is what the AI does, "
                  "not a measured gain. A card that is itself a top upgrade takes picks away just by being there.", ""]


def acts_line(U: Upgrades, card: str) -> str:
    """Where in the run the AI wants it most, from the screens alone."""
    acts = {a: U.screens(card, a) for a in (1, 2, 3)}
    have = {a: k / n for a, (n, k) in acts.items() if n >= 3000}
    if len(have) < 2:
        return ""
    best, worst = max(have, key=have.get), min(have, key=have.get)
    if have[best] - have[worst] < 0.02 or have[best] < 1.3 * have[worst]:
        return "about as often in every act"
    return f"most in Act {best} ({share(acts[best])}), least in Act {worst} ({share(acts[worst])})"


def boss_line(U: Upgrades, card: str) -> str:
    found = []
    for a, names in BOSSES.items():
        cells = [(b, *U.boss(card, a, i)) for i, b in enumerate(names)]
        cells = [(b, k / n) for b, n, k in cells if n >= 3000]
        if len(cells) == 3:
            total = sum(x for _, x in cells) / 3
            b, x = max(cells, key=lambda c: abs(c[1] - total))
            if total and abs(x - total) >= 0.02 and max(x / total, total / max(x, 1e-9)) >= 1.25:
                found.append((abs(x - total), f"{'more' if x > total else 'less'} before {b} ({100 * x:.0f}% against "
                              f"{100 * total:.0f}% across the Act {a} bosses)"))
    return "; ".join(t for _, t in sorted(found, reverse=True)[:2])


def change_lines(text: dict) -> list[str]:
    cost = lambda c: "X" if c == -1 else str(c)
    out = [f"- **Now** ({cost(text['cost'])} energy): {text['text']}",
           f"- **Upgraded** ({cost(text['cost_up'])} energy): {text['text_up']}"]
    if text["changes"]:
        out.append(f"- **Changes:** {', '.join(text['changes'])}.")
    return out + [""]


def section(U: Upgrades, card: str, text: dict, tiers: dict, pages: set) -> list[str]:
    i = U.ci[card]
    out = [HEAD, "", *change_lines(text)]
    t = tiers[0].get(card)
    rank = f"**Upgrade tier {t[0]}**, ranked {t[1]} of {len(tiers[0])} in the [upgrade tier list](../tier-lists/upgrades.md)." if t \
        else "**No upgrade tier:** too few runs could upgrade it to rank it."
    when = [x for x in (acts_line(U, card), boss_line(U, card)) if x]
    out += [rank + (f" The AI upgrades it {'; '.join(when)}." if when else ""), "", "### How often the AI upgrades it", ""]
    if card == "Searing Blow":
        out += ["Searing Blow can be upgraded any number of times (each time it gains more damage than the last), so it is "
                "offered again at every campfire. The shares below count every one of those times.", ""]
    rows = [[lab, share(U.screens(card, 0, s)), num(U.screens(card, 0, s)[0])]
            for lab, s in (("Campfire (smith)", CAMPFIRE), ("Events", EVENT), ("Neow", NEOW))
            if U.screens(card, 0, s)[0] >= 1000]
    if rows:
        out += [table(["Where", "Picked", "n"], rows), "",
                "Of the times this card could have been the upgrade, how often it was. Relics that upgrade (War Paint, "
                "Whetstone and Tiny House, like the Shining Light event) pick at random, so they are not in this count.", ""]
    else:
        out += ["Too few runs to say.", ""]
    rows = [[f"Act {a}", share(U.screens(card, a)), tiers[a][card][0] if card in tiers[a] else "–", num(U.screens(card, a)[0])]
            for a in (1, 2, 3) if U.screens(card, a)[0] >= 1000]
    if rows:
        out += ["**By act**", "", "At campfires. Shares tend to fall later partly because there is more to choose from.", "", table(["Act", "Picked", "Upgrade tier", "n"], rows), ""]
    rows = [[f"Act {a}: {b}", share(U.boss(card, a, k)), num(U.boss(card, a, k)[0])]
            for a, names in BOSSES.items() for k, b in enumerate(names) if U.boss(card, a, k)[0] >= 3000]
    if rows:
        out += ["**By act boss**", "", "At campfires. The boss is random and shown on the map from the start of the act.", "",
                table(["Act boss", "Picked", "n"], rows), ""]

    out += ["### What the upgrade is worth", ""]
    r, o, s = U.random_gain(card), U.offered_gain(card), U.smith_gain(card)
    if card == "Searing Blow":
        r = None
    rows = [["A random upgrade hit this card, not another (per copy)", gain(r), num(r["n"]) if r else "–"],
            ["Offered already upgraded (per offer)", gain(o), num(o["n"]) if o else "–"],
            ["Smithed it, not another card (correlation only)", gain(s), num(s["n"]) if s else "–"]]
    out += [table(["Test", "Wins per 100", "n"], rows), "",
            "Extra Heart wins per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.", "",
            "- **Random upgrade:** War Paint, Whetstone, Tiny House and Shining Light choose what they upgrade at random, so "
            "runs where they hit this card can be compared fairly with runs where they hit others. It says how good a target "
            "this card is compared with the deck's other upgradable cards, not what an upgrade is worth against none: a minus "
            "means the upgrade would have done more somewhere else. The cleanest test here, but only runs that got one of those.",
            "- **Offered upgraded:** whether a card reward arrives upgraded is random (Acts 2 and 3; runs holding the matching "
            "Egg are left out). It is per offer, so a card the AI rarely takes scores near zero however good the upgrade is."
            + (f" Taken {100 * o['take_up']:.0f}% when upgraded, {100 * o['take_plain']:.0f}% when plain." if o else ""),
            "- **Smithed:** same campfire floor, act and HP, both runs could upgrade this card. The AI chose which, for reasons "
            "such as its deck and the fight ahead, so this is a correlation and can point the wrong way.", "",
            "### What it goes with", ""]
    return out + goes_with(U, card, pages)


def bullet(U: Upgrades, card: str, text: dict, tiers: dict) -> str:
    t = tiers[0].get(card)
    what = ", ".join(text["changes"]) if text["changes"] else f"upgraded it reads: \"{text['text_up']}\""
    head = f"tier {t[0]} (rank {t[1]} of {len(tiers[0])})" if t else "not ranked"
    n, k = U.screens(card)
    often = f", picked {share((n, k))} of the times it could be at a campfire" if n >= MIN_SCREENS else ""
    what = what[0].upper() + what[1:]
    return f"{MARK} {head}{often}. {what}{'' if what.endswith(chr(34)) else '.'} [Details](#upgrade)."


def strip_page(page: str) -> str:
    """Takes out what an earlier run added."""
    lines = [x for x in page.split("\n") if not x.startswith(MARK)]
    if HEAD in lines:
        a = lines.index(HEAD)
        b = next((j for j in range(a + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
        del lines[a:b]
    return "\n".join(lines).rstrip("\n") + "\n"


def add_to_page(page: str, sec: list[str], line: str) -> str:
    lines = strip_page(page).rstrip("\n").split("\n")
    # the section goes before the synergies (cards) or events (starting cards)
    at = next((j for name in ("## Synergies and anti-synergies", "## Events") for j, x in enumerate(lines) if x == name),
              len(lines))
    lines[at:at] = sec
    first = next((j for j, x in enumerate(lines) if x.startswith("**Tier ")), None)
    if first is not None and line:  # the bullets under the first paragraph
        j = first + 2
        while j < len(lines) and lines[j].startswith("- "):
            j += 1
        if lines[first + 2].startswith("- "):
            lines.insert(j, line)
        else:
            lines[first + 2:first + 2] = [line, ""]
    return "\n".join(lines).rstrip("\n") + "\n"


def block(path: Path, name: str, body: str, before: str | None) -> None:
    """Puts body between markers in a page, replacing an earlier run's."""
    s = path.read_text(encoding="utf-8")
    a, b = f"<!-- {name} -->\n", f"<!-- /{name} -->\n"
    if a in s:
        i, j = s.index(a), s.index(b) + len(b)
        s = s[:i] + a + body + b + s[j:]
    else:
        i = s.index(before) if before else len(s)
        s = s[:i] + a + body + b + ("\n" if before else "") + s[i:]
    path.write_text(s, encoding="utf-8", newline="\n")


def images(U: Upgrades, tiers: dict, out: Path, tierdraw: str) -> None:
    sys.path.insert(0, tierdraw)
    from tierdraw import CREDIT, draw
    for act in (0, 1, 2, 3):
        rows = {}
        for c, (t, _) in sorted(tiers[act].items(), key=lambda kv: kv[1][1]):
            rows.setdefault(t, []).append((c, f"picked {share(U.screens(c, act))}", False))
        tag, lab = (f"act{act}", f"Act {act}") if act else ("all", "All acts")
        draw(str(out / f"upgrades-{tag}.jpg"), f"Upgrade tier list: {lab}",
             "Which upgrade the AI takes first at a campfire. \"picked\" = share of the times that card could be upgraded.",
             [(t, rows[t]) for t in "SABCDF" if t in rows],
             ["Tiers rank the AI's choices, not a measured gain in wins. Tiers are relative within this list.", CREDIT])


def list_page(U: Upgrades, tiers: dict, pages: set) -> str:
    link = lambda c: f"[{c}](../cards/{slug(c)}.md)" if slug(c) in pages else c
    rows = []
    for c, (t, rank) in sorted(tiers[0].items(), key=lambda kv: kv[1][1]):
        r = None if c == "Searing Blow" else U.random_gain(c)
        rows.append([link(c), t, str(rank), share(U.screens(c)),
                     *[tiers[a][c][0] if c in tiers[a] else "–" for a in (1, 2, 3)], gain(r), gain(U.offered_gain(c))])
    head = ["Card", "Tier", "Rank", "Picked", "Act 1", "Act 2", "Act 3", "Random upgrade", "Offered upgraded"]
    lines = ["# Upgrade tier list: A20 Ironclad", "", "[All tier lists](README.md) · played by an AI, not a human", "",
             "Which cards are the premium upgrades: what the AI upgrades first when it can choose, at a campfire.", "",
             "![Upgrades, all acts](../images/upgrades-all.jpg)", ""]
    for a in (1, 2, 3):
        lines += [f"<details><summary>Upgrades: Act {a}</summary>", "", f"![Upgrades, act {a}](../images/upgrades-act{a}.jpg)", "",
                  "</details>", ""]
    lines += ["## All of them", "", table(head, rows), "",
              "- **Tier and rank** come from the AI's choices: a card's strength is fitted so that the chance it is picked at "
              "a campfire is its strength over the sum of the strengths of everything that could be upgraded there "
              "([method](../METHOD.md#upgrades)). **It says what this AI wants upgraded, not how many wins the upgrade adds.**",
              "- **Picked** = share of the campfire upgrades at which the card could have been the one. It depends on what "
              "else was in the deck, so the rank can differ a little from the order of this column.",
              "- **Random upgrade** and **Offered upgraded** are the two randomized tests, in extra Heart wins per 100 runs. "
              "**Random upgrade** (per copy) = a random upgrade landed on this card rather than on another, so a minus means "
              "a worse target, not a harmful upgrade. **Offered upgraded** (per offer) = the card reward arrived upgraded "
              "rather than plain. Both are much noisier than the choices, and for many cards cannot tell a difference. See "
              "each card's page.", ""]
    lines += advice(U, tiers)
    return "\n".join(lines) + "\n"


def advice(U: Upgrades, tiers: dict) -> list[str]:
    """What this shows about claims on the Future Work list."""
    def tally(f) -> tuple[int, int, int]:
        found = [r for r in (f(c) for c in tiers[0] if c != "Searing Blow") if r]
        return (sum(r["gain"] > 2 * r["se"] for r in found), sum(r["gain"] < -2 * r["se"] for r in found), len(found))

    up, down, n = tally(U.offered_gain)
    up2, down2, n2 = tally(U.random_gain)
    n1, k1 = U.screens("Bash", 1)
    return ["## What this says about common advice", "",
            "Claims from the [Future Work list](../future-work/README.md). These are partial answers, not finished tests.", "",
            f"- **CW-1, \"prefer an upgraded card reward\":** of {n} cards with enough upgraded offers, arriving upgraded is "
            f"clearly better for {up}, clearly worse for {down}, and too close to tell for the other {n - up - down}.",
            f"- **CW-32, \"if an upgrade is on offer, take it\":** not tested here (nothing compares taking an upgrade with "
            f"passing it up or resting). Where it lands does matter: of {n2} cards with enough random upgrades, hitting this "
            f"card beat hitting another for {up2}, did clearly worse for {down2}, and was too close to tell for the rest.",
            f"- **CW-37, \"Bash is an early upgrade priority\":** not for this AI. In Act 1 it picks Bash {share((n1, k1))} of "
            f"the times it could (upgrade tier {tiers[1]['Bash'][0] if 'Bash' in tiers[1] else '–'} in Act 1).", ""]


METHOD = """## Upgrades

The [upgrade tier list](tier-lists/upgrades.md) and the Upgrade section of each card page.

- **Priority:** at every campfire upgrade, event upgrade and Neow upgrade, the deck is rebuilt and the cards that could
  have been upgraded are listed. "Picked" is the share of those screens where the card was the one. The tier list fits one
  strength per card so that P(picked) = strength / sum of strengths on offer (a Plackett-Luce model, every 10th game), so
  a card is not marked down for sharing decks with better upgrades. Tiers cut the log strength at the same standard
  deviations as the other lists. It is the AI's preference, not a measured gain.
- **Random upgrades** (War Paint, Whetstone, Tiny House, Shining Light): among runs that got one, which cards it hit is
  random. A card hit is compared with another card hit instead (not with no upgrade). Compared within the same source, floor band, number of cards it could have hit and copies held. Events where the
  number of upgrades seen on that floor does not match (the run ended first, or something else upgraded too) are dropped.
- **Offered upgraded:** card rewards with the card upgraded against plain, same act, room and floor. Runs holding the Egg
  that upgrades that card type are left out. Acts 2 to 4 only; Act 1 rewards are never upgraded.
- **Smithed:** runs that upgraded the card against runs that upgraded something else while it was available, same act,
  floor and HP band. The choice is the AI's, so this is correlation.
- A number needs 3,000+ cases and a range no wider than ±1.0, or it reads "too few runs".
- Code: `upgrade_extract.py`, `upgrade_stats.py`, `upgrade_pages.py`, `upgrade_text.py` (card text from the game).

"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("repo")
    ap.add_argument("--work", default="work/upgrades")
    ap.add_argument("--tierdraw", help="folder holding tierdraw.py (default: the clone's code/)")
    a = ap.parse_args()
    repo = Path(a.repo)
    U = Upgrades(a.work)
    text = json.loads((HERE / "upgrade_text.json").read_text(encoding="utf-8"))
    pages = {p.stem for p in (repo / "cards").glob("*.md")} - {"README"}
    ours = [c for c in text if slug(c) in pages]
    assert len(ours) == len(pages), ("card pages without upgrade text", pages - {slug(c) for c in ours})
    ranked = [c for c in text if c in U.ci]
    tiers = {act: U.tiers(act, ranked) for act in (0, 1, 2, 3)}
    for c in ours:
        path = repo / "cards" / f"{slug(c)}.md"
        line = "" if c in STARTERS else bullet(U, c, text[c], tiers)
        path.write_text(add_to_page(path.read_text(encoding="utf-8"), section(U, c, text[c], tiers, pages), line),
                        encoding="utf-8", newline="\n")
    images(U, tiers, repo / "images", a.tierdraw or str(repo / "code"))
    (repo / "tier-lists" / "upgrades.md").write_text(list_page(U, tiers, pages), encoding="utf-8", newline="\n")
    acts = "".join(f"<details><summary>Upgrades: Act {x}</summary>\n\n![Upgrades, act {x}](../images/upgrades-act{x}.jpg)\n\n</details>\n\n"
                   for x in (1, 2, 3))
    block(repo / "tier-lists" / "README.md", "upgrades",
          "## Upgrades\n\nWhich cards are the premium upgrades: what the AI upgrades first at a campfire. It ranks the AI's "
          "choices, not a measured gain. [Full table with ranks and the two randomized tests](upgrades.md).\n\n"
          "![Upgrades, all acts](../images/upgrades-all.jpg)\n\n" + acts, "## Elite and chest relics")
    readme = repo / "tier-lists" / "README.md"
    s = readme.read_text(encoding="utf-8")
    if "(#upgrades)" not in s:
        s = s.replace("- [Card rewards](#card-rewards)\n", "- [Card rewards](#card-rewards)\n- [Upgrades](#upgrades)\n", 1)
        readme.write_text(s, encoding="utf-8", newline="\n")
    front = repo / "README.md"
    front.write_text(front.read_text(encoding="utf-8").replace("Card, relic, potion and event tier lists, by act: card rewards,",
                     "Card, upgrade, relic, potion and event tier lists, by act: card rewards, upgrades,"),
                     encoding="utf-8", newline="\n")
    index = repo / "cards" / "README.md"
    s = index.read_text(encoding="utf-8")
    if "tier-lists/upgrades.md" not in s:
        last = "- Upgraded and plain copies count together unless a table says otherwise."
        assert last in s
        index.write_text(s.replace(last, last + "\n- Which cards to upgrade first: the [upgrade tier list](../tier-lists/upgrades.md), "
                                   "and the Upgrade section of each guide."), encoding="utf-8", newline="\n")
    block(repo / "METHOD.md", "upgrade-method", METHOD, "## Checks\n")
    for f in ("upgrade_extract.py", "upgrade_stats.py", "upgrade_pages.py", "upgrade_text.py", "upgrade_text.json"):
        shutil.copyfile(HERE / f, repo / "code" / f)
    print(f"{len(ours)} card pages, {len(tiers[0])} cards ranked, from {U.files} extract files")


if __name__ == "__main__":
    main()
