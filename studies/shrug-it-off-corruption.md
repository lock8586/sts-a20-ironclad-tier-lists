# Shrug It Off with Corruption: can you have too many?

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

A popular saying: with Corruption (every Skill costs 0 and is exhausted) you cannot have too many Shrug It Offs (8 Block, draw a card). It is ticket CW-12 of [Test Conventional Wisdom](../future-work/README.md).

## The short answer

- **With Corruption it holds, as far as we tested.** Up to 8 extra copies never made things measurably worse. From none added to 8 added, Heart kills went from 97.0% to 98.4% and damage taken from 19.5% to 11.2% of max HP. Most of the win rate gain is in by 4; damage keeps falling after that.
- **Without Corruption there is a limit.** The gain was largest at about 2 added (95.1% against 93.4% with none) and gone at 8 (93.2%).
- **The price** is slightly longer fights.

## With Corruption

Each bar is the same positions with more copies, against adding none.

![With Corruption](charts/shrug-it-off-corruption-corr.svg)

6,203 positions. **HP lost** = damage over the next six fights, as a share of max HP (lower is better).

<details>
<summary title="Show the table">▦ Table</summary>

| Copies added | Heart win rate | Against none | HP lost | Against none | Turns per fight |
|---|---:|---:|---:|---:|---:|
| None added | 97.0% | – | 19.5% | – | 5.43 |
| 1 added | 97.7% | +0.7 ±0.4 | 17.1% | -2.4 ±0.6 | 5.50 |
| 2 added | 97.7% | +0.7 ±0.5 | 15.3% | -4.2 ±0.6 | 5.57 |
| 4 added | 98.3% | +1.3 ±0.4 | 13.5% | -6.0 ±0.6 | 5.70 |
| 8 added | 98.4% | +1.3 ±0.5 | 11.2% | -8.3 ±0.6 | 6.01 |

</details>

### By copies already in the deck

Still no harm when the deck already had three or more.

![By copies already held](charts/shrug-it-off-corruption-held.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already had | +1 | +2 | +4 | +8 | Positions |
|---|---:|---:|---:|---:|---:|
| 0 | +1.0 ±0.9 | +1.5 ±1.0 | +2.5 ±1.0 | +2.3 ±1.0 | 1,779 |
| 1 | (+0.6 ±0.7) | (+0.2 ±0.8) | +0.9 ±0.8 | +1.2 ±0.8 | 2,127 |
| 2 | +0.7 ±0.7 | +0.9 ±0.8 | +0.9 ±0.8 | +0.9 ±0.8 | 1,373 |
| 3+ | (+0.2 ±0.9) | (0.0 ±1.0) | (+0.4 ±1.0) | (+0.5 ±1.1) | 924 |

</details>

## Without Corruption

The same test on decks that did not hold Corruption.

![Without Corruption](charts/shrug-it-off-corruption-plain.svg)

3,138 positions. **HP lost** = damage over the next six fights, as a share of max HP (lower is better).

<details>
<summary title="Show the table">▦ Table</summary>

| Copies added | Heart win rate | Against none | HP lost | Against none | Turns per fight |
|---|---:|---:|---:|---:|---:|
| None added | 93.4% | – | 37.6% | – | 5.61 |
| 1 added | 94.8% | +1.4 ±1.0 | 33.1% | -4.5 ±0.9 | 5.82 |
| 2 added | 95.1% | +1.8 ±1.0 | 30.4% | -7.2 ±1.0 | 6.02 |
| 4 added | 94.7% | +1.3 ±1.0 | 29.2% | -8.4 ±1.1 | 6.41 |
| 8 added | 93.2% | (-0.2 ±1.2) | 31.4% | -6.2 ±1.2 | 7.18 |

</details>

## What the 5,000,000 games show

Card rewards that offered Shrug It Off (2.3M with Corruption in the deck, 7.5M without): runs that took it against runs that did not, at the same floor, act, HP and deck size. Heart wins per 100 runs.

| Copies already held | With Corruption | Without |
|---|---:|---:|
| 0 | -0.58 ±0.09 | -0.79 ±0.04 |
| 1 | -0.54 ±0.07 | -1.18 ±0.05 |
| 2 | -0.62 ±0.08 | -1.42 ±0.08 |
| 3 | -0.55 ±0.11 | -1.71 ±0.18 |
| 4 | -0.59 ±0.19 | -1.86 ±0.46 |
| 5 | -0.68 ±0.36 | -2.44 ±1.33 |

Every number is below zero, which does **not** show that Shrug It Off hurts. The AI chooses when to take a card, and it takes a block card more when its deck needs help. Most other Skills look the same way. What can be read is the shape: with Corruption the gap stays the same however many copies are held; without it, the gap grows.

## How the test works

Take a published game at a card reward where the AI picked Shrug It Off, and rebuild it exactly. Then give copies of it a deck with no new Shrug It Off (as if skipped), or with 1, 2, 4 or 8 more than it had, and let the same AI play the rest of the run. 9,341 positions, 47k runs. Every comparison is between runs from the same position and seed.

## Limits

- The extra copies are free. In a real run each one costs a card pick that could have gone to something else.
- The positions are ones where the AI wanted a Shrug It Off.
- Win rates here are already near 98% with Corruption, so there is little room left to move them.
- Copies were tested at 0, 1, 2, 4 and 8 added, not beyond.
- One AI, playing without search. ± is about a 95% range.

Code: [shrug_games.py](../code/shrug_games.py), [shrug_stats.py](../code/shrug_stats.py), [shrug_cells.py](../code/shrug_cells.py), [shrug_study.py](../code/shrug_study.py).
