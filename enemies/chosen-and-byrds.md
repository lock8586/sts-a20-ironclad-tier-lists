# Chosen and Byrds

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/chosen-and-byrds.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 35 of 68 overall, 5 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.09 per 100 fights** at equal HP (0.15 as actually fought, 1,818 deaths in 1.2M fights).
- **It takes 7.2% of max HP** on average, over 5.6 turns. The AI drinks 0.21 potions per fight (19% of fights use one or more).
- **HP going in:** under 35% HP it kills 5.15 per 100; at 85%+ it kills 0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Apotheosis, [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Pocketwatch](../relics/pocketwatch.md), [Enchiridion](../relics/enchiridion.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +1.5, [Clash](../cards/clash.md) +1.4, [Cleave](../cards/cleave.md) +1.2.

## HP going in

![HP going in](charts/chosen-and-byrds-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 5.15 | 6.7% | 0.32 | 18k |
| 35-59% | 0.53 | 7.7% | 0.24 | 107k |
| 60-84% | 0.06 | 7.3% | 0.25 | 352k |
| 85%+ | 0.01 | 7.1% | 0.18 | 707k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/chosen-and-byrds-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.24 | 11.0% | 5.7 | 26k |
| 21 | 0.24 | 10.3% | 5.7 | 72k |
| 22 | 0.27 | 9.8% | 5.7 | 125k |
| 23 | 0.36 | 9.4% | 5.9 | 9,853 |
| 24 | 0.15 | 8.7% | 5.7 | 108k |
| 25 | 0.22 | 8.0% | 5.7 | 97k |
| 27 | 0.16 | 6.9% | 5.6 | 114k |
| 28 | 0.11 | 6.4% | 5.5 | 145k |
| 29 | 0.11 | 6.0% | 5.5 | 146k |
| 30 | 0.10 | 5.8% | 5.5 | 148k |
| 31 | 0.09 | 5.5% | 5.5 | 193k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/chosen-and-byrds-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Liquid Bronze](../potions/liquid-bronze.md) | 16k | 1.4% |
| [Fire Potion](../potions/fire-potion.md) | 12k | 1.0% |
| [Regen Potion](../potions/regen-potion.md) | 12k | 1.0% |
| [Swift Potion](../potions/swift-potion.md) | 11k | 0.9% |
| [Ancient Potion](../potions/ancient-potion.md) | 11k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 10k | 0.9% |
| [Attack Potion](../potions/attack-potion.md) | 9,821 | 0.8% |
| [Weak Potion](../potions/weak-potion.md) | 9,440 | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Chosen and Byrds twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/chosen-and-byrds-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +1.55 ±0.65 | (+0.100 ±0.200) | (+0.18 ±0.64) | 1,000 |
| [Clash](../cards/clash.md) | +1.36 ±0.72 | (+0.300 ±0.447) | (+0.26 ±0.67) | 1,000 |
| [Cleave](../cards/cleave.md) | +1.16 ±0.62 | (+0.100 ±0.347) | (+0.02 ±0.59) | 1,000 |
| [Entrench](../cards/entrench.md) | +0.80 ±0.62 | (+0.100 ±0.200) | (+0.18 ±0.57) | 1,000 |
| [Combust](../cards/combust.md) | +0.79 ±0.63 | (+0.300 ±0.447) | (+0.07 ±0.59) | 1,000 |
| [Rampage](../cards/rampage.md) | +0.78 ±0.60 | (+0.100 ±0.200) | (-0.17 ±0.58) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/chosen-and-byrds-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.08 ±0.71 | (+0.300 ±0.529) | +1.12 ±0.60 | 1,000 |
| Apotheosis | -3.74 ±0.76 | (-0.100 ±0.447) | (+0.25 ±0.67) | 1,000 |
| [Feed](../cards/feed.md) | -3.05 ±0.62 | (+0.200 ±0.283) | (-0.22 ±0.59) | 1,000 |
| [Feel No Pain](../cards/feel-no-pain.md) | -3.05 ±0.66 | (+0.100 ±0.200) | -1.23 ±0.62 | 1,000 |
| Apparition | -2.80 ±1.19 | (-0.400 ±0.748) | (-0.03 ±1.15) | 1,000 |
| Bandage Up | -2.48 ±0.67 | 0.000 ±0.000 | (+0.41 ±0.61) | 1,000 |
| [Evolve](../cards/evolve.md) | -2.24 ±0.67 | (-0.100 ±0.200) | -1.72 ±0.63 | 1,000 |
| [Shockwave](../cards/shockwave.md) | -2.21 ±0.67 | (-0.100 ±0.200) | (-0.46 ±0.63) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bash](../cards/bash.md) | +0.85 ±0.59 | (0.000 ±0.283) | (+0.17 ±0.57) | 1,000 |
| [Defend](../cards/defend.md) | +0.85 ±0.61 | (0.000 ±0.283) | (+0.34 ±0.58) | 1,000 |
| [Strike](../cards/strike.md) | +0.68 ±0.60 | (+0.100 ±0.200) | (-0.41 ±0.58) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.38 ±0.21 | +0.515 ±0.116 | 9,886 |
| Curse of the Bell | +2.10 ±0.13 | +0.182 ±0.058 | 23k |
| Clumsy | (-0.06 ±0.22) | (+0.048 ±0.088) | 7,539 |
| Necronomicurse | -1.53 ±0.16 | -0.100 ±0.077 | 17k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/chosen-and-byrds-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.17 ±0.05 | -0.086 ±0.016 | 164k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.08 ±0.09 | -0.064 ±0.027 | 44k |
| [Enchiridion](../relics/enchiridion.md) | -1.92 ±0.12 | -0.126 ±0.052 | 30k |
| [Dead Branch](../relics/dead-branch.md) | -1.83 ±0.09 | -0.058 ±0.026 | 42k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.81 ±0.10 | (-0.025 ±0.037) | 36k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -1.74 ±0.12 | (-0.029 ±0.050) | 28k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -1.57 ±0.10 | -0.075 ±0.035 | 36k |
| [Magic Flower](../relics/magic-flower.md) | -1.36 ±0.10 | (+0.020 ±0.033) | 36k |

</details>

**More HP lost with it**

![More HP lost with it](charts/chosen-and-byrds-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.80 ±0.10 | +0.205 ±0.045 | 36k |
| [Tiny House](../relics/tiny-house.md) | +2.78 ±0.16 | +0.258 ±0.075 | 16k |
| [Calling Bell](../relics/calling-bell.md) | +2.06 ±0.13 | +0.179 ±0.055 | 26k |
| [Runic Cube](../relics/runic-cube.md) | +1.86 ±0.07 | (-0.007 ±0.028) | 88k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.79 ±0.17 | +0.094 ±0.067 | 14k |
| [Philosopher's Stone](../relics/philosopher-s-stone.md) | +1.43 ±0.09 | +0.096 ±0.039 | 53k |
| [Empty Cage](../relics/empty-cage.md) | +1.08 ±0.13 | +0.074 ±0.057 | 26k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.99 ±0.07 | +0.038 ±0.026 | 82k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/chosen-and-byrds-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.63 ±0.12 | -0.084 ±0.049 | 23k |
| [Blood Potion](../potions/blood-potion.md) | -3.61 ±0.12 | -0.035 ±0.029 | 22k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.52 ±0.25 | -0.175 ±0.106 | 5,967 |
| [Liquid Bronze](../potions/liquid-bronze.md) | -0.90 ±0.10 | -0.080 ±0.034 | 41k |
| [Block Potion](../potions/block-potion.md) | -0.75 ±0.09 | -0.056 ±0.035 | 47k |
| [Fire Potion](../potions/fire-potion.md) | -0.67 ±0.07 | -0.063 ±0.026 | 79k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.49 ±0.07 | -0.040 ±0.028 | 70k |
| [Liquid Memories](../potions/liquid-memories.md) | -0.38 ±0.08 | -0.103 ±0.031 | 64k |

</details>

**More HP lost with it**

![More HP lost with it](charts/chosen-and-byrds-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.74 ±0.20 | -0.143 ±0.094 | 10k |
| [Power Potion](../potions/power-potion.md) | +0.53 ±0.08 | -0.109 ±0.033 | 61k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.43 ±0.11 | (-0.027 ±0.043) | 30k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.36 ±0.10 | (-0.026 ±0.041) | 40k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.23 ±0.11 | -0.097 ±0.044 | 28k |
| [Strength Potion](../potions/strength-potion.md) | +0.21 ±0.09 | -0.053 ±0.034 | 52k |
| [Colorless Potion](../potions/colorless-potion.md) | +0.20 ±0.09 | -0.055 ±0.035 | 49k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.19 ±0.11 | (+0.022 ±0.043) | 29k |

</details>
