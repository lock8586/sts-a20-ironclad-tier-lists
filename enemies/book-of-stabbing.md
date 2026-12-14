# Book of Stabbing

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/book-of-stabbing.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 elite. Ranked 19 of 68 overall, 3 of 3 among Act 2 elites.

## The short answer

- **It kills 0.30 per 100 fights** at equal HP (0.28 as actually fought, 9,035 deaths in 3.2M fights).
- **It takes 14.4% of max HP** on average, over 4.6 turns. The AI drinks 0.48 potions per fight (41% of fights use one or more).
- **HP going in:** under 35% HP it kills 10.96 per 100; at 85%+ it kills 0.08.
- **Goes with less HP lost (cards):** [Corruption](../cards/corruption.md), [Disarm](../cards/disarm.md), [Battle Trance](../cards/battle-trance.md).
- **Goes with less HP lost (relics):** [Dead Branch](../relics/dead-branch.md), [Pocketwatch](../relics/pocketwatch.md), [Thread and Needle](../relics/thread-and-needle.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Clash](../cards/clash.md) +2.9, Bite +2.5, Apparition +2.0.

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

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/book-of-stabbing-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Clash](../cards/clash.md) | +2.85 ±0.14 | +0.249 ±0.064 | 34k |
| Bite | +2.50 ±0.14 | +0.503 ±0.049 | 32k |
| Apparition | +2.05 ±0.13 | +0.861 ±0.044 | 38k |
| Magnetism | +2.02 ±0.28 | +0.285 ±0.108 | 8,515 |
| Dramatic Entrance | +1.87 ±0.08 | +0.086 ±0.032 | 112k |
| [Immolate](../cards/immolate.md) | +1.84 ±0.04 | +0.118 ±0.018 | 408k |
| Trip | +1.84 ±0.21 | (+0.019 ±0.089) | 15k |
| [Perfected Strike](../cards/perfected-strike.md) | +1.80 ±0.10 | +0.224 ±0.044 | 63k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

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

**Less HP lost with it**

![Less HP lost with it](charts/book-of-stabbing-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Corruption](../cards/corruption.md) | -2.79 ±0.03 | -0.081 ±0.013 | 813k |
| [Disarm](../cards/disarm.md) | -2.64 ±0.03 | -0.180 ±0.013 | 839k |
| [Battle Trance](../cards/battle-trance.md) | -1.67 ±0.03 | -0.134 ±0.011 | 1.3M |
| [Shockwave](../cards/shockwave.md) | -1.49 ±0.03 | -0.166 ±0.012 | 1.4M |
| [Body Slam](../cards/body-slam.md) | -1.44 ±0.03 | -0.060 ±0.012 | 993k |
| [Sentinel](../cards/sentinel.md) | -1.31 ±0.06 | (-0.003 ±0.021) | 209k |
| [Second Wind](../cards/second-wind.md) | -1.31 ±0.03 | -0.041 ±0.012 | 1.1M |
| [Offering](../cards/offering.md) | -1.00 ±0.03 | -0.220 ±0.012 | 1.1M |

</details>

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
