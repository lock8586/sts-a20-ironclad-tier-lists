# Clumsy or a Strike: which should you remove?

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Your deck holds the curse Clumsy and a [Strike](../cards/strike.md), and you get to remove a card. These are one AI's results, from 5,000,000 games, not a human's.

## The short answer

- **The AI almost never removes Clumsy:** 0.63% of the removals where it could have taken a Strike instead. Every other curse is removed far more often, from 31.6% to 99.96% of the time.
- With Clumsy in the deck it removes a Strike 91.1% of the time, about as often as with no curse at all (92.4%). It treats Clumsy almost as if it were not there.
- **The forced test agrees: remove the Strike.** Both choices were played out from 4,000 positions. Removing the Strike left 1.14 ±0.55 more HP at the end of the act.
- **On winning, the edge is small:** 96.7% with the Strike removed and 95.9% with Clumsy removed. That gap of 0.73 ±0.75 wins per 100 could still be luck; Act 3 is the one act where it is clear (1.60 ±1.23).
- No group of situations clearly favoured removing Clumsy.

## Clumsy against the other curses

Every removal in the 5,000,000 games where at least one Strike could have been taken and the deck held one removable curse (or none). What did the AI take?

### How often it removes the curse

![How often the curse is removed](charts/clumsy-or-strike-curse-removed.svg)

### How often it removes a Strike instead

![How often a Strike is removed](charts/clumsy-or-strike-strike-removed.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | Removes the curse | Removes a Strike | Something else | Removals |
|---|---:|---:|---:|---:|
| Clumsy | 0.63% ±0.05 | 91.1% ±0.18 | 8.3% | 98k |
| Parasite | 31.6% ±0.26 | 60.3% ±0.28 | 8.2% | 138k |
| Injury | 49.5% ±0.49 | 45.3% ±0.48 | 5.3% | 60k |
| Decay | 66.9% ±0.30 | 29.0% ±0.28 | 4.1% | 148k |
| Writhe | 76.4% ±0.35 | 20.1% ±0.33 | 3.4% | 82k |
| Shame | 81.2% ±0.38 | 15.9% ±0.35 | 3.0% | 61k |
| Doubt | 92.9% ±0.14 | 6.3% ±0.13 | 0.75% | 239k |
| Pain | 93.7% ±0.15 | 5.7% ±0.14 | 0.62% | 184k |
| Regret | 99.0% ±0.06 | 0.81% ±0.05 | 0.21% | 160k |
| Normality | 99.96% ±0.02 | 0.0% ±0.00 | 0.04% | 53k |
| No curse | – | 92.4% ±0.02 | 7.6% | 11.9M |

</details>

### By act

How often the curse is removed.

![Curse removal by act](charts/clumsy-or-strike-curse-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | Act 1 | Act 2 | Act 3 | Act 4 |
|---|---:|---:|---:|---:|
| Clumsy | 1.4% ±0.13 | 0.54% ±0.09 | 0.05% ±0.03 | 0.02% ±0.02 |
| Parasite | 80.6% ±0.57 | 26.4% ±0.88 | 10.6% ±0.30 | 22.6% ±0.35 |
| Injury | 82.5% ±0.56 | 28.3% ±1.0 | 12.3% ±0.62 | 21.7% ±0.76 |
| Decay | 98.4% ±0.15 | 75.1% ±0.43 | 40.1% ±0.53 | 42.8% ±0.65 |
| Writhe | 96.8% ±0.28 | 74.9% ±0.64 | 59.4% ±0.72 | 69.5% ±0.76 |
| Shame | 98.1% ±0.21 | 74.8% ±0.90 | 61.8% ±0.87 | 74.3% ±0.82 |
| Doubt | 98.1% ±0.07 | 71.6% ±0.85 | 55.9% ±0.95 | 66.7% ±0.89 |
| Pain | 99.81% ±0.03 | 90.3% ±0.32 | 77.0% ±0.64 | 83.0% ±0.69 |
| Regret | 99.94% ±0.02 | 99.24% ±0.10 | 96.6% ±0.25 | 96.4% ±0.36 |
| Normality | 99.96% ±0.02 | 99.91% ±0.10 | 99.95% ±0.03 | 100.0% ±0.00 |

</details>

### A Strike: with Clumsy and without

How often a Strike is removed, act by act.

![Strike removal with and without Clumsy](charts/clumsy-or-strike-strike-clumsy-by-act.svg)

## Playing both choices out

What the AI chooses is not proof of what wins. So here both choices are played out from the same position.

### By act

Plus means removing **Clumsy** was better, minus means removing a **Strike** was better.

![Heart wins by act](charts/clumsy-or-strike-by-act-wins.svg)

![HP by act](charts/clumsy-or-strike-by-act-hp.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Wins: Strike removed | Wins: Clumsy removed | Difference | HP difference | Situations |
|---|---:|---:|---:|---:|---:|
| Act 1 | 95.60% | 95.20% | (-0.40 ±1.72) | -1.08 ±1.02 | 1,000 |
| Act 2 | 96.00% | 95.60% | (-0.40 ±1.39) | -1.40 ±1.09 | 1,000 |
| Act 3 | 97.60% | 96.00% | -1.60 ±1.23 | -1.72 ±0.92 | 1,000 |
| Act 4 | 98.40% | 97.70% | (-0.70 ±1.00) | (-0.11 ±1.41) | 1,000 |
| All acts | 96.67% | 95.94% | (-0.73 ±0.75) | -1.14 ±0.55 | 4,000 |

</details>

HP is counted after the act's boss and before the heal; a run that dies earlier counts as 0.

### Where the removal happens

![By place](charts/clumsy-or-strike-where.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Where | Act | Wins per 100 | HP | Situations |
|---|---:|---:|---:|---:|
| In a shop | Act 1 | (-0.54 ±1.99) | (-1.05 ±1.21) | 738 |
| In a shop | Act 2 | (-0.49 ±1.55) | -1.33 ±1.21 | 818 |
| In a shop | Act 3 | -1.66 ±1.38 | -1.59 ±1.00 | 845 |
| In a shop | Act 4 | (-0.95 ±1.01) | (-0.50 ±1.42) | 952 |
| In a shop | All | -0.88 ±0.81 | -1.14 ±0.61 | 3,353 |
| At an event | Act 1 | (+0.40 ±3.28) | (-1.37 ±1.95) | 251 |
| At an event | All | (+0.27 ±2.13) | -1.56 ±1.43 | 491 |

</details>

### Deck size

![By deck size](charts/clumsy-or-strike-deck-size.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck size | Act | Wins per 100 | HP | Situations |
|---|---:|---:|---:|---:|
| Deck of 14 or fewer | Act 1 | (+1.79 ±2.91) | (+0.81 ±1.80) | 336 |
| Deck of 14 or fewer | All | (+1.78 ±2.90) | (+0.77 ±1.80) | 337 |
| Deck of 15-19 | Act 1 | (-1.35 ±2.34) | -2.49 ±1.33 | 591 |
| Deck of 15-19 | All | (-1.43 ±2.17) | -2.18 ±1.27 | 691 |
| Deck of 20-24 | Act 2 | (-0.51 ±1.56) | -1.44 ±1.42 | 589 |
| Deck of 20-24 | All | (-0.97 ±1.36) | (-1.15 ±1.24) | 740 |
| Deck of 25-29 | Act 2 | (+0.35 ±2.89) | (-1.47 ±1.90) | 285 |
| Deck of 25-29 | Act 3 | (-1.44 ±2.07) | (-0.84 ±1.46) | 348 |
| Deck of 25-29 | All | (-0.48 ±1.56) | -1.19 ±1.15 | 795 |
| Deck of 30 or more | Act 3 | (-1.53 ±1.62) | -2.14 ±1.20 | 590 |
| Deck of 30 or more | Act 4 | (-0.85 ±1.06) | (+0.16 ±1.54) | 821 |
| Deck of 30 or more | All | -1.15 ±0.97 | -1.04 ±0.98 | 1,437 |

</details>

### Strikes left

Counting the one that would be removed.

![By Strikes left](charts/clumsy-or-strike-strikes.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Strikes | Act | Wins per 100 | HP | Situations |
|---|---:|---:|---:|---:|
| 1 Strike left | Act 3 | (-0.80 ±1.93) | -1.55 ±1.51 | 373 |
| 1 Strike left | Act 4 | (-0.71 ±1.42) | (+1.05 ±2.23) | 423 |
| 1 Strike left | All | (-0.63 ±1.28) | (-0.37 ±1.19) | 953 |
| 2 Strikes left | Act 2 | (-0.36 ±2.42) | (-0.75 ±2.02) | 274 |
| 2 Strikes left | Act 3 | (-1.20 ±1.47) | (-1.51 ±1.51) | 333 |
| 2 Strikes left | Act 4 | (-0.29 ±1.55) | (-0.94 ±2.27) | 342 |
| 2 Strikes left | All | (-0.32 ±1.10) | -1.10 ±1.07 | 992 |
| 3 Strikes left | Act 1 | (-0.40 ±2.87) | -2.59 ±2.00 | 251 |
| 3 Strikes left | Act 2 | (+0.32 ±2.30) | (-1.01 ±1.71) | 314 |
| 3 Strikes left | Act 3 | (-0.94 ±2.98) | -2.46 ±2.01 | 212 |
| 3 Strikes left | All | (-0.43 ±1.42) | -1.88 ±1.06 | 954 |
| 4 Strikes left | Act 1 | (0.00 ±3.24) | (-1.27 ±2.03) | 214 |
| 4 Strikes left | Act 2 | (-3.00 ±3.44) | (-2.37 ±2.52) | 200 |
| 4 Strikes left | All | (-1.84 ±2.13) | -1.55 ±1.43 | 544 |
| 5 or more Strikes | Act 1 | (-0.82 ±2.73) | (-0.24 ±1.53) | 485 |
| 5 or more Strikes | All | (-0.85 ±2.53) | (-0.70 ±1.49) | 557 |

</details>

### HP at the removal

![By HP](charts/clumsy-or-strike-hp.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP | Act | Wins per 100 | HP | Situations |
|---|---:|---:|---:|---:|
| HP 50-79% | Act 1 | (+2.65 ±3.30) | (-1.16 ±2.01) | 264 |
| HP 50-79% | Act 2 | (+2.03 ±3.53) | -2.54 ±2.33 | 246 |
| HP 50-79% | All | (+2.05 ±2.31) | -1.50 ±1.49 | 566 |
| HP 80% or more | Act 1 | (-1.43 ±2.10) | (-1.10 ±1.22) | 698 |
| HP 80% or more | Act 2 | (-1.26 ±1.50) | (-0.81 ±1.25) | 716 |
| HP 80% or more | Act 3 | -1.50 ±1.21 | -1.84 ±0.89 | 934 |
| HP 80% or more | Act 4 | (-0.70 ±1.00) | (-0.12 ±1.41) | 999 |
| HP 80% or more | All | -1.25 ±0.79 | -1.01 ±0.60 | 3,347 |

</details>

### Cards and relics that change the answer

Clumsy is Ethereal: unplayed, it exhausts at the end of the turn, which triggers anything that reacts to exhaust. A row needs 200 situations in a box; rarer combinations show as –.

![By cards and relics](charts/clumsy-or-strike-combos.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Also in the deck | Act | Wins per 100 | HP | Situations |
|---|---:|---:|---:|---:|
| None of the above | Act 1 | (-0.38 ±2.39) | (-0.19 ±1.47) | 529 |
| None of the above | All | (-0.64 ±2.24) | (-0.65 ±1.42) | 650 |
| With [Feel No Pain](../cards/feel-no-pain.md) | Act 2 | (-0.69 ±2.00) | -2.36 ±1.44 | 436 |
| With [Feel No Pain](../cards/feel-no-pain.md) | Act 3 | -1.86 ±1.31 | -1.20 ±1.03 | 645 |
| With [Feel No Pain](../cards/feel-no-pain.md) | Act 4 | -1.12 ±1.04 | (-0.03 ±1.56) | 716 |
| With [Feel No Pain](../cards/feel-no-pain.md) | All | -1.03 ±0.87 | -1.15 ±0.74 | 1,990 |
| With [Dark Embrace](../cards/dark-embrace.md) | Act 2 | (-0.48 ±1.67) | (-1.20 ±1.45) | 415 |
| With [Dark Embrace](../cards/dark-embrace.md) | Act 3 | (-0.84 ±1.39) | -1.65 ±1.05 | 592 |
| With [Dark Embrace](../cards/dark-embrace.md) | Act 4 | (-0.41 ±1.00) | (+0.04 ±1.68) | 723 |
| With [Dark Embrace](../cards/dark-embrace.md) | All | -0.84 ±0.83 | -0.94 ±0.77 | 1,855 |
| With [Corruption](../cards/corruption.md) | Act 2 | (+0.49 ±2.20) | (-0.50 ±2.30) | 203 |
| With [Corruption](../cards/corruption.md) | Act 3 | (-1.05 ±1.65) | -1.54 ±1.33 | 382 |
| With [Corruption](../cards/corruption.md) | Act 4 | (-0.53 ±1.29) | (+0.93 ±2.30) | 378 |
| With [Corruption](../cards/corruption.md) | All | (-0.48 ±0.97) | (-0.44 ±1.09) | 979 |
| With [Second Wind](../cards/second-wind.md) | Act 2 | (-1.59 ±1.67) | (-1.18 ±1.55) | 378 |
| With [Second Wind](../cards/second-wind.md) | Act 3 | -2.05 ±1.61 | -2.42 ±1.18 | 537 |
| With [Second Wind](../cards/second-wind.md) | Act 4 | (0.00 ±1.01) | (-0.52 ±1.75) | 625 |
| With [Second Wind](../cards/second-wind.md) | All | -1.10 ±0.90 | -1.63 ±0.84 | 1,659 |
| With [Fire Breathing](../cards/fire-breathing.md) | Act 3 | (-2.00 ±2.43) | -2.80 ±2.28 | 200 |
| With [Fire Breathing](../cards/fire-breathing.md) | All | (-1.14 ±1.69) | (-1.13 ±1.26) | 683 |
| With [Blue Candle](../relics/blue-candle.md) | All | (+1.18 ±2.12) | (-0.35 ±2.37) | 227 |
| With [Strike Dummy](../relics/strike-dummy.md) | All | (-0.40 ±1.95) | (-0.69 ±1.85) | 324 |

</details>

### Against the act's boss

The boss is shown on the map, so you know it when you choose.

![By boss](charts/clumsy-or-strike-boss.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Boss | Wins per 100 | HP | Situations |
|---|---:|---:|---:|---:|
| Act 1 | Hexaghost | (-1.85 ±3.59) | (-1.68 ±1.70) | 324 |
| Act 1 | Slime Boss | (+1.71 ±2.90) | (-0.01 ±1.83) | 351 |
| Act 1 | The Guardian | (-1.23 ±2.30) | (-1.64 ±1.76) | 325 |
| Act 2 | Bronze Automaton | (-1.74 ±2.00) | (-1.72 ±1.75) | 345 |
| Act 2 | The Champ | (+0.32 ±2.33) | (-0.05 ±2.08) | 309 |
| Act 2 | The Collector | (+0.29 ±2.77) | -2.29 ±1.85 | 346 |
| Act 3 | Awakened One | (-0.91 ±2.00) | (-1.21 ±1.71) | 331 |
| Act 3 | Donu and Deca | -3.48 ±2.42 | (-1.34 ±1.57) | 316 |
| Act 3 | Time Eater | (-0.57 ±1.96) | -2.54 ±1.47 | 353 |

</details>

### How this was tested

The published games were played by a public network that always takes its top choice, and each game can be rebuilt exactly from its seed. For each situation:

1. Replay the published game up to the removal, with the deck holding Clumsy and at least one Strike.
2. Make two copies. Remove a Strike in one and Clumsy in the other.
3. Let the same network play both to the end.

4,000 situations were played, drawn at random from the 108k found, about the same number from each act. The "All" numbers weight the acts by how often they come up.

As a check, the copy that makes the same choice as the published game ends the same way (win or loss) 99.3% of the time.

The two copies part ways at once, so single runs differ a lot: the result changed in 4.6% of situations. Only the average over many is meaningful. The network rarely removes Clumsy, so it has less practice with what follows than with keeping it. With many splits, a few small differences will be luck.

## Limits

- The first part shows what this AI prefers. Its habit can be wrong, and a rate does not say how many wins the choice is worth.
- Clumsy is Ethereal: unplayed, it exhausts by itself at the end of the turn. Most other curses do not.
- Removing Parasite costs 3 Max HP, which is one reason to leave it.
- Rows count decks whose only removable curse is that one. Curses that cannot be removed do not count.
- Relics that remove two cards at once (Empty Cage) and the Neow removal are left out.
- ± = 2 standard errors, about a 95% range. With this many removals most ranges are too small to see.

## How this was counted

Code: [removal_curses.py](../code/removal_curses.py) counts the removals, [removal_games.py](../code/removal_games.py) plays both choices, [removal_study.py](../code/removal_study.py) makes this page.
