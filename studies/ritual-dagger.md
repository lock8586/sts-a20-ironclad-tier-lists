# Is Ritual Dagger worth it?

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Ritual Dagger is an attack that starts at 15 damage and grows for the rest of the run every time it lands the killing blow (+3, or +5 upgraded; minions do not count). It Exhausts, so it can be fed at most once per fight unless something brings it back. There is one way to get it: **The Nest**, an Act 2 event, where you pay 6 HP ("Stay in Line") instead of taking 50 gold ("Smash and Grab").

These numbers come from 5,000,000 games by the Apotheosis AI.

## The short answer

- **The AI almost never wants it.** It took the dagger 1,687 times in 657k visits to The Nest (0.26%).
- **When it did, it did no better, and probably a little worse.** Those runs beat the Heart 95.3% of the time. Runs that passed on it in the same situation won 96.6%.
- **It usually stays modest.** Half the daggers end the run at 33 damage or less, one in ten reaches 68, and the biggest was 151.
- **There is no size where more damage starts to hurt** that these games can show. Feeding costs a little time, and the measurable cost is in the early feeds, not the late ones.

Read all of this as what happened in this AI's games, not as proof of cause: the AI chose when to take the dagger, and it picked unusual situations.

## When does the AI take it?

Mostly when HP is full and before the late part of Act 2. With little HP to spare it says no.

![How often it takes the dagger](charts/ritual-dagger-taken.svg)

It also takes it far more often with certain things already in hand:

| Holding | Takes it | Against all visits | Takes |
|---|---:|---:|---:|
| Runic Pyramid | 0.94% | 3.6x | 766 |
| Feed | 0.52% | 2.0x | 785 |
| Feel No Pain | 0.47% | 1.8x | 1,185 |
| Exhume | 0.47% | 1.8x | 362 |
| Apotheosis | 0.45% | 1.8x | 137 |
| Corruption | 0.42% | 1.6x | 618 |
| Dark Embrace | 0.35% | 1.4x | 747 |

## When is it good?

Each line compares runs that took the dagger with runs that passed on it **in the same situation** (floor, HP, deck size, HP lost in Act 1, and the card, relic or boss on that line). The number is extra Heart wins per 100 runs. Grey means it cannot be told from zero.

![Takes against passes](charts/ritual-dagger-wins.svg)

- Overall the takes came out behind, and no group is clearly and usefully ahead.
- The best-looking lines (Question Card, Snecko Eye, Apotheosis) are small groups of runs that were winning nearly every game anyway. With this many lines a few will look good by luck.
- The takes that look worst are early in Act 2 and below full HP, which suggests the 6 HP and the lost gold matter more than the card.
- **Upgrading it** raises each feed from +3 to +5. Whether to upgrade was also the AI's choice, so no win rate is compared for it; sizes are below.

### What it does to the fights that follow

The same comparison, fight by fight after The Nest: how much lower HP dips, and how many more turns the fight takes, than the same enemies cost the runs that passed.

![HP lost per fight](charts/ritual-dagger-fight-hp.svg)

![Turns per fight](charts/ritual-dagger-fight-turns.svg)

Blue is better, red is worse: a minus means more HP lost, or more turns, than the runs that passed. In Acts 2 and 3 the dagger runs took slightly less damage but longer fights. In Act 4 they took more damage.

## How big does it get?

![Damage at the end of the run](charts/ritual-dagger-size.svg)

| When | Middle run | Middle half | Top tenth from | Biggest | Runs |
|---|---:|---:|---:|---:|---:|
| Entering the Act 2 boss | 21 | 18 to 27 | 35 | 74 | 1,672 |
| Entering the first Act 3 boss | 30 | 23 to 45 | 59 | 126 | 1,588 |
| Entering the Heart | 35 | 25 to 50 | 69 | 151 | 1,568 |
| End of run, all | 33 | 24 to 50 | 68 | 151 | 1,687 |
| End of run, upgraded | 47 | 30 to 65 | 78 | 151 | 159 |
| End of run, not upgraded | 33 | 24 to 47 | 66 | 137 | 1,528 |
| End of run, won | 34 | 24 to 50 | 69 | 151 | 1,608 |
| End of run, lost | 25 | 18 to 33 | 52 | 74 | 79 |

- The middle run lands 5 kills with it (one in ten lands 12 or more, the most was 28). 5% never land one.
- In a fight where the dagger shows up, it gets the kill 35% of the time in Act 2, 33% of the time in Act 3, 16% of the time in Act 4.
- Lost runs have smaller daggers mostly because they ended early. It is not a sign that a bigger dagger wins.

## What does feeding it cost?

To get the dagger the kill, the AI sometimes has to hold off on finishing the enemy with something else. To measure that, take the first moment in each fight when **one enemy is left and another card in hand could finish it**. Then compare the fights where the dagger was in hand (it could be fed right now) with fights against the same enemies, at the same turn, where the dagger had already been used up. Those are the same runs, so deck strength mostly cancels.

| In that moment | Dagger in hand | Dagger used up |
|---|---:|---:|
| Did not end the fight right then | 43% | 33% |
| Extra turns after it | 0.64 | 0.38 |
| HP lost after it | 7.2 | 6.0 |

So holding out for the dagger happens in roughly 1 chance in 9, adds about 0.26 turns per chance, and costs about 1.1 HP per chance (range 0.6 to 1.6).

### Does the cost change as the dagger grows?

![HP paid to feed](charts/ritual-dagger-wait-hp.svg)

| Dagger size | Extra times it held off, per 100 | Extra turns | Extra HP lost | Chances |
|---|---:|---:|---:|---:|
| All sizes | +11 (+9 to +12) | +0.26 (+0.20 to +0.32) | +1.1 (+0.6 to +1.6) | 2,836 |
| 15-29 | +12 (+9 to +14) | +0.28 (+0.21 to +0.35) | +1.6 (+1.1 to +2.2) | 2,053 |
| 30-49 | +9 (+5 to +13) | +0.26 (+0.14 to +0.39) | (+0.4: -0.5 to +1.3) | 610 |
| 50-79 | (+3: -4 to +10) | (+0.06: -0.12 to +0.29) | -2.0 (-3.7 to -0.3) | 167 |

The measurable cost is at small sizes. At 50 and up the extra waiting and HP loss are no longer visible, but those are far fewer fights, mostly in runs going very well, so read it as "no cost shows", not "feeding helps". (Only a handful of chances exist at 80 or more, too few to show.)

A bigger dagger also gets the kill more often when it is played:

| Dagger size | Fights it was drawn | Plays that kill | Fights it got a kill |
|---|---:|---:|---:|
| 15-29 | 20k | 31% | 27% |
| 30-49 | 7,132 | 44% | 40% |
| 50-79 | 2,365 | 52% | 52% |
| 80+ | 198 | 50% | 52% |

## Is there a point where more growth hurts?

Not one that shows. To avoid the trap that long runs simply have more time to grow it, every run is measured from the same point, its first Act 3 fight, and compared with runs that passed on the dagger in the same situation. All three groups entered Act 3 with about the same share of their HP (96 to 98%).

| Damage entering Act 3 | Extra HP lost per fight | Extra wins per 100 | Holds Feed | Runs |
|---|---:|---:|---:|---:|
| 18 or less | +1.34 (+0.71 to +1.98) | (-0.1: -1.6 to +1.2) | 76% | 602 |
| 19-25 | (-0.05: -0.64 to +0.56) | (-0.9: -2.8 to +0.7) | 50% | 531 |
| over 25 | -2.27 (-2.80 to -1.72) | +1.3 (+0.1 to +2.6) | 11% | 528 |

Smaller daggers look worse here partly because many of those runs also hold Feed, which competes for the same kills. Without the Feed runs:

| Damage entering Act 3 | Extra HP lost per fight | Extra wins per 100 | Holds Feed | Runs |
|---|---:|---:|---:|---:|
| 23 or less | +1.28 (+0.49 to +2.06) | -3.5 (-6.5 to -1.0) | 0% | 319 |
| 24-31 | -1.12 (-1.96 to -0.31) | (-0.9: -3.5 to +1.4) | 0% | 279 |
| over 31 | -2.68 (-3.39 to -1.92) | (+1.5: -0.3 to +3.0) | 0% | 281 |

The runs with bigger daggers did **better** afterwards, not worse. That does not show the growth caused it: a strong deck both kills more (so its dagger grows) and loses less HP. These games cannot separate the two, so they give no size to stop at. What they do show is that the price of feeding is small, and paid mostly while the dagger is still small.

## Limits

- Only 1,687 takes, and the AI chose them. Comparisons match the situation, not the AI's reason.
- A human who plans around the dagger may get much more out of it than this AI does.
- "Another card could finish it" uses the card's shown damage, so it misses some chances (multi-hit cards, Vulnerable). It misses them the same way in both columns. A fight where the dagger is used up also has a different hand.
- Ranges are 95%, from resampling whole games. Numbers in brackets include zero.

## How this was counted

All 1,687 games that took the dagger were replayed from their seeds to read its damage at every step. Passing runs come from the 5M-game tables. HP lost means how far HP dipped during a fight. Code: [dagger_extract.py](../code/dagger_extract.py), [dagger_stats.py](../code/dagger_stats.py), [dagger_study.py](../code/dagger_study.py).
