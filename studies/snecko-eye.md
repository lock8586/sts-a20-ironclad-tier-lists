# Snecko Eye: the draw or the random costs?

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

**Preliminary:** the single fights below are a first sample, and the whole-run test is still running. Numbers will change a little.

Snecko Eye does two things: you draw 2 more cards each turn, and every card you draw gets a random cost from 0 to 3. The game has no relic that does only one of them, so this test makes them in a copy of the game engine.

## The short answer

**The draw is the good half. The random costs are the price you pay for it.**

- **+2 draw alone** saves 5.4 HP per fight over having nothing.
- **Random costs alone** lose 13.7 HP per fight.
- **Snecko Eye, both together,** loses 2.2 HP per fight on decks that were built without it. That is 6 HP better than the two halves added up: with more cards in hand, a bad roll matters less, because you have other cards to play.
- **Split fairly between them,** the draw is worth +8.4 HP per fight and the random costs -10.6.
- **Deck cost decides it.** The draw is worth about the same in every deck (+7 to +9). The random costs hurt a cheap deck far more (-19 in the cheapest quarter, -4 in the most expensive), so the whole relic goes from -10 to +3.
- **In real games** the AI drafts for it and takes it mostly with expensive decks. Being offered it after the Act 1 boss adds 1.3 Heart wins per 100 runs, from -0.8 with the cheapest decks to +3.0 with the most expensive.

## How the test works

A published game can be rebuilt exactly from its seed and the moves made. So one position is rebuilt several times, each copy gets one of these, and the same AI plays on:

- **Nothing** (the baseline).
- **+2 draw only:** two more cards a turn, costs as printed.
- **Random costs only:** the game's Confused effect from the start of each fight, five cards a turn.
- **Snecko Eye:** both, the real relic.

## Same fight, same deck

2,887 elite and boss fights taken from published games, each played 5 ways from the same deck, HP, relics and potions. These decks were built without Snecko Eye.

![Each half's share](charts/snecko-eye-share.svg)

A half's share is its effect averaged over two cases: added alone, and added to the other half. The two shares add up to Snecko Eye's total.

### HP saved per fight

Compared with nothing. A death counts as losing all remaining HP.

![HP saved per fight](charts/snecko-eye-fight-hp.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| All fights | +5.4 ±0.4 | -13.7 ±0.9 | -2.2 ±0.8 | +6.0 ±0.8 | 2,887 |
| Act 1 elites | +7.7 ±1.0 | -4.5 ±1.6 | +7.4 ±1.2 | +4.2 ±1.5 | 366 |
| Act 1 boss | +11.4 ±1.3 | -9.3 ±2.1 | +8.2 ±1.8 | +6.1 ±2.0 | 362 |
| Act 2 elites | +4.9 ±1.1 | -10.0 ±2.1 | (+0.9 ±1.7) | +6.0 ±1.9 | 364 |
| Act 2 boss | +5.2 ±1.2 | -15.6 ±2.7 | -3.2 ±2.2 | +7.1 ±2.3 | 356 |
| Act 3 elites | +2.8 ±0.8 | -8.6 ±1.9 | (-1.2 ±1.5) | +4.5 ±1.7 | 364 |
| Act 3 bosses | +2.6 ±1.0 | -18.4 ±3.1 | -10.2 ±2.8 | +5.6 ±2.2 | 354 |
| Shield and Spear | +4.5 ±1.4 | -14.7 ±2.8 | -2.9 ±2.2 | +7.2 ±2.3 | 364 |
| The Heart | +4.0 ±1.6 | -28.3 ±3.9 | -16.9 ±3.7 | +7.4 ±3.4 | 357 |

</details>

### Deaths avoided per 100 fights

![Deaths avoided](charts/snecko-eye-fight-deaths.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| All fights | +0.5 ±0.3 | -6.5 ±0.9 | -2.2 ±0.6 | +3.8 ±0.9 | 2,887 |
| Act 1 elites | +1.1 ±1.1 | -3.0 ±1.9 | (+0.5 ±0.8) | +2.5 ±2.2 | 366 |
| Act 1 boss | (+0.6 ±0.8) | -10.2 ±3.3 | (-0.3 ±1.2) | +9.4 ±3.3 | 362 |
| Act 2 elites | (0.0 ±0.8) | -3.8 ±2.0 | (-1.1 ±1.3) | +2.7 ±2.0 | 364 |
| Act 2 boss | (+0.6 ±0.8) | -10.4 ±3.2 | -2.5 ±2.0 | +7.3 ±3.1 | 356 |
| Act 3 elites | 0.0 ±0.0 | -2.7 ±1.7 | (-0.5 ±0.8) | +2.2 ±1.5 | 364 |
| Act 3 bosses | (+0.8 ±1.0) | -5.4 ±2.5 | -3.1 ±2.2 | (+1.4 ±2.2) | 354 |
| Shield and Spear | 0.0 ±0.0 | -3.0 ±1.8 | (-0.3 ±0.5) | +2.7 ±1.7 | 364 |
| The Heart | (+0.8 ±1.0) | -13.4 ±3.6 | -10.1 ±3.3 | (+2.5 ±3.5) | 357 |

</details>

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Nothing: HP after / died | +2 draw only: HP after / died | Random costs only: HP after / died | Snecko Eye: HP after / died |
|---|---:|---:|---:|---:|
| Act 1 elites | 52.5 / 1.1% | 60.2 / 0.0% | 48.1 / 4.1% | 59.9 / 0.5% |
| Act 1 boss | 44.2 / 0.6% | 55.6 / 0.0% | 34.9 / 10.8% | 52.4 / 0.8% |
| Act 2 elites | 68.2 / 0.3% | 73.1 / 0.3% | 58.2 / 4.1% | 69.1 / 1.4% |
| Act 2 boss | 73.9 / 0.6% | 79.1 / 0.0% | 58.3 / 11.0% | 70.6 / 3.1% |
| Act 3 elites | 90.8 / 0.0% | 93.7 / 0.0% | 82.3 / 2.7% | 89.6 / 0.5% |
| Act 3 bosses | 98.6 / 1.1% | 101.2 / 0.3% | 80.2 / 6.5% | 88.4 / 4.2% |
| Shield and Spear | 102.8 / 0.0% | 107.3 / 0.0% | 88.1 / 3.0% | 99.9 / 0.3% |
| The Heart | 91.1 / 1.1% | 95.1 / 0.3% | 62.7 / 14.6% | 74.2 / 11.2% |

</details>

## By the deck's average card cost

Average printed cost of the cards in the deck at the time (X-cost and unplayable cards left out). The bands are quarters of all decks seen at a boss relic screen.

### Same fights: HP saved per fight

![By deck cost, fights](charts/snecko-eye-cost-fights.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| Cost under 1.00 | +4.3 ±0.8 | -23.5 ±2.2 | -9.9 ±1.8 | +9.3 ±1.9 | 685 |
| Cost 1.00 to 1.11 | +5.5 ±0.7 | -14.3 ±1.5 | -1.9 ±1.2 | +6.9 ±1.3 | 1,129 |
| Cost 1.11 to 1.19 | +5.8 ±1.1 | -7.4 ±1.6 | +2.1 ±1.4 | +3.8 ±1.5 | 608 |
| Cost 1.19 and up | +5.6 ±1.1 | -6.1 ±1.8 | +3.1 ±1.6 | +3.5 ±1.7 | 465 |

</details>

## What the 5,000,000 games show

A second look that needs no engine change. Which three relics a boss offers is random, so runs that were offered Snecko Eye can be compared with runs that were not. It cannot split the two halves.

### Offered after the Act 1 boss

![Offered after act 1](charts/snecko-eye-offered-1.svg)

Offered to 671k runs, not offered to 4.2M. The AI took it 52% of the time, so if the whole gain comes from those runs it is about +2.5 wins per 100 runs that took it, over whatever relic they would have taken instead.

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | Offered: win rate | Not offered: win rate | Difference | AI takes it | Runs offered |
|---|---:|---:|---:|---:|---:|
| All | 96.41% | 95.13% | +1.27 ±0.05 | 52% | 671k |
| under 1.00 | 95.39% | 96.21% | -0.82 ±0.17 | 7% | 72k |
| 1.00 to 1.11 | 95.66% | 95.45% | +0.21 ±0.09 | 34% | 236k |
| 1.11 to 1.19 | 96.45% | 94.74% | +1.70 ±0.10 | 62% | 175k |
| 1.19 and up | 97.69% | 94.69% | +3.01 ±0.08 | 82% | 187k |

</details>

### Offered after the Act 2 boss

![Offered after act 2](charts/snecko-eye-offered-2.svg)

Offered to 685k runs, not offered to 3.5M. The AI took it 29% of the time, so if the whole gain comes from those runs it is about +0.9 wins per 100 runs that took it, over whatever relic they would have taken instead.

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | Offered: win rate | Not offered: win rate | Difference | AI takes it | Runs offered |
|---|---:|---:|---:|---:|---:|
| All | 97.57% | 97.30% | +0.27 ±0.04 | 29% | 685k |
| under 1.00 | 97.70% | 97.95% | -0.26 ±0.09 | 4% | 127k |
| 1.00 to 1.11 | 97.33% | 97.44% | -0.11 ±0.07 | 20% | 257k |
| 1.11 to 1.19 | 97.62% | 97.11% | +0.50 ±0.09 | 39% | 151k |
| 1.19 and up | 97.82% | 96.70% | +1.13 ±0.09 | 57% | 151k |

</details>

## Card costs: picked against passed

Counted from the 5,000,000 published games, over the runs that were offered Snecko Eye. These are the AI's own choices, so this shows how it plays, not what the relic causes.

### Offered after the Act 1 boss

Picked in 348k runs, passed in 323k.

#### Deck at the moment of the offer, Act 1 offer

The AI takes it more with a deck that is already expensive.

![Deck at the moment of the offer, act 1](charts/snecko-eye-costs-deck-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card cost | Picked | Passed |
|---|---:|---:|
| 0 | 7.0% | 11.6% |
| 1 | 67.2% | 67.7% |
| 2 | 16.5% | 13.6% |
| 3 or more | 3.6% | 1.6% |
| X | 0.3% | 0.2% |
| Unplayable | 5.3% | 5.4% |
| Cards per run | 19.3 | 19.1 |

</details>

#### Cards added afterwards, Act 1 offer

After picking it, the AI drafts far more 2-cost cards and far fewer 0-cost ones.

![Cards added afterwards, act 1](charts/snecko-eye-costs-added-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card cost | Picked | Passed |
|---|---:|---:|
| 0 | 8.4% | 21.8% |
| 1 | 54.4% | 55.8% |
| 2 | 29.6% | 17.2% |
| 3 or more | 6.7% | 4.2% |
| X | 0.3% | 0.1% |
| Unplayable | 0.7% | 0.9% |
| Cards per run | 17.5 | 15.1 |

</details>

#### Average cost of the deck, Act 1 offer

![Average deck cost, act 1](charts/snecko-eye-costs-mean-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Average cost | Picked | Passed |
|---|---:|---:|
| under 0.9 | 0.1% | 6.7% |
| 0.9 to 1.0 | 1.2% | 14.0% |
| 1.0 to 1.1 | 17.8% | 42.9% |
| 1.1 to 1.2 | 38.1% | 26.4% |
| 1.2 to 1.3 | 29.4% | 8.4% |
| 1.3 to 1.4 | 10.4% | 1.4% |
| 1.4 to 1.5 | 2.5% | 0.2% |
| 1.5 to 1.6 | 0.4% | 0.0% |
| 1.6 and up | 0.0% | 0.0% |

</details>

### Offered after the Act 2 boss

Picked in 201k runs, passed in 485k.

#### Deck at the moment of the offer, Act 2 offer

The AI takes it more with a deck that is already expensive.

![Deck at the moment of the offer, act 2](charts/snecko-eye-costs-deck-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card cost | Picked | Passed |
|---|---:|---:|
| 0 | 11.4% | 16.5% |
| 1 | 60.9% | 60.1% |
| 2 | 18.8% | 16.2% |
| 3 or more | 4.3% | 2.7% |
| X | 0.3% | 0.3% |
| Unplayable | 4.2% | 4.3% |
| Cards per run | 26.1 | 24.8 |

</details>

#### Cards added afterwards, Act 2 offer

After picking it, the AI drafts far more 2-cost cards and far fewer 0-cost ones.

![Cards added afterwards, act 2](charts/snecko-eye-costs-added-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card cost | Picked | Passed |
|---|---:|---:|
| 0 | 9.5% | 24.5% |
| 1 | 58.4% | 55.4% |
| 2 | 27.3% | 16.0% |
| 3 or more | 3.8% | 2.6% |
| X | 0.1% | 0.1% |
| Unplayable | 0.8% | 1.4% |
| Cards per run | 9.2 | 7.2 |

</details>

#### Average cost of the deck, Act 2 offer

![Average deck cost, act 2](charts/snecko-eye-costs-mean-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Average cost | Picked | Passed |
|---|---:|---:|
| under 0.9 | 0.3% | 8.1% |
| 0.9 to 1.0 | 2.5% | 16.9% |
| 1.0 to 1.1 | 22.3% | 39.9% |
| 1.1 to 1.2 | 35.1% | 23.0% |
| 1.2 to 1.3 | 27.2% | 9.5% |
| 1.3 to 1.4 | 9.8% | 2.2% |
| 1.4 to 1.5 | 2.2% | 0.4% |
| 1.5 to 1.6 | 0.4% | 0.1% |
| 1.6 and up | 0.0% | 0.0% |

</details>

## Limits

- The AI never saw a draw-only or cost-only relic in training. It does know both effects: Snecko Eye gives them together, and Snecko the monster confuses you. It sees its hand, the costs and how many cards it draws.
- As a check, the draw-only fights were also played with the AI seeing the Snecko Eye relic (random costs switched off). That changed HP saved per fight by (+0.11 ±0.23).
- In the rest-of-run test, "random costs only" shows the AI the relic, so it picks cards for random costs. "+2 draw only" shows it no relic, only the larger hand.
- One AI, playing without search. A player who uses the extra cards or random costs differently may get different sizes.
- The baseline is no boss relic at all. Snecko Eye in a real run costs you the other two relics on the screen.
- ± = 2 standard errors, about a 95% range. (Brackets) and grey = that range includes zero. With many splits, a few small differences will be luck.

Code: [snecko_games.py](../code/snecko_games.py), [snecko_study.py](../code/snecko_study.py), [snecko_data.py](../code/snecko_data.py), [the engine patch](../code/patch_snecko_study.py).
