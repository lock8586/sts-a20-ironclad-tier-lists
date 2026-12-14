# Sentry and Sphere

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/sentry-and-sphere.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 36 of 68 overall, 6 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.08 per 100 fights** at equal HP (0.14 as actually fought, 1,778 deaths in 1.3M fights).
- **It takes 9.7% of max HP** on average, over 5.6 turns. The AI drinks 0.24 potions per fight (22% of fights use one or more).
- **HP going in:** under 35% HP it kills 6.33 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** Bite, [Reaper](../cards/reaper.md), [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Dropkick](../cards/dropkick.md) +1.2, [Clash](../cards/clash.md) +1.1, [Disarm](../cards/disarm.md) +1.1.

## HP going in

![HP going in](charts/sentry-and-sphere-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 6.33 | 8.2% | 0.38 | 19k |
| 35-59% | 0.44 | 10.0% | 0.27 | 111k |
| 60-84% | 0.02 | 9.9% | 0.28 | 368k |
| 85%+ | <0.01 | 9.7% | 0.21 | 758k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/sentry-and-sphere-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.23 | 14.3% | 5.7 | 36k |
| 21 | 0.22 | 13.6% | 5.7 | 93k |
| 22 | 0.24 | 12.9% | 5.7 | 145k |
| 23 | 0.37 | 12.0% | 6.0 | 10k |
| 24 | 0.11 | 11.3% | 5.8 | 115k |
| 25 | 0.24 | 10.5% | 5.8 | 101k |
| 27 | 0.17 | 9.2% | 5.7 | 117k |
| 28 | 0.11 | 8.6% | 5.6 | 148k |
| 29 | 0.08 | 8.1% | 5.5 | 147k |
| 30 | 0.09 | 7.6% | 5.5 | 150k |
| 31 | 0.08 | 7.4% | 5.5 | 194k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/sentry-and-sphere-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Swift Potion](../potions/swift-potion.md) | 15k | 1.2% |
| [Block Potion](../potions/block-potion.md) | 15k | 1.2% |
| [Regen Potion](../potions/regen-potion.md) | 14k | 1.1% |
| [Skill Potion](../potions/skill-potion.md) | 14k | 1.1% |
| [Speed Potion](../potions/speed-potion.md) | 14k | 1.1% |
| [Fire Potion](../potions/fire-potion.md) | 14k | 1.1% |
| [Flex Potion](../potions/flex-potion.md) | 13k | 1.0% |
| [Colorless Potion](../potions/colorless-potion.md) | 13k | 1.0% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/sentry-and-sphere-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Dropkick](../cards/dropkick.md) | +1.16 ±0.05 | +0.026 ±0.020 | 147k |
| [Clash](../cards/clash.md) | +1.10 ±0.17 | +0.133 ±0.076 | 14k |
| [Disarm](../cards/disarm.md) | +1.07 ±0.04 | +0.039 ±0.014 | 324k |
| Trip | +1.06 ±0.28 | (+0.085 ±0.123) | 5,346 |
| [Strike](../cards/strike.md) | +0.99 ±0.04 | (+0.011 ±0.015) | 967k |
| [Defend](../cards/defend.md) | +0.94 ±0.06 | (+0.005 ±0.019) | 1.1M |
| Blind | +0.91 ±0.21 | (+0.028 ±0.081) | 9,439 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.81 ±0.13 | +0.083 ±0.055 | 25k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +4.23 ±0.21 | +0.614 ±0.114 | 10k |
| Curse of the Bell | +2.36 ±0.13 | +0.178 ±0.056 | 25k |
| Clumsy | (-0.16 ±0.22) | (+0.063 ±0.076) | 8,067 |
| Necronomicurse | -2.17 ±0.16 | -0.151 ±0.075 | 18k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/sentry-and-sphere-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Bite | -4.22 ±0.18 | +0.109 ±0.059 | 11k |
| [Reaper](../cards/reaper.md) | -2.37 ±0.04 | +0.064 ±0.013 | 344k |
| [Feed](../cards/feed.md) | -2.25 ±0.04 | -0.058 ±0.013 | 425k |
| [Feel No Pain](../cards/feel-no-pain.md) | -1.89 ±0.04 | -0.097 ±0.013 | 609k |
| Bandage Up | -1.05 ±0.12 | (-0.035 ±0.040) | 28k |
| [Battle Trance](../cards/battle-trance.md) | -0.95 ±0.04 | -0.058 ±0.012 | 491k |
| Apotheosis | -0.76 ±0.07 | (-0.019 ±0.022) | 81k |
| [Fiend Fire](../cards/fiend-fire.md) | -0.69 ±0.04 | -0.045 ±0.016 | 239k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/sentry-and-sphere-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.54 ±0.05 | -0.044 ±0.014 | 173k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.23 ±0.12 | -0.068 ±0.048 | 30k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.22 ±0.09 | -0.060 ±0.025 | 46k |
| [Dead Branch](../relics/dead-branch.md) | -2.18 ±0.09 | -0.032 ±0.022 | 44k |
| [Enchiridion](../relics/enchiridion.md) | -2.03 ±0.12 | -0.101 ±0.049 | 31k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -1.92 ±0.10 | -0.063 ±0.030 | 38k |
| [Necronomicon](../relics/necronomicon.md) | -1.87 ±0.16 | -0.097 ±0.069 | 18k |
| [Horn Cleat](../relics/horn-cleat.md) | -1.64 ±0.07 | -0.051 ±0.020 | 87k |

</details>

**More HP lost with it**

![More HP lost with it](charts/sentry-and-sphere-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +3.18 ±0.10 | +0.166 ±0.041 | 39k |
| [Tiny House](../relics/tiny-house.md) | +2.65 ±0.16 | +0.192 ±0.073 | 17k |
| [Calling Bell](../relics/calling-bell.md) | +2.27 ±0.13 | +0.182 ±0.053 | 28k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.19 ±0.17 | (+0.001 ±0.063) | 15k |
| [Runic Cube](../relics/runic-cube.md) | +1.97 ±0.07 | +0.043 ±0.025 | 94k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.14 ±0.07 | +0.031 ±0.024 | 86k |
| [Mark of Pain](../relics/mark-of-pain.md) | +1.05 ±0.09 | (+0.027 ±0.035) | 55k |
| [Tiny Chest](../relics/tiny-chest.md) | +1.04 ±0.09 | +0.120 ±0.036 | 55k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/sentry-and-sphere-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -5.01 ±0.12 | -0.107 ±0.046 | 25k |
| [Blood Potion](../potions/blood-potion.md) | -4.09 ±0.11 | -0.027 ±0.023 | 24k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.61 ±0.26 | -0.143 ±0.093 | 6,213 |
| [Block Potion](../potions/block-potion.md) | -1.41 ±0.09 | -0.072 ±0.031 | 51k |
| [Duplication Potion](../potions/duplication-potion.md) | -0.78 ±0.09 | -0.069 ±0.035 | 43k |
| [Flex Potion](../potions/flex-potion.md) | -0.74 ±0.08 | -0.056 ±0.029 | 60k |
| [Speed Potion](../potions/speed-potion.md) | -0.66 ±0.11 | (-0.005 ±0.042) | 32k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.65 ±0.12 | -0.060 ±0.043 | 25k |

</details>

**More HP lost with it**

![More HP lost with it](charts/sentry-and-sphere-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fear Potion](../potions/fear-potion.md) | +0.44 ±0.09 | (+0.019 ±0.031) | 50k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.37 ±0.10 | (-0.004 ±0.031) | 42k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.33 ±0.11 | -0.060 ±0.040 | 31k |
| [Weak Potion](../potions/weak-potion.md) | +0.31 ±0.09 | (+0.030 ±0.031) | 44k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.31 ±0.19 | -0.175 ±0.086 | 11k |
| [Power Potion](../potions/power-potion.md) | +0.22 ±0.08 | -0.101 ±0.030 | 66k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.15 ±0.13 | -0.095 ±0.057 | 23k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.13 ±0.05 | -0.257 ±0.022 | 183k |

</details>
