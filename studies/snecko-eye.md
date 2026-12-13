# Snecko Eye: the draw or the random costs?

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Snecko Eye does two things: you draw 2 more cards each turn, and every card you draw gets a random cost from 0 to 3. The game has no relic that does only one of them, so this test makes them in a copy of the game engine.

## The short answer

**The draw is the good half, by a wide margin. The random costs are the price you pay for it.**

Heart win rate when the half is handed out after the Act 1 boss and the AI drafts from then on, in runs where the AI really picked Snecko Eye there and in runs where it did not:

| Added after the Act 1 boss | Runs that picked it | Runs that did not |
|---|---:|---:|
| +2 draw only | 97.9% | 98.3% |
| Snecko Eye (both) | 96.6% | 93.2% |
| Nothing | 76.6% | 78.8% |
| Random costs only | 37.7% | 30.8% |

- **It holds either way.** Split fairly between the halves, in runs that picked it the draw is worth +40 wins per 100 and the random costs -20. In runs that did not: +41 and -27.
- **The AI picks well.** Its decks lose less to the random costs, so the whole relic adds +20 there against +14.
- **They rescue each other.** With more cards in hand, a bad roll matters less, because you have other cards to play. Added separately, the two halves would come to far less than they do together.
- **Taken after the Act 2 boss** it depends on the deck. In runs that picked it then, Snecko Eye adds +8 (draw +21, random costs -13). On decks that did not want it, it costs -7.
- **In single fights,** on decks built without it and with no time to draft for it: draw only saves 5.5 HP, random costs only lose 13.8, both lose 2.3.
- **In the 5,000,000 real games,** being offered it after the Act 1 boss adds 1.3 Heart wins per 100 runs, from -0.8 with the cheapest decks to +3.0 with the most expensive.

## How the test works

A published game can be rebuilt exactly from its seed and the moves made. So one position is rebuilt several times, each copy gets one of these, and the same AI plays on:

- **Nothing** (the baseline).
- **+2 draw only:** two more cards a turn, costs as printed.
- **Random costs only:** the game's Confused effect from the start of each fight, five cards a turn.
- **Snecko Eye:** both, the real relic.

## Same fight, same deck

32k elite and boss fights taken from published games, each played 5 ways from the same deck, HP, relics and potions. These decks were built without Snecko Eye.

![Each half's share](charts/snecko-eye-share.svg)

A half's share is its effect averaged over two cases: added alone, and added to the other half. The two shares add up to Snecko Eye's total.

### HP saved per fight

Compared with nothing. A death counts as losing all remaining HP.

![HP saved per fight](charts/snecko-eye-fight-hp.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| All fights | +5.5 ±0.1 | -13.8 ±0.3 | -2.3 ±0.2 | +6.0 ±0.2 | 32k |
| Act 1 elites | +7.6 ±0.3 | -4.9 ±0.5 | +6.7 ±0.4 | +4.0 ±0.5 | 3,997 |
| Act 1 boss | +10.3 ±0.4 | -9.2 ±0.6 | +8.0 ±0.5 | +6.8 ±0.6 | 3,997 |
| Act 2 elites | +5.5 ±0.3 | -8.8 ±0.6 | +2.2 ±0.5 | +5.5 ±0.5 | 3,996 |
| Act 2 boss | +5.3 ±0.4 | -17.2 ±0.8 | -3.6 ±0.7 | +8.3 ±0.7 | 3,991 |
| Act 3 elites | +2.2 ±0.2 | -9.5 ±0.7 | -2.7 ±0.5 | +4.7 ±0.6 | 3,996 |
| Act 3 bosses | +3.2 ±0.3 | -18.4 ±0.9 | -8.5 ±0.8 | +6.7 ±0.7 | 3,988 |
| Shield and Spear | +3.7 ±0.3 | -13.7 ±0.8 | -3.9 ±0.7 | +6.1 ±0.7 | 3,998 |
| The Heart | +5.8 ±0.5 | -28.9 ±1.2 | -17.0 ±1.1 | +6.1 ±1.0 | 3,994 |

</details>

### Deaths avoided per 100 fights

![Deaths avoided](charts/snecko-eye-fight-deaths.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| All fights | +0.5 ±0.1 | -6.9 ±0.3 | -2.3 ±0.2 | +4.1 ±0.3 | 32k |
| Act 1 elites | +0.4 ±0.2 | -2.3 ±0.5 | +0.3 ±0.2 | +2.1 ±0.5 | 3,997 |
| Act 1 boss | +0.9 ±0.3 | -9.2 ±1.0 | +0.5 ±0.3 | +8.8 ±1.0 | 3,997 |
| Act 2 elites | (+0.2 ±0.2) | -4.4 ±0.7 | -0.8 ±0.4 | +3.5 ±0.7 | 3,996 |
| Act 2 boss | +0.7 ±0.3 | -11.1 ±1.0 | -3.4 ±0.7 | +7.1 ±1.0 | 3,991 |
| Act 3 elites | (+0.1 ±0.1) | -3.5 ±0.6 | -1.3 ±0.4 | +2.1 ±0.6 | 3,996 |
| Act 3 bosses | +0.3 ±0.2 | -6.4 ±0.8 | -3.0 ±0.6 | +3.1 ±0.7 | 3,988 |
| Shield and Spear | +0.1 ±0.1 | -2.6 ±0.5 | -1.0 ±0.3 | +1.5 ±0.5 | 3,998 |
| The Heart | +1.2 ±0.4 | -15.5 ±1.2 | -9.3 ±1.0 | +5.0 ±1.1 | 3,994 |

</details>

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Nothing: HP after / died | +2 draw only: HP after / died | Random costs only: HP after / died | Snecko Eye: HP after / died |
|---|---:|---:|---:|---:|
| Act 1 elites | 52.9 / 0.4% | 60.6 / 0.0% | 48.0 / 2.7% | 59.6 / 0.2% |
| Act 1 boss | 47.0 / 0.9% | 57.3 / 0.0% | 37.9 / 10.0% | 55.0 / 0.4% |
| Act 2 elites | 67.3 / 0.3% | 72.7 / 0.1% | 58.4 / 4.7% | 69.5 / 1.1% |
| Act 2 boss | 73.1 / 0.7% | 78.4 / 0.1% | 55.8 / 11.9% | 69.5 / 4.1% |
| Act 3 elites | 90.2 / 0.1% | 92.4 / 0.0% | 80.7 / 3.5% | 87.5 / 1.4% |
| Act 3 bosses | 98.6 / 0.5% | 101.8 / 0.2% | 80.2 / 6.9% | 90.1 / 3.5% |
| Shield and Spear | 104.5 / 0.1% | 108.2 / 0.0% | 90.8 / 2.7% | 100.6 / 1.1% |
| The Heart | 90.1 / 1.6% | 95.9 / 0.4% | 61.2 / 17.0% | 73.2 / 10.9% |

</details>

## The rest of the run

A fight with a deck built without the relic is only half the story: you pick cards differently once you have it. Here the copy gets its effect at the boss relic screen (no other boss relic is taken in any copy), and the AI plays the whole rest of the run: card picks, shops, fights, up to the Heart.

### After the Act 1 boss

4,000 positions. With no boss relic here the AI won 78.8% of these runs.

![After the Act 1 boss](charts/snecko-eye-relic1.svg)

Split between the two halves: the draw +41.0 ±1.1, the random costs -26.6 ±1.0. Both together do +43.0 better than the two added up.

<details>
<summary title="Show the table">▦ Table</summary>

| Added | Win rate | Extra Heart wins per 100 |
|---|---:|---:|
| Nothing | 78.8% | – |
| +2 draw only | 98.3% | +19.5 ±1.3 |
| Random costs only | 30.8% | -48.1 ±1.7 |
| Snecko Eye | 93.2% | +14.3 ±1.4 |

</details>

### After the Act 2 boss

4,000 positions. With no boss relic here the AI won 92.8% of these runs.

![After the Act 2 boss](charts/snecko-eye-relic2.svg)

Split between the two halves: the draw +21.5 ±0.9, the random costs -28.2 ±1.1. Both together do +30.9 better than the two added up.

<details>
<summary title="Show the table">▦ Table</summary>

| Added | Win rate | Extra Heart wins per 100 |
|---|---:|---:|
| Nothing | 92.8% | – |
| +2 draw only | 98.9% | +6.0 ±0.8 |
| Random costs only | 49.2% | -43.7 ±1.6 |
| Snecko Eye | 86.2% | -6.7 ±1.2 |

</details>

## Runs where the AI picked Snecko Eye

The positions above are all from runs that did **not** pick Snecko Eye there: it was either not offered, or offered and passed. The runs that picked it (about 7% after Act 1, 5% after Act 2) are the ones where the AI thought it fit best, so here they get the same test, rebuilt at the screen where it picked.

### Picked it after the act 1 boss

4,000 runs, rebuilt at the screen where the AI picked it. With no boss relic here it won 76.5% of them.

![Picked it after the act 1 boss](charts/snecko-eye-took-relic1.svg)

Split between the two halves: the draw +40.1 ±1.1, the random costs -20.1 ±0.9.

<details>
<summary title="Show the table">▦ Table</summary>

| Added | Win rate: runs that picked it | Win rate: runs that did not |
|---|---:|---:|
| Nothing | 76.5% | 78.8% |
| +2 draw only | 97.9% | 98.3% |
| Random costs only | 37.6% | 30.8% |
| Snecko Eye | 96.6% | 93.2% |

</details>

### Picked it after the act 2 boss

4,000 runs, rebuilt at the screen where the AI picked it. With no boss relic here it won 88.7% of them.

![Picked it after the act 2 boss](charts/snecko-eye-took-relic2.svg)

Split between the two halves: the draw +21.1 ±1.0, the random costs -12.8 ±0.8.

<details>
<summary title="Show the table">▦ Table</summary>

| Added | Win rate: runs that picked it | Win rate: runs that did not |
|---|---:|---:|
| Nothing | 88.7% | 92.8% |
| +2 draw only | 98.8% | 98.9% |
| Random costs only | 64.9% | 49.2% |
| Snecko Eye | 97.0% | 86.2% |

</details>

## By the deck's average card cost

Average printed cost of the cards in the deck at the time (X-cost and unplayable cards left out). The bands are quarters of all decks seen at a boss relic screen.

### Same fights: HP saved per fight

![By deck cost, fights](charts/snecko-eye-cost-fights.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| Cost under 1.00 | +5.5 ±0.3 | -22.1 ±0.6 | -8.5 ±0.5 | +8.1 ±0.5 | 8,000 |
| Cost 1.00 to 1.11 | +5.6 ±0.2 | -13.8 ±0.4 | -1.8 ±0.4 | +6.4 ±0.4 | 12k |
| Cost 1.11 to 1.19 | +5.5 ±0.3 | -9.5 ±0.6 | +0.9 ±0.5 | +5.0 ±0.5 | 6,413 |
| Cost 1.19 and up | +5.1 ±0.3 | -5.4 ±0.6 | +3.2 ±0.5 | +3.5 ±0.6 | 5,047 |

</details>

### Rest of the run, after the act 1 boss: extra Heart wins per 100

![By deck cost, after the act 1 boss](charts/snecko-eye-cost-relic1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| Cost under 1.00 | +15.8 ±3.6 | -66.7 ±4.8 | (+1.2 ±4.5) | +52.1 ±6.1 | 424 |
| Cost 1.00 to 1.11 | +18.3 ±2.1 | -55.7 ±2.7 | +12.1 ±2.2 | +49.4 ±3.1 | 1,477 |
| Cost 1.11 to 1.19 | +22.2 ±2.6 | -45.5 ±3.5 | +18.3 ±2.8 | +41.5 ±3.8 | 1,023 |
| Cost 1.19 and up | +19.9 ±2.6 | -32.7 ±3.4 | +19.0 ±2.7 | +31.8 ±3.6 | 1,076 |

</details>

### Rest of the run, after the act 2 boss: extra Heart wins per 100

![By deck cost, after the act 2 boss](charts/snecko-eye-cost-relic2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck cost | +2 draw only | Random costs only | Snecko Eye | Both halves together beyond their sum | Positions |
|---|---:|---:|---:|---:|---:|
| Cost under 1.00 | +6.6 ±1.8 | -63.0 ±3.4 | -19.5 ±3.3 | +37.0 ±4.2 | 801 |
| Cost 1.00 to 1.11 | +5.0 ±1.2 | -45.9 ±2.6 | -7.0 ±1.9 | +33.9 ±2.7 | 1,555 |
| Cost 1.11 to 1.19 | +7.8 ±1.9 | -33.1 ±3.4 | (-0.1 ±2.5) | +25.1 ±3.6 | 847 |
| Cost 1.19 and up | +5.6 ±1.7 | -31.1 ±3.5 | (-0.1 ±2.3) | +25.3 ±3.6 | 797 |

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
- As a check, the draw-only fights were also played with the AI seeing the Snecko Eye relic (random costs switched off). That changed HP saved per fight by -0.08 ±0.07.
- In the rest-of-run test, "random costs only" shows the AI the relic, so it picks cards for random costs. "+2 draw only" shows it no relic, only the larger hand.
- One AI, playing without search. A player who uses the extra cards or random costs differently may get different sizes.
- The baseline is no boss relic at all. Snecko Eye in a real run costs you the other two relics on the screen.
- ± = 2 standard errors, about a 95% range. (Brackets) and grey = that range includes zero. With many splits, a few small differences will be luck.

Code: [snecko_games.py](../code/snecko_games.py), [snecko_study.py](../code/snecko_study.py), [snecko_data.py](../code/snecko_data.py), [the engine patch](../code/patch_snecko_study.py).
