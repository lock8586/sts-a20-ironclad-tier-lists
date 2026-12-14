# 3 Byrds

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-byrds.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 31 of 68 overall, 2 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.11 per 100 fights** at equal HP (0.06 as actually fought, 1,205 deaths in 2.0M fights).
- **It takes 10.5% of max HP** on average, over 5.2 turns. The AI drinks 0.32 potions per fight (29% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.89 per 100; at 85%+ it kills 0.02.
- **Goes with less HP lost (cards):** Bite, [Shockwave](../cards/shockwave.md), [Reaper](../cards/reaper.md).
- **Goes with less HP lost (relics):** [Bronze Scales](../relics/bronze-scales.md), [Tungsten Rod](../relics/tungsten-rod.md), [Necronomicon](../relics/necronomicon.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Apparition +8.8, [Defend](../cards/defend.md) +1.6, [Strike](../cards/strike.md) +1.6.

## HP going in

![HP going in](charts/3-byrds-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.89 | 7.5% | 0.42 | 4,272 |
| 35-59% | 0.63 | 10.0% | 0.31 | 49k |
| 60-84% | 0.08 | 11.2% | 0.33 | 452k |
| 85%+ | 0.02 | 10.3% | 0.32 | 1.5M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-byrds-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 18 | 0.04 | 11.2% | 5.2 | 982k |
| 19 | 0.08 | 10.2% | 5.2 | 367k |
| 20 | 0.08 | 9.8% | 5.1 | 292k |
| 21 | 0.08 | 9.6% | 5.1 | 181k |
| 22 | 0.13 | 9.3% | 5.1 | 88k |
| 23 | 0.19 | 9.8% | 5.3 | 2,071 |
| 24 | 0.11 | 8.4% | 5.1 | 19k |
| 25 | 0.18 | 7.7% | 4.9 | 12k |
| 27 | 0.07 | 6.7% | 4.8 | 7,647 |
| 28 | 0.06 | 6.2% | 4.6 | 6,939 |
| 29 | 0.06 | 5.5% | 4.6 | 3,527 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-byrds-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Liquid Bronze](../potions/liquid-bronze.md) | 58k | 3.0% |
| [Fire Potion](../potions/fire-potion.md) | 36k | 1.8% |
| [Weak Potion](../potions/weak-potion.md) | 35k | 1.8% |
| [Skill Potion](../potions/skill-potion.md) | 34k | 1.7% |
| [Block Potion](../potions/block-potion.md) | 31k | 1.6% |
| [Swift Potion](../potions/swift-potion.md) | 31k | 1.6% |
| [Explosive Potion](../potions/explosive-potion.md) | 30k | 1.5% |
| [Attack Potion](../potions/attack-potion.md) | 25k | 1.3% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/3-byrds-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Apparition | +8.79 ±0.26 | +0.417 ±0.055 | 6,901 |
| [Defend](../cards/defend.md) | +1.64 ±0.05 | +0.037 ±0.011 | 1.7M |
| [Strike](../cards/strike.md) | +1.58 ±0.04 | +0.043 ±0.010 | 1.6M |
| Hand of Greed | +1.57 ±0.22 | (-0.006 ±0.048) | 9,822 |
| Trip | +1.12 ±0.26 | (+0.037 ±0.060) | 7,581 |
| [Brutality](../cards/brutality.md) | +0.90 ±0.05 | -0.020 ±0.012 | 186k |
| [Barricade](../cards/barricade.md) | +0.86 ±0.06 | (-0.001 ±0.013) | 164k |
| [Clothesline](../cards/clothesline.md) | +0.83 ±0.04 | +0.030 ±0.010 | 292k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +4.50 ±0.24 | +0.115 ±0.068 | 9,639 |
| Curse of the Bell | +3.32 ±0.11 | +0.071 ±0.027 | 42k |
| Pain | +2.99 ±0.19 | (+0.029 ±0.041) | 13k |
| Doubt | +2.04 ±0.31 | +0.076 ±0.066 | 5,252 |
| Clumsy | +0.56 ±0.21 | (+0.003 ±0.042) | 11k |
| Necronomicurse | -4.38 ±0.28 | -0.293 ±0.126 | 9,114 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/3-byrds-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Bite | -5.49 ±0.30 | (+0.057 ±0.072) | 5,456 |
| [Shockwave](../cards/shockwave.md) | -3.21 ±0.03 | -0.044 ±0.007 | 588k |
| [Reaper](../cards/reaper.md) | -2.95 ±0.04 | +0.017 ±0.008 | 457k |
| [Whirlwind](../cards/whirlwind.md) | -2.93 ±0.06 | -0.051 ±0.015 | 126k |
| [Flame Barrier](../cards/flame-barrier.md) | -2.77 ±0.05 | -0.045 ±0.011 | 219k |
| [Feed](../cards/feed.md) | -2.71 ±0.04 | -0.016 ±0.008 | 489k |
| [Pummel](../cards/pummel.md) | -2.61 ±0.06 | -0.038 ±0.014 | 133k |
| [Battle Trance](../cards/battle-trance.md) | -1.46 ±0.03 | -0.029 ±0.007 | 587k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/3-byrds-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Bronze Scales](../relics/bronze-scales.md) | -3.97 ±0.06 | -0.059 ±0.014 | 132k |
| [Tungsten Rod](../relics/tungsten-rod.md) | -3.36 ±0.11 | -0.036 ±0.022 | 43k |
| [Necronomicon](../relics/necronomicon.md) | -2.93 ±0.34 | -0.164 ±0.137 | 6,133 |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.75 ±0.28 | (-0.017 ±0.106) | 8,595 |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -2.71 ±0.11 | -0.040 ±0.021 | 44k |
| [Enchiridion](../relics/enchiridion.md) | -2.47 ±0.29 | (-0.056 ±0.110) | 8,401 |
| [Dead Branch](../relics/dead-branch.md) | -2.17 ±0.10 | -0.018 ±0.017 | 48k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.16 ±0.10 | -0.038 ±0.018 | 48k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-byrds-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Brimstone](../relics/brimstone.md) | +10.30 ±0.13 | +0.951 ±0.028 | 28k |
| [Philosopher's Stone](../relics/philosopher-s-stone.md) | +7.94 ±0.11 | +0.331 ±0.030 | 46k |
| [Tiny House](../relics/tiny-house.md) | +2.81 ±0.19 | +0.065 ±0.050 | 15k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.41 ±0.12 | +0.078 ±0.033 | 39k |
| [Calling Bell](../relics/calling-bell.md) | +2.32 ±0.15 | +0.158 ±0.045 | 23k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.55 ±0.21 | (+0.017 ±0.046) | 12k |
| [Blood Vial](../relics/blood-vial.md) | +1.55 ±0.07 | +0.019 ±0.013 | 117k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.35 ±0.07 | +0.017 ±0.015 | 116k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/3-byrds-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -7.02 ±0.19 | -0.061 ±0.043 | 13k |
| [Regen Potion](../potions/regen-potion.md) | -5.32 ±0.11 | (-0.020 ±0.025) | 40k |
| [Blood Potion](../potions/blood-potion.md) | -5.03 ±0.10 | (-0.017 ±0.018) | 43k |
| [Liquid Bronze](../potions/liquid-bronze.md) | -3.36 ±0.08 | -0.054 ±0.017 | 82k |
| [Fire Potion](../potions/fire-potion.md) | -2.10 ±0.06 | -0.055 ±0.014 | 133k |
| [Block Potion](../potions/block-potion.md) | -1.79 ±0.08 | -0.020 ±0.016 | 89k |
| [Skill Potion](../potions/skill-potion.md) | -1.60 ±0.07 | -0.039 ±0.015 | 115k |
| [Weak Potion](../potions/weak-potion.md) | -1.32 ±0.08 | -0.022 ±0.017 | 84k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-byrds-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +1.36 ±0.09 | +0.077 ±0.019 | 67k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.08 ±0.05 | -0.076 ±0.013 | 197k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.86 ±0.11 | (-0.003 ±0.026) | 38k |
| [Strength Potion](../potions/strength-potion.md) | +0.66 ±0.08 | -0.020 ±0.017 | 80k |
| [Elixir](../potions/elixir.md) | +0.57 ±0.08 | (+0.015 ±0.017) | 87k |
| [Power Potion](../potions/power-potion.md) | +0.56 ±0.07 | (-0.013 ±0.017) | 93k |
| [Fear Potion](../potions/fear-potion.md) | +0.32 ±0.08 | (-0.015 ±0.018) | 77k |
| [Flex Potion](../potions/flex-potion.md) | +0.08 ±0.07 | -0.017 ±0.016 | 104k |

</details>
