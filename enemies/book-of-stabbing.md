# Book of Stabbing

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/book-of-stabbing.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 elite. Ranked 19 of 68 overall, 3 of 3 among Act 2 elites.

## The short answer

- **It kills 0.30 per 100 fights** at equal HP (0.28 as actually fought, 9,035 deaths in 3.2M fights).
- **It takes 14.4% of max HP** on average, over 4.6 turns. The AI drinks 0.48 potions per fight (41% of fights use one or more).
- **HP going in:** under 35% HP it kills 10.96 per 100; at 85%+ it kills 0.08.
- **Cards that help most here (tested):** [Corruption](../cards/corruption.md), Apotheosis, J.A.X..
- **Goes with less HP lost (relics):** [Dead Branch](../relics/dead-branch.md), [Pocketwatch](../relics/pocketwatch.md), [Thread and Needle](../relics/thread-and-needle.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Hemokinesis](../cards/hemokinesis.md) +2.3, [Cleave](../cards/cleave.md) +2.0, [Perfected Strike](../cards/perfected-strike.md) +1.8.

## HP going in

![HP going in](charts/book-of-stabbing-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 10.96 | 12.0% | 0.67 | 16k |
| 35-59% | 1.59 | 14.5% | 0.52 | 172k |
| 60-84% | 0.31 | 14.7% | 0.53 | 855k |
| 85%+ | 0.08 | 14.3% | 0.46 | 2.2M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/book-of-stabbing-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 23 | 0.50 | 17.3% | 4.6 | 530k |
| 24 | 0.46 | 17.8% | 4.6 | 442k |
| 25 | 0.29 | 15.3% | 4.6 | 421k |
| 27 | 0.27 | 14.1% | 4.5 | 420k |
| 28 | 0.21 | 13.4% | 4.6 | 299k |
| 29 | 0.16 | 12.5% | 4.6 | 339k |
| 30 | 0.12 | 11.9% | 4.6 | 351k |
| 31 | 0.09 | 11.1% | 4.6 | 428k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/book-of-stabbing-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 110k | 3.4% |
| [Swift Potion](../potions/swift-potion.md) | 88k | 2.7% |
| [Skill Potion](../potions/skill-potion.md) | 85k | 2.6% |
| [Distilled Chaos](../potions/distilled-chaos.md) | 77k | 2.4% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 75k | 2.3% |
| [Energy Potion](../potions/energy-potion.md) | 75k | 2.3% |
| [Colorless Potion](../potions/colorless-potion.md) | 73k | 2.3% |
| [Attack Potion](../potions/attack-potion.md) | 73k | 2.2% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Book of Stabbing twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/book-of-stabbing-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Hemokinesis](../cards/hemokinesis.md) | +2.26 ±0.83 | (+0.300 ±0.447) | +1.20 ±0.99 | 1,000 |
| [Cleave](../cards/cleave.md) | +1.99 ±0.88 | (-0.100 ±0.447) | +2.13 ±1.05 | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.79 ±0.89 | (+0.400 ±0.565) | (+0.82 ±1.07) | 1,000 |
| [Rampage](../cards/rampage.md) | +1.78 ±0.78 | (-0.200 ±0.490) | (-0.21 ±0.93) | 1,000 |
| [Clash](../cards/clash.md) | +1.74 ±0.88 | (+0.300 ±0.529) | (+0.40 ±1.01) | 1,000 |
| [Combust](../cards/combust.md) | +1.62 ±0.84 | (-0.100 ±0.600) | +1.20 ±1.01 | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +1.53 ±0.86 | (-0.300 ±0.346) | (-0.15 ±1.01) | 1,000 |
| Bite | +1.51 ±1.14 | (-0.100 ±0.447) | (+0.65 ±1.29) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/book-of-stabbing-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Corruption](../cards/corruption.md) | -7.23 ±1.00 | (-0.500 ±0.528) | -2.08 ±1.06 | 1,000 |
| Apotheosis | -6.85 ±1.05 | (-0.500 ±0.721) | (-0.86 ±1.08) | 1,000 |
| J.A.X. | -5.08 ±0.99 | -1.000 ±0.690 | (+1.11 ±1.19) | 1,000 |
| Apparition | -4.78 ±1.43 | -1.400 ±1.163 | (-1.24 ±1.63) | 1,000 |
| [Offering](../cards/offering.md) | -4.59 ±0.92 | -0.700 ±0.528 | (-0.11 ±1.02) | 1,000 |
| Master of Strategy | -4.45 ±0.99 | (-0.500 ±0.528) | (+0.21 ±1.13) | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -4.44 ±0.93 | -0.700 ±0.528 | (-0.76 ±1.04) | 1,000 |
| [Shockwave](../cards/shockwave.md) | -4.08 ±0.90 | (-0.100 ±0.347) | (-0.23 ±0.98) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.42 ±0.80 | (0.000 ±0.283) | (+0.08 ±0.94) | 1,000 |
| [Bash](../cards/bash.md) | (+0.70 ±0.82) | (-0.300 ±0.447) | (-0.25 ±0.95) | 1,000 |
| [Defend](../cards/defend.md) | (+0.38 ±0.76) | (+0.100 ±0.200) | (-0.53 ±0.88) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +6.29 ±0.17 | +1.296 ±0.092 | 25k |
| Writhe | +4.74 ±0.23 | +0.303 ±0.092 | 13k |
| Shame | +4.62 ±0.29 | +0.254 ±0.114 | 8,160 |
| Pain | +4.32 ±0.25 | +0.274 ±0.097 | 11k |
| Curse of the Bell | +3.82 ±0.10 | +0.378 ±0.044 | 65k |
| Parasite | +1.62 ±0.33 | (+0.099 ±0.130) | 6,312 |
| Clumsy | (-0.13 ±0.18) | (+0.060 ±0.070) | 20k |
| Necronomicurse | -1.67 ±0.11 | -0.272 ±0.055 | 64k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/book-of-stabbing-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Dead Branch](../relics/dead-branch.md) | -3.46 ±0.08 | -0.107 ±0.024 | 110k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.58 ±0.08 | -0.123 ±0.026 | 116k |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.31 ±0.08 | -0.091 ±0.029 | 99k |
| [Preserved Insect](../relics/preserved-insect.md) | -2.29 ±0.05 | -0.209 ±0.020 | 346k |
| [Enchiridion](../relics/enchiridion.md) | -2.23 ±0.09 | -0.160 ±0.042 | 91k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | -2.13 ±0.07 | -0.106 ±0.033 | 145k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.10 ±0.05 | -0.102 ±0.016 | 343k |
| [Snecko Eye](../relics/snecko-eye.md) | -2.09 ±0.05 | (+0.012 ±0.018) | 265k |

</details>

**More HP lost with it**

![More HP lost with it](charts/book-of-stabbing-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +4.88 ±0.28 | +0.346 ±0.117 | 8,628 |
| [Calling Bell](../relics/calling-bell.md) | +3.75 ±0.10 | +0.367 ±0.041 | 73k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +3.32 ±0.12 | +0.093 ±0.048 | 44k |
| [Tiny House](../relics/tiny-house.md) | +3.14 ±0.13 | +0.399 ±0.055 | 45k |
| [Sacred Bark](../relics/sacred-bark.md) | +3.07 ±0.30 | +0.222 ±0.135 | 7,793 |
| [Black Star](../relics/black-star.md) | +2.63 ±0.28 | (+0.055 ±0.126) | 8,804 |
| [Runic Cube](../relics/runic-cube.md) | +2.02 ±0.06 | -0.078 ±0.022 | 238k |
| [Bottled Flame](../relics/bottled-flame.md) | +2.01 ±0.10 | +0.171 ±0.044 | 69k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/book-of-stabbing-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -8.48 ±0.24 | -0.314 ±0.101 | 12k |
| [Regen Potion](../potions/regen-potion.md) | -4.46 ±0.10 | -0.069 ±0.040 | 71k |
| [Blood Potion](../potions/blood-potion.md) | -4.43 ±0.09 | -0.042 ±0.027 | 75k |
| [Block Potion](../potions/block-potion.md) | -2.50 ±0.07 | -0.076 ±0.027 | 146k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -2.45 ±0.06 | -0.226 ±0.025 | 223k |
| [Heart of Iron](../potions/heart-of-iron.md) | -2.39 ±0.09 | -0.181 ±0.035 | 92k |
| [Skill Potion](../potions/skill-potion.md) | -2.03 ±0.06 | -0.108 ±0.025 | 201k |
| [Power Potion](../potions/power-potion.md) | -1.85 ±0.06 | -0.145 ±0.025 | 209k |

</details>

**More HP lost with it**

![More HP lost with it](charts/book-of-stabbing-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.75 ±0.04 | -0.282 ±0.018 | 479k |
| [Ancient Potion](../potions/ancient-potion.md) | +1.64 ±0.09 | +0.185 ±0.034 | 87k |
| [Explosive Potion](../potions/explosive-potion.md) | +0.70 ±0.06 | +0.070 ±0.024 | 197k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.56 ±0.09 | -0.068 ±0.035 | 82k |
| [Fire Potion](../potions/fire-potion.md) | +0.24 ±0.05 | -0.025 ±0.022 | 250k |
| [Strength Potion](../potions/strength-potion.md) | +0.21 ±0.07 | -0.033 ±0.027 | 147k |

</details>
