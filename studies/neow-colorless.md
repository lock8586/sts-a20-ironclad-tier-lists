# Which colorless card from Neow?

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

A tier list of all 35 colorless cards Neow can offer on floor 1, from 5.0M games by the Apotheosis AI (it wins 93.7% of them). These are that AI's results, not a human's.

## The short answer

- **Best uncommon:** Discovery, Dramatic Entrance, Panic Button.
- **Best rare:** Apotheosis, Hand of Greed, Master of Strategy.
- **Worst rare to be shown:** Mayhem, Chrysalis, The Bomb.
- The rare cards sit behind a drawback, and on average that trade came out slightly behind the other drawback bonuses ([below](#what-the-drawback-costs)).

## Where these cards come from

| Neow option | Cards | What you pay | AI takes it | Offering it, wins per 100 | Runs that took it |
|---|---:|---:|---:|---:|---:|
| [Choose a colorless card](../neow/choose-a-colorless-card.md) | 20 uncommon | nothing | 39% | -0.07 ±0.06 | 321k |
| [Choose a rare colorless card](../neow/choose-a-rare-colorless-card.md) | 15 rare | a drawback | 10% | -0.58 ±0.06 | 77k |

Both show 3 random cards and you pick 1 or none. "Offering it" compares the option with other options in the same place on Neow's screen, so the two rows have different baselines. They cannot be subtracted from each other.

## How to read the numbers

- **Wins per 100** = extra Heart kills per 100 runs *shown* the card, against runs that took the same option and were shown other cards. The cards are random, so this is a fair comparison.
- 0 is an average card from that option. A minus means worse than the other cards, not worse than nothing.
- It counts every run shown the card, whether or not the AI picked it. A card it never picks ends up below average because it wasted one of the three places. That says nothing about how good the card would be if picked.
- **Taken** = how often the AI picked the card when it was one of the three.
- ± = 2 standard errors, about a 95% range. (Brackets) = that range includes zero.

## Uncommon cards

From [Choose a colorless card](../neow/choose-a-colorless-card.md): 20 cards, 321k runs. The AI took none of the three 7% of the time.

![Uncommon tier list](../images/study-neow-colorless-uncommon.jpg)

### Ranking

![Uncommon ranking](charts/neow-colorless-uncommon-ranking.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Tier | Wins per 100 | Taken | n shown |
|---|---:|---:|---:|---:|
| Discovery | S | +2.03 ±0.43 | 100% | 15k |
| Dramatic Entrance | S | +1.85 ±0.22 | 94% | 73k |
| Panic Button | A | +1.22 ±0.49 | 86% | 11k |
| Flash of Steel | A | +1.20 ±0.30 | 83% | 33k |
| Dark Shackles | A | +1.06 ±0.25 | 74% | 48k |
| Swift Strike | B | +0.44 ±0.26 | 63% | 45k |
| Bandage Up | B | +0.39 ±0.29 | 68% | 34k |
| Finesse | C | (+0.15 ±0.22) | 45% | 71k |
| Blind | C | (+0.07 ±0.24) | 38% | 53k |
| Good Instincts | C | (+0.05 ±0.26) | 31% | 47k |
| Trip | C | (-0.10 ±0.25) | 28% | 53k |
| Mind Blast | D | -0.40 ±0.32 | never | 28k |
| Madness | D | -0.55 ±0.22 | never | 72k |
| Impatience | D | -0.59 ±0.25 | never | 49k |
| Panacea | D | -0.63 ±0.22 | never | 70k |
| Deep Breath | D | -0.65 ±0.22 | never | 68k |
| Enlightenment | D | -0.67 ±0.34 | never | 25k |
| Forethought | D | -0.75 ±0.24 | never | 56k |
| Purity | D | -0.79 ±0.22 | 12% | 74k |
| Jack of All Trades | F | -1.02 ±0.29 | under 1% | 36k |

</details>

### Value against how often it is taken

The AI's favourites should sit top right. A card taken often but scoring low is one it may overrate.

![Uncommon: value and take rate](charts/neow-colorless-uncommon-taken.svg)

### By the Act 1 boss on the map

You can see the boss while you choose. Each column uses only runs with that boss, so it is about 1.7 times less certain than the ranking.

![Uncommon by Act 1 boss](charts/neow-colorless-uncommon-act1-boss.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | The Guardian | Hexaghost | Slime Boss | n shown |
|---|---:|---:|---:|---:|
| Discovery | +1.85 ±0.72 | +2.31 ±0.72 | +1.86 ±0.79 | 15k |
| Dramatic Entrance | +1.86 ±0.37 | +1.78 ±0.38 | +1.92 ±0.37 | 73k |
| Panic Button | +1.09 ±0.78 | +0.91 ±0.88 | +1.76 ±0.91 | 11k |
| Flash of Steel | +1.03 ±0.50 | +1.13 ±0.54 | +1.43 ±0.52 | 33k |
| Dark Shackles | +0.84 ±0.42 | +1.21 ±0.46 | +1.12 ±0.44 | 48k |
| Swift Strike | (+0.15 ±0.45) | +0.99 ±0.46 | (+0.13 ±0.45) | 45k |
| Bandage Up | (+0.02 ±0.49) | (+0.42 ±0.52) | +0.74 ±0.52 | 34k |
| Finesse | (+0.32 ±0.37) | (+0.11 ±0.39) | (+0.02 ±0.38) | 71k |
| Blind | (+0.30 ±0.42) | (-0.03 ±0.43) | (-0.05 ±0.42) | 53k |
| Good Instincts | (-0.15 ±0.44) | (+0.18 ±0.45) | (+0.11 ±0.45) | 47k |
| Trip | (-0.03 ±0.42) | (-0.13 ±0.42) | (-0.12 ±0.43) | 53k |
| Mind Blast | -0.57 ±0.56 | (-0.21 ±0.54) | (-0.48 ±0.57) | 28k |
| Madness | (-0.31 ±0.37) | -0.69 ±0.39 | -0.64 ±0.37 | 72k |
| Impatience | -0.73 ±0.43 | -0.65 ±0.44 | (-0.39 ±0.44) | 49k |
| Panacea | -0.51 ±0.37 | -0.88 ±0.38 | -0.47 ±0.38 | 70k |
| Deep Breath | (-0.29 ±0.38) | -0.82 ±0.39 | -0.82 ±0.38 | 68k |
| Enlightenment | -1.24 ±0.57 | -0.78 ±0.59 | (+0.04 ±0.60) | 25k |
| Forethought | -0.95 ±0.41 | -0.74 ±0.42 | -0.59 ±0.41 | 56k |
| Purity | -0.62 ±0.36 | -0.75 ±0.39 | -1.01 ±0.37 | 74k |
| Jack of All Trades | -0.89 ±0.47 | -0.82 ±0.53 | -1.38 ±0.50 | 36k |

</details>

### In the boss fights

Deaths avoided per 100 boss fights when shown the card, among runs that reached that fight. Plus is good.

![Uncommon boss fights](charts/neow-colorless-uncommon-boss-fights.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Act 1 | Act 2 | Act 3 | Heart |
|---|---:|---:|---:|---:|
| Discovery | +0.10 ±0.04 | +0.31 ±0.17 | +0.11 ±0.07 | +0.48 ±0.21 |
| Dramatic Entrance | +0.07 ±0.02 | +0.27 ±0.09 | +0.06 ±0.03 | +0.20 ±0.11 |
| Panic Button | (+0.04 ±0.05) | (+0.19 ±0.20) | (+0.03 ±0.08) | (+0.12 ±0.25) |
| Flash of Steel | +0.03 ±0.03 | +0.32 ±0.12 | (+0.03 ±0.05) | +0.37 ±0.15 |
| Dark Shackles | +0.02 ±0.02 | +0.23 ±0.10 | +0.06 ±0.04 | +0.18 ±0.13 |
| Swift Strike | (+0.01 ±0.03) | (+0.01 ±0.10) | (-0.01 ±0.04) | (+0.09 ±0.13) |
| Bandage Up | (+0.02 ±0.03) | +0.21 ±0.12 | +0.06 ±0.05 | (-0.10 ±0.15) |
| Finesse | (0.00 ±0.02) | (+0.02 ±0.09) | (0.00 ±0.03) | (+0.06 ±0.11) |
| Blind | (-0.01 ±0.02) | (+0.08 ±0.10) | (+0.02 ±0.04) | (+0.12 ±0.12) |
| Good Instincts | (+0.02 ±0.03) | (-0.03 ±0.10) | (-0.01 ±0.04) | (0.00 ±0.13) |
| Trip | +0.04 ±0.02 | (-0.01 ±0.10) | (+0.01 ±0.04) | -0.16 ±0.12 |
| Mind Blast | (-0.03 ±0.03) | (-0.12 ±0.13) | -0.05 ±0.05 | (-0.01 ±0.16) |
| Madness | (-0.02 ±0.02) | -0.16 ±0.09 | (0.00 ±0.03) | (-0.06 ±0.11) |
| Impatience | -0.03 ±0.02 | (-0.05 ±0.10) | (0.00 ±0.04) | (-0.05 ±0.13) |
| Panacea | (0.00 ±0.02) | -0.12 ±0.09 | (-0.03 ±0.03) | -0.13 ±0.11 |
| Deep Breath | (-0.02 ±0.02) | (-0.07 ±0.09) | -0.04 ±0.03 | -0.13 ±0.11 |
| Enlightenment | -0.04 ±0.03 | -0.15 ±0.14 | (0.00 ±0.05) | (-0.01 ±0.17) |
| Forethought | -0.04 ±0.02 | -0.20 ±0.09 | (-0.02 ±0.04) | -0.13 ±0.12 |
| Purity | -0.04 ±0.02 | -0.13 ±0.09 | -0.07 ±0.03 | (-0.05 ±0.11) |
| Jack of All Trades | -0.05 ±0.03 | -0.21 ±0.11 | -0.05 ±0.05 | -0.36 ±0.15 |

</details>

## Rare cards

From [Choose a rare colorless card](../neow/choose-a-rare-colorless-card.md): 15 cards, 77k runs. The AI took none of the three 4% of the time.

![Rare tier list](../images/study-neow-colorless-rare.jpg)

### Ranking

![Rare ranking](charts/neow-colorless-rare-ranking.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Tier | Wins per 100 | Taken | n shown |
|---|---:|---:|---:|---:|
| Apotheosis | S | +7.15 ±0.43 | 100% | 21k |
| Hand of Greed | A | +3.33 ±0.56 | 79% | 11k |
| Master of Strategy | A | +1.87 ±0.56 | 71% | 11k |
| Metamorphosis | C | (-0.20 ±0.47) | 59% | 17k |
| Thinking Ahead | C | (-0.44 ±0.44) | 31% | 21k |
| Magnetism | C | -0.75 ±0.41 | 38% | 27k |
| Secret Technique | C | -0.85 ±0.47 | 21% | 17k |
| Transmutation | C | -0.94 ±0.43 | never | 22k |
| Sadistic Nature | D | -1.12 ±0.46 | 1% | 18k |
| Violence | D | -1.32 ±0.74 | 45% | 5,623 |
| Panache | D | -1.33 ±0.48 | never | 16k |
| Secret Weapon | D | -1.63 ±0.47 | under 1% | 16k |
| The Bomb | D | -1.64 ±0.75 | 59% | 5,569 |
| Chrysalis | D | -1.87 ±0.56 | never | 11k |
| Mayhem | D | -2.51 ±0.54 | under 1% | 11k |

</details>

### Value against how often it is taken

The AI's favourites should sit top right. A card taken often but scoring low is one it may overrate.

![Rare: value and take rate](charts/neow-colorless-rare-taken.svg)

### By the Act 1 boss on the map

You can see the boss while you choose. Each column uses only runs with that boss, so it is about 1.7 times less certain than the ranking.

![Rare by Act 1 boss](charts/neow-colorless-rare-act1-boss.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | The Guardian | Hexaghost | Slime Boss | n shown |
|---|---:|---:|---:|---:|
| Apotheosis | +7.10 ±1.24 | +7.60 ±0.70 | +6.75 ±0.61 | 21k |
| Hand of Greed | +3.36 ±1.86 | +3.75 ±0.83 | +2.83 ±0.83 | 11k |
| Master of Strategy | +3.19 ±1.30 | +1.41 ±0.91 | +1.72 ±0.85 | 11k |
| Metamorphosis | (-0.86 ±1.30) | (+0.03 ±0.74) | (-0.24 ±0.68) | 17k |
| Thinking Ahead | (-0.32 ±1.31) | (-0.24 ±0.67) | -0.67 ±0.64 | 21k |
| Magnetism | (-0.01 ±1.00) | -0.83 ±0.65 | -0.96 ±0.61 | 27k |
| Secret Technique | (-0.17 ±1.30) | -1.12 ±0.74 | -0.79 ±0.68 | 17k |
| Transmutation | (-0.77 ±1.01) | -1.08 ±0.70 | -0.87 ±0.66 | 22k |
| Sadistic Nature | (-0.84 ±1.04) | -1.23 ±0.75 | -1.15 ±0.70 | 18k |
| Violence | -2.22 ±1.90 | -1.73 ±1.18 | (-0.56 ±1.11) | 5,623 |
| Panache | -1.41 ±1.28 | -1.36 ±0.75 | -1.26 ±0.73 | 16k |
| Secret Weapon | -1.27 ±1.21 | -2.29 ±0.78 | -1.18 ±0.68 | 16k |
| The Bomb | (-1.48 ±1.90) | -1.92 ±1.20 | -1.42 ±1.10 | 5,569 |
| Chrysalis | -2.92 ±1.30 | -1.82 ±0.92 | -1.43 ±0.85 | 11k |
| Mayhem | (-1.58 ±1.60) | -2.44 ±0.89 | -2.80 ±0.75 | 11k |

</details>

### In the boss fights

Deaths avoided per 100 boss fights when shown the card, among runs that reached that fight. Plus is good.

![Rare boss fights](charts/neow-colorless-rare-boss-fights.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Act 1 | Act 2 | Act 3 | Heart |
|---|---:|---:|---:|---:|
| Apotheosis | +0.31 ±0.04 | +0.93 ±0.16 | +0.33 ±0.07 | +1.31 ±0.20 |
| Hand of Greed | +0.07 ±0.06 | +0.23 ±0.21 | +0.14 ±0.09 | +0.90 ±0.26 |
| Master of Strategy | (+0.01 ±0.05) | (-0.02 ±0.21) | (+0.02 ±0.09) | +0.51 ±0.26 |
| Metamorphosis | +0.05 ±0.05 | +0.27 ±0.17 | (0.00 ±0.07) | (-0.20 ±0.22) |
| Thinking Ahead | (-0.02 ±0.04) | -0.22 ±0.16 | (0.00 ±0.07) | (-0.10 ±0.21) |
| Magnetism | +0.06 ±0.04 | (+0.06 ±0.15) | (-0.03 ±0.06) | (-0.12 ±0.19) |
| Secret Technique | -0.05 ±0.05 | -0.22 ±0.17 | (-0.01 ±0.07) | (-0.02 ±0.22) |
| Transmutation | -0.05 ±0.04 | (-0.07 ±0.16) | -0.09 ±0.07 | (-0.16 ±0.21) |
| Sadistic Nature | (-0.04 ±0.04) | (-0.11 ±0.17) | (-0.02 ±0.07) | -0.40 ±0.22 |
| Violence | -0.12 ±0.07 | (-0.23 ±0.28) | (-0.03 ±0.12) | (-0.29 ±0.35) |
| Panache | (-0.04 ±0.05) | (-0.14 ±0.18) | (-0.06 ±0.08) | -0.40 ±0.23 |
| Secret Weapon | -0.09 ±0.05 | (-0.15 ±0.18) | -0.10 ±0.07 | -0.46 ±0.22 |
| The Bomb | (+0.01 ±0.07) | (-0.20 ±0.28) | -0.12 ±0.12 | -0.56 ±0.35 |
| Chrysalis | -0.15 ±0.05 | -0.40 ±0.21 | (-0.08 ±0.09) | (-0.08 ±0.27) |
| Mayhem | -0.14 ±0.05 | -0.29 ±0.20 | -0.11 ±0.08 | -0.37 ±0.26 |

</details>

## What the drawback costs

The rare cards are never free. Below, the rare colorless option is compared with the other bonuses that carry the same drawback: a minus means the other bonuses did better on average.

![The rare option by drawback](charts/neow-colorless-drawbacks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Drawback | Wins per 100 | AI takes it | n offered | Runs that took it |
|---|---:|---:|---:|---:|
| Lose 10% max HP | -0.89 ±0.11 | 22% | 209k | 45k |
| Take 30% damage | -0.92 ±0.12 | 11% | 179k | 19k |
| Lose all gold | -0.35 ±0.12 | 6% | 208k | 13k |
| A curse | -0.21 ±0.12 | never | 209k | 0 |

</details>

The AI never paid a curse for a rare colorless card, so no card data exists for it.

Does a good card stay good whatever you paid? Each card against the other rare colorless cards, among runs that paid that drawback:

![Rare cards by drawback](charts/neow-colorless-rare-by-drawback.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | -10% max HP | 30% damage | Lose all gold |
|---|---:|---:|---:|
| Apotheosis | +6.88 ±0.54 | +7.24 ±0.92 | +8.08 ±1.14 |
| Hand of Greed | +3.00 ±0.67 | +4.35 ±1.21 | +3.25 ±1.97 |
| Master of Strategy | +1.50 ±0.72 | +2.20 ±1.13 | +2.63 ±1.41 |
| Metamorphosis | (+0.19 ±0.59) | (-0.71 ±0.99) | (-0.99 ±1.23) |
| Thinking Ahead | (-0.28 ±0.54) | (-0.25 ±0.94) | -1.47 ±1.22 |
| Magnetism | -0.99 ±0.53 | (+0.12 ±0.82) | -1.21 ±1.01 |
| Secret Technique | -0.98 ±0.59 | (-0.67 ±0.98) | (-0.65 ±1.22) |
| Transmutation | -0.88 ±0.58 | -1.52 ±0.86 | (-0.27 ±1.02) |
| Sadistic Nature | -1.13 ±0.63 | (-0.83 ±0.89) | -1.50 ±1.06 |
| Violence | (-0.78 ±0.97) | -3.32 ±1.47 | (+0.01 ±1.90) |
| Panache | -1.34 ±0.60 | -1.56 ±1.02 | (-0.81 ±1.38) |
| Secret Weapon | -1.75 ±0.60 | -1.51 ±0.99 | -1.34 ±1.26 |
| The Bomb | -1.66 ±0.98 | -1.89 ±1.46 | (-1.17 ±1.92) |
| Chrysalis | -2.18 ±0.74 | -1.62 ±1.13 | (-1.27 ±1.40) |
| Mayhem | -2.45 ±0.67 | -2.54 ±1.15 | -2.79 ±1.50 |

</details>

## Limits

- Which option to take was the AI's choice. The comparisons are only between runs that made the same choice, so they hold for how this AI plays, after taking that option.
- A card's number mixes how often it is picked with what it does when picked.
- With 35 cards and several splits, a few small differences will be luck.
- Colorless cards bought in shops have their [own tier list](../tier-lists/README.md#colorless-cards): a different question (paying gold later in the run).

## How this was counted

Neow's four options and the three cards on the colorless screen were rebuilt for every game by replaying it from its seed. Comparisons are matched on the drawback and on the Act 1 boss shown on the map. As a check, adding the first two fights to the matching moves no card's value by more than 0.02. Code: [colorless_study.py](../code/colorless_study.py).
