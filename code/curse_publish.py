"""Puts the curse guides into a clone of the public repo. Does not commit or push.

    python curse_publish.py <clone folder> <folder curse_guides.py wrote to, holding curses/ and images/> <results.json> <pay.json>

Safe to rerun. Then run guides/charts.py (this repo's copy: the public code/charts.py is older than the published pages) on the clone.
Then in the clone: read the diff, commit with the GitHub no-reply address, and use publish.py dev (never push to public)."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
clone, built, results, pay = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4]


def edit(name: str, old: str, new: str, mark: str) -> None:
    p = clone / name
    s = p.read_text(encoding="utf-8")
    if mark in s:
        return
    assert s.count(old) == 1, (name, old)
    p.write_text(s.replace(old, new), encoding="utf-8", newline="\n")


shutil.copytree(built / "curses", clone / "curses", dirs_exist_ok=True)
shutil.copyfile(built / "images" / "curses-tiers.jpg", clone / "images" / "curses-tiers.jpg")
for f in ("curse_extract.py", "curse_stats.py", "curse_event_pay.py", "curse_guides.py", "curse_publish.py"):
    shutil.copyfile(HERE / f, clone / "code" / f)
shutil.copyfile(results, clone / "code" / "curse_results.json")
shutil.copyfile(pay, clone / "code" / "curse_pay.json")

edit("README.md", "## [Enemy Guides](enemies/README.md)", """## [Curse Guides](curses/README.md)

A curse tier list, and one page per curse: how much it costs when it arrives, where it comes from, whether the event that
gave it was worth it, how it gets removed, and what goes with it or against it.

## [Enemy Guides](enemies/README.md)""", "## [Curse Guides]")

edit("tier-lists/README.md", "- [Neow](#neow)\n", "- [Neow](#neow)\n- [Curses](#curses)\n", "- [Curses](#curses)")
edit("tier-lists/README.md", "## How the numbers are made\n", """## Curses

How bad each curse is to end up with (Ascender's Bane is in every run and is not ranked). [One page per curse](../curses/README.md).

![Curses tier list](../images/curses-tiers.jpg)

## How the numbers are made
""", "## Curses\n")

edit("METHOD.md", "## Checks\n", """## Curse guides

The pages in [curses/](curses/README.md) cannot use the offered-vs-not comparison: a curse is rarely offered by chance and then
declined. Most arrive through a choice the AI made (an event, a Neow option), so the guides compare in three ways, and say which
is which.

- **Against runs with no curse, in the same spot.** For each curse, the runs that got it (first copy only) are compared with runs
  that never got any curse, in the same cell: floor, HP quarter, deck size (bands of 5) and gold (bands of 100) on the floor
  before. The number is Heart kills per 100 runs, weighted and with a standard error as in [the calculation](#the-calculation).
  Ascender's Bane is in every run and is not rated. The **tier list uses Act 2 arrivals**: every curse can arrive in Act 2, so it is
  the one like-for-like act. Tiers are cut in standard deviations of the list **around the average curse** (zero here means "no
  curse", so every curse is below it). Decay is placed in S by hand: it misses the cut by 0.02 standard deviations and its range overlaps Normality's.
- **Took it vs declined it, per event.** For events that give a curse, runs that took it against runs that visited the same event
  and did not, matched on act, HP, deck size and gold. That is the curse **and** the reward together; the choice is the AI's.
- **Neow's random draw.** When Neow's drawback is "a curse", which curse comes is random, so curses are compared with each other
  within the same Neow option. This is the cleanest comparison, and it only covers curses Neow can give.
- **Removal, relics and bosses are descriptive.** Who removes a curse, who holds Omamori or Blue Candle, and which boss a curse
  holder meets are not random, so those tables are labelled as leads. Runs that never remove a curse include the runs that
  died first.
- **What it works with and against:** among runs that held the curse, how much better runs holding an item (card, relic, potion)
  did than runs without it, **minus** the same gap in no-curse runs at one floor per act (8, 25, 42). Only items at least 4
  standard errors from zero are shown; holding an item is the AI's choice.

Code: `curse_extract.py` (sums, one pickle per part), `curse_stats.py`, `curse_event_pay.py`, `curse_guides.py`; the sums behind the
pages are in `code/curse_results.json` and `code/curse_pay.json`.

## Checks
""", "## Curse guides")

edit("code/README.md", "## Differences from the images in this repo", """## 12. Curse guides

Needs `index` (step 3). `curse_extract.py` takes a few minutes with 2 workers:

```
python curse_extract.py --index index --out work/curses --parts 0 500 --workers 2
python curse_stats.py work/curses curse_results.json
python curse_event_pay.py index curse_pay.json 100
python curse_guides.py --results curse_results.json --pay curse_pay.json --out built --events ../events
```

## Differences from the images in this repo""", "## 12. Curse guides")
edit("code/README.md", "| `tierdraw.py` |", """| `curse_extract.py`, `curse_stats.py`, `curse_event_pay.py`, `curse_guides.py` | the curse guides in `curses/` and their tier image |
| `tierdraw.py` |""", "| `curse_extract.py`, `curse_stats.py`")
print("done:", clone)
