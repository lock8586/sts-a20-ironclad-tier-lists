"""STS-147: writes curses/ (a landing page with the tier list, one guide per curse) and images/curses-tiers.jpg.

    python curse_guides.py --results results.json --pay pay.json --out built [--events <clone>/events]

results.json comes from curse_extract.py + curse_stats.py (run where the index is), pay.json from curse_event_pay.py. Then
curse_publish.py <clone> <built> puts the pages into a clone of the public repo and charts.py draws the charts."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import guidelib as gl
import tierdraw

DISCLAIMER = ("> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the "
              "5,000,000 published games; the explanations are the AI's own.*")
ACTS = {"1": "Act 1", "2": "Act 2", "3": "Act 3", "4": "Act 4"}
# what the card does (the game's own text, short) and the one thing that makes it a different problem to the others
CARD = {
    "Clumsy": "Unplayable and Ethereal: it clogs one slot in your hand and vanishes at the end of the turn if you do not play something to exhaust it. It does nothing else.",
    "Curse of the Bell": "Unplayable, and it cannot be removed. It comes with the boss relic Calling Bell, which also gives three relics.",
    "Decay": "Unplayable. At the end of your turn, if it is in your hand, you take 2 damage.",
    "Doubt": "Unplayable. At the end of your turn, if it is in your hand, you gain 1 Weak.",
    "Injury": "Unplayable. It does nothing else: a dead card in the draw pile.",
    "Necronomicurse": "Unplayable, and it comes back if it is removed or exhausted. It comes with the relic Necronomicon.",
    "Normality": "Unplayable. While it is in your hand you cannot play more than 3 cards in a turn.",
    "Pain": "Unplayable. While it is in your hand you lose 1 HP every time you play another card.",
    "Parasite": "Unplayable. If it is removed from your deck, you lose 3 max HP.",
    "Regret": "Unplayable. At the end of your turn you lose 1 HP for every card in your hand.",
    "Shame": "Unplayable. At the end of your turn, if it is in your hand, you gain 1 Frail.",
    "Writhe": "Unplayable and Innate: it is in your opening hand every fight until you remove it.",
}
BOSS_ORDER = ["Slime Boss", "The Guardian", "Hexaghost", "Bronze Automaton", "The Champ", "The Collector", "Awakened One",
              "Time Eater", "Donu and Deca"]
HOW = {"SHOP": "Shop remove", "EVENT": "An event", "CAMPFIRE": "A campfire (or a card that removes)", "RELIC": "A relic",
       "removed": "Removed (how not recorded)", "kept": "Never removed"}


def hi(x):  # "+1.23 ±0.20"
    return gl.signed(x["effect"], x["se"])


def note_regret(results: dict, pay: list) -> list[str]:
    """Why Regret rates so mild given that it costs HP: the numbers that explain it."""
    rm = results["remove"]["Regret"]
    tot = sum(v["n"] for v in rm.values())
    gone = 100 * (1 - rm["kept"]["n"] / tot)
    gaps = [(v["n"], v["gap"]) for k, v in rm.items() if k != "kept" and v["gap"] is not None]
    gap = sum(n * g for n, g in gaps) / sum(n for n, _ in gaps)
    shop = 100 * rm["SHOP"]["n"] / tot
    gold = next(p["gold"] for p in pay if p["event"] == "Golden Shrine" and p["curse"] == "Regret")
    take = results["events"]["Golden Shrine"]["Regret"]
    return ["> **Why is Regret so mild when it costs HP?** It does cost HP (1 for every card left in your hand at the end of the turn), "
            f"but in these games it rarely stays long enough to matter. {gone:.0f}% of the runs that got it took it out again, on average "
            f"{gap:.0f} floors later, {shop:.0f}% of the time at a shop. Most Regrets come from the Golden Shrine, which paid about "
            f"{gold:.0f} gold with it, enough to cover the removal; runs that took it there did only {abs(take['effect']):.1f} Heart kills per 100 "
            "worse than runs that visited and declined. The likely reason the turns it sits in hand cost little is that the AI plays out "
            "most of its hand, so few cards are left to count, but the data here does not measure hand size, so that part is an explanation, "
            "not a result. The group that never removes it does badly, but it includes the runs that died before they could remove it.", ""]


def build(results: dict, pay: list, events_dir: Path | None) -> tuple[dict[str, str], list, dict]:
    C = results["curses"]
    order = sorted(C, key=lambda c: C[c]["by_act"]["2"]["effect"])  # worst first
    rows = [{"item": c, "extra": -C[c]["by_act"]["2"]["effect"], "se": C[c]["by_act"]["2"]["se"]} for c in order]
    mean = sum(r["extra"] for r in rows) / len(rows)  # zero is "no curse", so every curse is below it: rate each against the average curse
    sd = (sum((r["extra"] - mean) ** 2 for r in rows) / len(rows)) ** .5
    tier = {r["item"]: next(t for t, k in gl.CUTS if (r["extra"] - mean) / sd > k) for r in rows}
    # by hand: Decay scores 1.48 SD against the S cut of 1.5, and its range overlaps Normality's, so it sits in S with it
    tier["Decay"] = "S"
    rank = {c: i + 1 for i, c in enumerate(order)}
    total_n = {c: C[c]["n"] for c in C}

    def event_link(e: str) -> str:
        s = gl.slug(e.replace("(?)", ""))
        return f"[{e}](../events/{s}.md)" if events_dir and (events_dir / f"{s}.md").exists() else e

    def removed_share(c: str) -> float:
        rm = results["remove"][c]
        t = sum(v["n"] for v in rm.values())
        return 100 * (1 - rm.get("kept", {"n": 0})["n"] / t) if t else 0.0

    def removal_gap(c: str) -> float | None:
        rm = results["remove"][c]
        g = [(v["n"], v["gap"]) for k, v in rm.items() if k != "kept" and v["gap"] is not None]
        t = sum(n for n, _ in g)
        return sum(n * x for n, x in g) / t if t else None

    def pays(e: str, c: str) -> str:
        out = []
        for p in pay:
            if p["event"] == e and p["curse"] == c and p["n"] >= 1000:
                if p["gold"] >= 20:
                    out.append(f"+{p['gold']:.0f} gold")
                if p["max_hp"] >= 2:
                    out.append(f"+{p['max_hp']:.0f} max HP")
                elif abs(p["hp"]) >= 3 and p["max_hp"] < 2 and e != "Winding Halls":
                    out.append(f"{p['hp']:+.0f} HP")
        for g in results["gave"].get(f"{e}|{c}", []):
            out.append(g["item"])
        return ", ".join(out) or "(a random or untracked reward)"

    pages: dict[str, str] = {}
    for c in order:
        R = C[c]
        a2 = R["by_act"]["2"]
        sl = gl.slug(c)
        L = [f"# Curse: {c}", "", DISCLAIMER, "", f"[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human", ""]
        worse = "costs" if a2["effect"] < 0 else "adds"
        L += [f"**Tier {tier[c]}** among the 12 curses, ranked {rank[c]} of 12 (1 = the worst). A {c} that arrives in Act 2 {worse} "
              f"{abs(a2['effect']):.2f} Heart kills per 100 runs against similar runs with no curse at all. "
              f"It was in {gl.num(total_n[c])} of the 5.0M games and was taken out in {removed_share(c):.0f}% of them.", "",
              f"**What the card does:** {CARD[c]}", "",
              *(note_regret(results, pay) if c == "Regret" else []),
              "## How much it costs", "",
              "Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. "
              "[Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.", ""]
        t = [[f"Any act", hi(R), gl.num(R["n"])]]
        for a, x in sorted(R["by_act"].items()):
            t.append([ACTS[a], hi(x), gl.num(x["n"])])
        L += [gl.table(["Arrived in", "Wins per 100", "n runs"], t), ""]
        # where it comes from
        srcs = sorted(R["by_src"].items(), key=lambda kv: -kv[1]["n"])
        tot = sum(v["n"] for _, v in srcs)
        L += ["## Where it comes from", "",
              "The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses "
              "those. Sources under 300 runs are left out; \"other\" is every arrival with no event on that floor "
              "(a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), "
              "so those runs start ahead of the no-curse runs, which is why that row is often above zero.", ""]
        t = []
        for s, v in srcs:
            name = {"Neow": "Neow (a curse option)"}.get(s, event_link(s) if s not in ("other", "Calling Bell", "Necronomicon") else s)
            t.append([name, gl.num(v["n"]), gl.pct(v["n"], tot), hi(v)])
        L += [gl.table(["Source", "n runs", "Share", "Wins per 100"], t), ""]
        # events: take against decline
        evs = sorted(((e, d[c]) for e, d in results["events"].items() if c in d), key=lambda kv: -kv[1]["took"])
        if evs:
            L += ["## Worth taking for what comes with it?", "",
                  "Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, "
                  "deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.", ""]
            t = [[event_link(e), pays(e, c), hi(v), gl.num(v["took"]), gl.num(v["declined"])] for e, v in evs]
            L += [gl.table(["Event", "What came with it", "Wins per 100", "Took it", "Declined"], t), ""]
        # when it hurts most
        nw = []
        for opt, d in results["neow"].items():
            if c in d["curses"]:
                nw.append([opt, gl.signed(d["curses"][c]["effect"], d["curses"][c]["se"]), f"{d['curses'][c]['rate']:.1f}%", gl.num(d["curses"][c]["n"])])
        if nw:
            L += ["## When Neow gives it", "",
                  "When Neow's drawback is \"a curse\", **which** curse comes is random. So these runs compare the curses fairly with each other: "
                  "this curse against the other curses given for the same option.", "",
                  gl.table(["Neow option", "Wins per 100", "Heart kills", "n runs"], nw), ""]
        # removal
        rm = results["remove"][c]
        t = []
        for k in ("SHOP", "EVENT", "CAMPFIRE", "RELIC", "removed", "kept"):
            if k in rm and rm[k]["n"] >= 100:
                v = rm[k]
                t.append([HOW[k], gl.num(v["n"]), gl.pct(v["n"], sum(x["n"] for x in rm.values())), f"{v['rate']:.1f}%",
                          "–" if v["gap"] is None else f"{v['gap']:.1f}"])
        gap = removal_gap(c)
        L += ["## Getting rid of it", "",
              f"{removed_share(c):.0f}% of the runs that got it took it out again"
              + (f", on average {gap:.0f} floors later." if gap is not None else ".")
              + " Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, "
              "so a low number there is partly the cost of dying, not of the card.", "",
              gl.table(["Left the deck by", "n runs", "Share", "Heart kills", "Floors until removed"], t), ""]
        # neutralising relics
        t = []
        for k, v in R["by_neut"].items():
            t.append([k if k != "none" else "None of these", hi(v), gl.num(v["n"])])
        L += ["## Relics that blunt it", "",
              "Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. "
              "Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. "
              "Held when it arrived; the first of the five (in that order) is shown.", "",
              gl.table(["Held when it arrived", "Wins per 100", "n runs"], t), ""]
        # items
        its = results["items"].get(c, [])
        good = sorted([x for x in its if x["syn"] > 0], key=lambda x: -x["syn"])[:8]
        bad = sorted([x for x in its if x["syn"] < 0], key=lambda x: x["syn"])[:8]
        if good or bad:
            L += ["## What it works with and against", "",
                  "Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did "
                  "than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. "
                  "Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.", ""]
            for title, lst in (("Works with it", good), ("Works against it", bad)):
                if lst:
                    L += [f"### {title}", "", gl.table(["Item", "Kind", "Wins per 100"],
                                                      [[x["item"], x["kind"], gl.signed(x["syn"], x["se"] / 100 * 1) if False else f"{gl.plus(x['syn'])} ±{2 * x['se']:.2f}"] for x in lst]), ""]
        # bosses
        bs = results["boss"].get(c, {})
        none = results["boss"].get("none", {})
        t = [[b, f"{bs[b]['death']:.1f}", f"{none[b]['death']:.1f}", f"{bs[b]['dmg'] - none[b]['dmg']:+.1f}", gl.num(bs[b]["n"])]
             for b in BOSS_ORDER if b in bs and b in none]
        if t:
            L += ["## Against the bosses", "",
                  "Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same "
                  "runs as those that never did, so read the gap as a flag, not as the curse's own damage.", "",
                  gl.table(["Act boss", "Deaths per 100 fights", "No curse", "HP lost vs no curse", "n fights"], t), ""]
        see = {"Clumsy": "[Clumsy or a Strike: which should you remove?](../studies/clumsy-or-strike.md)",
               "Necronomicurse": "[Necronomicon: who takes it, and what changes](../studies/necronomicon.md)"}.get(c)
        L += [f"See also: {see}" if see else "See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)", "",
              "[All curse guides](README.md)", ""]
        pages[f"{sl}.md"] = "\n".join(L)

    # landing page
    L = ["# Curse guides: A20 Ironclad", "", DISCLAIMER, "", "[Main page](../README.md)", "",
         "How bad each curse is to end up with, from 5.0M games played by the Apotheosis AI (it wins 93.7% of them). "
         "These are that AI's results, not a human's. Ascender's Bane is in every run at Ascension 20 and cannot be removed, so it has no page.", "",
         "## Contents", "", "- [The tier list](#the-tier-list)", "- [How curses reach the deck](#how-curses-reach-the-deck)",
         "- [Are they worth taking for what comes with them?](#are-they-worth-taking-for-what-comes-with-them)",
         "- [When Neow gives you one](#when-neow-gives-you-one)", "- [One page per curse](#one-page-per-curse)", "",
         "## How to read this", "",
         "- **Wins per 100** = Heart kills per 100 runs that got the curse in Act 2, against runs with no curse at all in the same spot "
         "(same floor, HP quarter, deck size and gold). A negative number is a cost. [Method](../METHOD.md#curse-guides).",
         "- **Why Act 2.** Curses reach the deck at different times, and a curse that comes late costs less simply because less of the run is left. "
         "Act 2 is the one act in which all 12 arrive, so it is the like-for-like comparison. The other acts are on each page.",
         "- **Most can be removed, and the AI usually does.** " + ", ".join(f"{c} {removed_share(c):.0f}%" for c in order if removed_share(c) >= 50)
         + " of the runs that got them took them out again, usually within a few floors, so for these a curse is mostly the price of the removal "
         "(gold, and a removal that did not go on a Strike) plus the turns it sat in hand. " + ", ".join(c for c in order if removed_share(c) < 50)
         + " mostly stay: Necronomicurse and Curse of the Bell cannot be removed, removing Parasite costs 3 max HP, and Clumsy fades on its own.",
         "- ± = 2 standard errors, about a 95% range. (Brackets) = that range includes zero. **n** is the number of runs.", "",
         "## The tier list", "",
         "Tier S is the worst curse to end up with, F the mildest. Tiers are relative: each curse against the average curse, in standard deviations of this list (the same cuts as the other lists).", "",
         "![Curses tier list](../images/curses-tiers.jpg)", "",
         "Decay is in S by hand: it misses the cut by 0.02 standard deviations and cannot be told apart from Normality "
         f"({hi(C['Decay']['by_act']['2'])} against {hi(C['Normality']['by_act']['2'])}).", ""]
    t = []
    for c in order:
        R = C[c]
        top = max(R["by_src"].items(), key=lambda kv: kv[1]["n"])[0]
        t.append([f"[{c}]({gl.slug(c)}.md)", tier[c], hi(R["by_act"]["2"]), hi(R), f"{removed_share(c):.0f}%", top if top != "other" else "other", gl.num(R["n"])])
    L += [gl.table(["Curse", "Tier", "Wins per 100", "Any act", "Taken out", "Main way in", "n runs"], t), ""]
    # sources
    L += ["## How curses reach the deck", "",
          "Where the first copy came from, by the floor and event it arrived on. \"Neow\" is a curse option; \"other\" is every arrival with no event on that floor.", ""]
    t = []
    for c in order:
        srcs = sorted(C[c]["by_src"].items(), key=lambda kv: -kv[1]["n"])
        tot = sum(v["n"] for _, v in srcs)
        t.append([f"[{c}]({gl.slug(c)}.md)"] + [", ".join(f"{(event_link(s) if s not in ('other', 'Neow') else s)} {100 * v['n'] / tot:.0f}%" for s, v in srcs[:3])])
    L += [gl.table(["Curse", "Main sources"], t), ""]
    # events table
    L += ["## Are they worth taking for what comes with them?", "",
          "Runs that took the curse at an event against runs that visited the same event and did not, matched on act, HP, deck size and gold. "
          "It is the curse and its reward together, and the AI chose.", ""]
    ev = sorted(((e, c, v) for e, d in results["events"].items() for c, v in d.items() if v["took"] >= 1500), key=lambda x: -x[2]["effect"])
    L += [gl.table(["Event", "Curse", "What came with it", "Wins per 100", "Took it"],
                   [[event_link(e), f"[{c}]({gl.slug(c)}.md)", pays(e, c), hi(v), gl.num(v["took"])] for e, c, v in ev]), ""]
    # neow
    L += ["## When Neow gives you one", "",
          "Neow's \"a curse\" drawback hands out a random curse, so this is the fair comparison of the curses with each other: each against "
          "the others for the same option. Taking the option at all is the AI's choice and is rated on the [Neow pages](../neow/README.md).", ""]
    for opt, d in results["neow"].items():
        L += [f"### {opt[0].upper() + opt[1:]}", "", f"{gl.num(d['n'])} runs, {100 * d['p']:.1f}% Heart kills.", ""]
        t = [[f"[{c}]({gl.slug(c)}.md)", gl.signed(v["effect"], v["se"]), f"{v['rate']:.1f}%", gl.num(v["n"])]
             for c, v in sorted(d["curses"].items(), key=lambda kv: -kv[1]["effect"])]
        L += [gl.table(["Curse", "Wins per 100", "Heart kills", "n runs"], t), ""]
    L += ["## One page per curse", ""] + [f"- [{c}]({gl.slug(c)}.md): tier {tier[c]}" for c in order] + [""]
    pages["README.md"] = "\n".join(L)

    chips = {}
    for c in order:
        chips.setdefault(tier[c], []).append((c, f"{C[c]['by_act']['2']['effect']:+.2f} · in {gl.num(C[c]['n'])}", False))
    img = [(t, chips[t]) for t in gl.TIER_ORDER if t in chips]
    return pages, img, tier


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--pay", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--events")
    a = ap.parse_args()
    res = json.load(open(a.results))
    pay = json.load(open(a.pay))
    pages, img, _ = build(res, pay, Path(a.events) if a.events else None)
    out = Path(a.out)
    (out / "curses").mkdir(parents=True, exist_ok=True)
    (out / "images").mkdir(parents=True, exist_ok=True)
    for name, text in pages.items():
        (out / "curses" / name).write_text(text, encoding="utf-8", newline="\n")
    tierdraw.draw(str(out / "images" / "curses-tiers.jpg"), "Curses tier list",
                  "Heart kills per 100 runs against runs with no curse, for a curse that arrives in Act 2 (S = the costliest curse).",
                  img, ["Tiers are relative within this list: S is the worst curse to end up with, F the mildest. Ascender's Bane is in every run and is not ranked.",
                        tierdraw.CREDIT], chip_w=230)
    print(len(pages), "pages ->", out)


if __name__ == "__main__":
    main()
