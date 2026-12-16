# Snecko Eye: the draw or the random costs?

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Snecko Eye does two things: you draw 2 more cards each turn, and every card you draw gets a random cost from 0 to 3. To see which half matters, a copy of the game engine hands them out one at a time.

## The short answer

**The draw is the good half. The random costs are the price you pay for it.**

Heart win rate in runs where the AI picked Snecko Eye after the Act 1 boss, with what it got swapped for one half or nothing:

| Given at the pick | Heart win rate |
|---|---:|
| +2 draw only | 97.9% |
| Snecko Eye (both) | 96.6% |
| Nothing | 76.5% |
| Random costs only | 37.6% |

- **Split between the two halves,** the draw is worth +40 wins per 100 runs and the random costs -20, for Snecko Eye's +20.
- **The draw covers for the costs.** Random costs alone are a disaster, but with two more cards in hand a bad roll matters much less.
- **Picked after the Act 2 boss** it looks the same: the draw +21, the random costs -13.

## How the test works

Take a published game where the AI picked Snecko Eye, and rebuild it exactly up to that boss relic screen. Then give one copy each of the following, and let the same AI play the rest of the run:

- **Snecko Eye:** both halves, the real relic.
- **+2 draw only:** two more cards a turn, costs as printed.
- **Random costs only:** the game's Confused effect in every fight, five cards a turn.
- **Nothing:** no boss relic.

## Results

### Picked after the Act 1 boss

![Picked after the Act 1 boss](charts/snecko-eye-took-relic1.svg)

4,000 runs. Each half's share of Snecko Eye's effect: the draw +40.1 ±1.1 wins per 100 runs, the random costs -20.1 ±0.9.

<details>
<summary title="Show the table">▦ Table</summary>

| Given | Heart win rate | Against nothing |
|---|---:|---:|
| +2 draw only | 97.9% | +21.3 ±1.3 |
| Snecko Eye | 96.6% | +20.1 ±1.4 |
| Nothing | 76.5% | – |
| Random costs only | 37.6% | -38.9 ±1.8 |

</details>

### Picked after the Act 2 boss

![Picked after the Act 2 boss](charts/snecko-eye-took-relic2.svg)

4,000 runs. Each half's share of Snecko Eye's effect: the draw +21.1 ±1.0 wins per 100 runs, the random costs -12.8 ±0.8.

<details>
<summary title="Show the table">▦ Table</summary>

| Given | Heart win rate | Against nothing |
|---|---:|---:|
| +2 draw only | 98.8% | +10.1 ±1.0 |
| Snecko Eye | 97.0% | +8.3 ±1.0 |
| Nothing | 88.7% | – |
| Random costs only | 64.9% | -23.8 ±1.5 |

</details>

## By the deck's average card cost

Picked after the Act 1 boss. Extra Heart wins per 100 runs against nothing.

![By deck cost](charts/snecko-eye-cost-took.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | +2 draw only | Random costs only | Snecko Eye | Runs |
|---|---:|---:|---:|---:|
| Cost under 1.00 | +27.6 ±11.8 | -43.1 ±13.1 | (+6.9 ±11.9) | 58 |
| Cost 1.00 to 1.11 | +20.4 ±2.7 | -48.0 ±3.5 | +17.8 ±2.8 | 928 |
| Cost 1.11 to 1.19 | +22.2 ±2.4 | -41.6 ±3.2 | +21.2 ±2.5 | 1,241 |
| Cost 1.19 and up | +21.0 ±2.0 | -32.1 ±2.7 | +20.9 ±2.0 | 1,773 |

</details>

## Card costs: picked against passed

From the 5,000,000 published games: the runs offered Snecko Eye after the Act 1 boss, 348k that picked it and 323k that passed.

### Deck at the moment of the offer

The AI picks it with decks that are already expensive.

![Deck at the moment of the offer](charts/snecko-eye-costs-deck-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card cost | Act 1: picked | Act 1: passed | Act 2: picked | Act 2: passed |
|---|---:|---:|---:|---:|
| 0 | 7.0% | 11.6% | 11.4% | 16.5% |
| 1 | 67.2% | 67.7% | 60.9% | 60.1% |
| 2 | 16.5% | 13.6% | 18.8% | 16.2% |
| 3 or more | 3.6% | 1.6% | 4.3% | 2.7% |
| X | 0.3% | 0.2% | 0.3% | 0.3% |
| Unplayable | 5.3% | 5.4% | 4.2% | 4.3% |

</details>

### Cards added afterwards

Once it has it, the AI drafts more 2-cost cards and fewer 0-cost ones.

![Cards added afterwards](charts/snecko-eye-costs-added-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card cost | Act 1: picked | Act 1: passed | Act 2: picked | Act 2: passed |
|---|---:|---:|---:|---:|
| 0 | 8.4% | 21.8% | 9.5% | 24.5% |
| 1 | 54.4% | 55.8% | 58.4% | 55.4% |
| 2 | 29.6% | 17.2% | 27.3% | 16.0% |
| 3 or more | 6.7% | 4.2% | 3.8% | 2.6% |
| X | 0.3% | 0.1% | 0.1% | 0.1% |
| Unplayable | 0.7% | 0.9% | 0.8% | 1.4% |

</details>

## Limits

- These runs are the ones where the AI wanted Snecko Eye. Decks where it passed were tested too: the draw was still the good half, and the random costs hurt more.
- "Nothing" means no boss relic at all, so the gains are bigger than what Snecko Eye is worth over another relic. In the 5,000,000 games, being offered it after the Act 1 boss adds 1.3 Heart wins per 100 runs.
- The AI never saw only one half of the relic in training. It does see its hand, the costs and how many cards it draws.
- One AI, playing without search. ± = 2 standard errors, about a 95% range.

Code: [snecko_games.py](../code/snecko_games.py), [snecko_study.py](../code/snecko_study.py), [snecko_data.py](../code/snecko_data.py), [the engine patch](../code/patch_snecko_study.py).
