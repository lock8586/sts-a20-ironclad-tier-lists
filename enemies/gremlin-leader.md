# Gremlin Leader

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/gremlin-leader.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 elite. Ranked 15 of 68 overall, 2 of 3 among Act 2 elites.

## The short answer

- **It kills 0.35 per 100 fights** at equal HP (0.34 as actually fought, 11k deaths in 3.2M fights).
- **It takes 14.6% of max HP** on average, over 5.1 turns. The AI drinks 0.51 potions per fight (43% of fights use one or more).
- **HP going in:** under 35% HP it kills 8.98 per 100; at 85%+ it kills 0.14.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), J.A.X., Bite.
- **Goes with less HP lost (relics):** [Gremlin Horn](../relics/gremlin-horn.md), [Runic Pyramid](../relics/runic-pyramid.md), [Brimstone](../relics/brimstone.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Magnetism +1.6, [Defend](../cards/defend.md) +1.4, [Juggernaut](../cards/juggernaut.md) +1.3.

## HP going in

![HP going in](charts/gremlin-leader-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 8.98 | 9.6% | 0.69 | 17k |
| 35-59% | 1.61 | 12.5% | 0.58 | 179k |
| 60-84% | 0.41 | 13.6% | 0.57 | 877k |
| 85%+ | 0.14 | 15.1% | 0.47 | 2.2M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/gremlin-leader-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 23 | 0.52 | 16.5% | 5.2 | 530k |
| 24 | 0.56 | 17.3% | 5.2 | 440k |
| 25 | 0.36 | 15.1% | 5.1 | 420k |
| 27 | 0.33 | 14.1% | 5.1 | 419k |
| 28 | 0.27 | 13.7% | 5.1 | 300k |
| 29 | 0.24 | 13.2% | 5.1 | 340k |
| 30 | 0.19 | 12.8% | 5.1 | 350k |
| 31 | 0.14 | 12.3% | 5.0 | 429k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/gremlin-leader-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Fire Potion](../potions/fire-potion.md) | 112k | 3.5% |
| [Attack Potion](../potions/attack-potion.md) | 111k | 3.4% |
| [Power Potion](../potions/power-potion.md) | 110k | 3.4% |
| [Explosive Potion](../potions/explosive-potion.md) | 108k | 3.3% |
| [Swift Potion](../potions/swift-potion.md) | 81k | 2.5% |
| [Strength Potion](../potions/strength-potion.md) | 81k | 2.5% |
| [Skill Potion](../potions/skill-potion.md) | 73k | 2.3% |
| [Colorless Potion](../potions/colorless-potion.md) | 73k | 2.2% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/gremlin-leader-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Magnetism | +1.62 ±0.31 | +0.419 ±0.127 | 8,381 |
| [Defend](../cards/defend.md) | +1.45 ±0.05 | +0.101 ±0.020 | 2.9M |
| [Juggernaut](../cards/juggernaut.md) | +1.29 ±0.06 | +0.060 ±0.024 | 214k |
| [Evolve](../cards/evolve.md) | +1.26 ±0.03 | +0.111 ±0.014 | 882k |
| [Metallicize](../cards/metallicize.md) | +1.22 ±0.04 | +0.104 ±0.016 | 631k |
| [Clash](../cards/clash.md) | +1.17 ±0.16 | +0.265 ±0.070 | 34k |
| Apparition | +1.16 ±0.14 | +1.092 ±0.052 | 38k |
| Good Instincts | +1.15 ±0.26 | +0.193 ±0.113 | 11k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +5.02 ±0.19 | +1.064 ±0.097 | 25k |
| Writhe | +3.58 ±0.25 | +0.625 ±0.107 | 13k |
| Pain | +3.39 ±0.27 | +0.285 ±0.110 | 11k |
| Curse of the Bell | +2.89 ±0.11 | +0.406 ±0.049 | 66k |
| Shame | +2.69 ±0.31 | (+0.069 ±0.130) | 8,252 |
| Parasite | +1.43 ±0.36 | +0.218 ±0.145 | 6,191 |
| Clumsy | (+0.14 ±0.20) | (+0.030 ±0.080) | 19k |
| Necronomicurse | -1.74 ±0.12 | -0.180 ±0.058 | 64k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-leader-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -6.87 ±0.03 | (-0.013 ±0.013) | 890k |
| J.A.X. | -5.31 ±0.38 | (-0.089 ±0.138) | 5,120 |
| Bite | -2.26 ±0.15 | +0.635 ±0.058 | 32k |
| [Battle Trance](../cards/battle-trance.md) | -1.46 ±0.03 | -0.196 ±0.013 | 1.3M |
| Dramatic Entrance | -1.39 ±0.09 | -0.134 ±0.037 | 112k |
| [Spot Weakness](../cards/spot-weakness.md) | -1.22 ±0.04 | -0.093 ±0.015 | 793k |
| [Corruption](../cards/corruption.md) | -1.22 ±0.04 | -0.096 ±0.015 | 812k |
| [Inflame](../cards/inflame.md) | -1.21 ±0.04 | -0.070 ±0.016 | 668k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-leader-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Gremlin Horn](../relics/gremlin-horn.md) | -3.71 ±0.06 | -0.252 ±0.026 | 208k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -3.49 ±0.05 | -0.219 ±0.019 | 343k |
| [Brimstone](../relics/brimstone.md) | -3.09 ±0.11 | -0.247 ±0.049 | 64k |
| [Dead Branch](../relics/dead-branch.md) | -2.48 ±0.08 | -0.127 ±0.028 | 111k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.47 ±0.08 | -0.187 ±0.030 | 115k |
| [Enchiridion](../relics/enchiridion.md) | -2.45 ±0.10 | -0.197 ±0.045 | 91k |
| [Preserved Insect](../relics/preserved-insect.md) | -2.33 ±0.05 | -0.204 ±0.022 | 347k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -2.32 ±0.08 | -0.185 ±0.033 | 114k |

</details>

**More HP lost with it**

![More HP lost with it](charts/gremlin-leader-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +3.37 ±0.31 | +0.275 ±0.130 | 8,660 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.96 ±0.13 | +0.074 ±0.054 | 44k |
| [Tiny House](../relics/tiny-house.md) | +2.95 ±0.14 | +0.307 ±0.060 | 45k |
| [Calling Bell](../relics/calling-bell.md) | +2.83 ±0.11 | +0.396 ±0.047 | 73k |
| [Runic Cube](../relics/runic-cube.md) | +2.76 ±0.06 | +0.080 ±0.025 | 238k |
| [Black Star](../relics/black-star.md) | +2.20 ±0.30 | (+0.060 ±0.133) | 8,996 |
| [Velvet Choker](../relics/velvet-choker.md) | +2.19 ±0.10 | +0.207 ±0.042 | 85k |
| [Sacred Bark](../relics/sacred-bark.md) | +1.99 ±0.33 | (+0.099 ±0.148) | 7,709 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-leader-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -6.48 ±0.26 | -0.377 ±0.112 | 12k |
| [Regen Potion](../potions/regen-potion.md) | -4.19 ±0.10 | -0.073 ±0.044 | 70k |
| [Blood Potion](../potions/blood-potion.md) | -3.55 ±0.10 | -0.051 ±0.034 | 74k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -1.90 ±0.06 | -0.174 ±0.027 | 220k |
| [Entropic Brew](../potions/entropic-brew.md) | -1.75 ±0.14 | -0.202 ±0.070 | 39k |
| [Skill Potion](../potions/skill-potion.md) | -1.62 ±0.06 | -0.092 ±0.028 | 198k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.57 ±0.06 | -0.150 ±0.025 | 214k |
| [Fire Potion](../potions/fire-potion.md) | -1.45 ±0.06 | -0.116 ±0.023 | 265k |

</details>

**More HP lost with it**

![More HP lost with it](charts/gremlin-leader-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.59 ±0.04 | -0.328 ±0.020 | 481k |
| [Ancient Potion](../potions/ancient-potion.md) | +1.40 ±0.10 | +0.168 ±0.038 | 87k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.69 ±0.09 | (-0.006 ±0.034) | 106k |
| [Fear Potion](../potions/fear-potion.md) | +0.46 ±0.08 | +0.049 ±0.032 | 133k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.45 ±0.09 | -0.055 ±0.040 | 88k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.44 ±0.10 | +0.080 ±0.041 | 77k |
| [Essence of Steel](../potions/essence-of-steel.md) | +0.40 ±0.11 | +0.103 ±0.045 | 61k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.33 ±0.10 | -0.105 ±0.039 | 82k |

</details>
