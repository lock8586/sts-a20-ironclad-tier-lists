# 3 Cultists

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-cultists.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 32 of 68 overall, 3 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.10 per 100 fights** at equal HP (0.16 as actually fought, 2,980 deaths in 1.9M fights).
- **It takes 7.8% of max HP** on average, over 4.7 turns. The AI drinks 0.23 potions per fight (21% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.86 per 100; at 85%+ it kills 0.02.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), Bite.
- **Goes with less HP lost (relics):** [Charon's Ashes](../relics/charon-s-ashes.md), [Enchiridion](../relics/enchiridion.md), [Brimstone](../relics/brimstone.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Barricade](../cards/barricade.md) +1.4, Magnetism +1.4, [Clash](../cards/clash.md) +1.0.

## HP going in

![HP going in](charts/3-cultists-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.86 | 6.6% | 0.34 | 28k |
| 35-59% | 0.54 | 7.6% | 0.27 | 166k |
| 60-84% | 0.09 | 7.6% | 0.28 | 555k |
| 85%+ | 0.02 | 7.9% | 0.20 | 1.1M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-cultists-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.35 | 11.1% | 4.8 | 67k |
| 21 | 0.23 | 10.7% | 4.8 | 168k |
| 22 | 0.27 | 10.1% | 4.8 | 239k |
| 23 | 0.45 | 9.7% | 4.9 | 16k |
| 24 | 0.16 | 9.0% | 4.8 | 174k |
| 25 | 0.22 | 8.3% | 4.8 | 150k |
| 27 | 0.15 | 7.2% | 4.7 | 171k |
| 28 | 0.12 | 6.6% | 4.6 | 211k |
| 29 | 0.09 | 6.3% | 4.6 | 208k |
| 30 | 0.07 | 5.9% | 4.6 | 208k |
| 31 | 0.07 | 5.7% | 4.6 | 269k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-cultists-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Strength Potion](../potions/strength-potion.md) | 23k | 1.2% |
| [Explosive Potion](../potions/explosive-potion.md) | 22k | 1.2% |
| [Swift Potion](../potions/swift-potion.md) | 22k | 1.1% |
| [Attack Potion](../potions/attack-potion.md) | 21k | 1.1% |
| [Fire Potion](../potions/fire-potion.md) | 20k | 1.1% |
| [Colorless Potion](../potions/colorless-potion.md) | 20k | 1.0% |
| [Energy Potion](../potions/energy-potion.md) | 19k | 1.0% |
| [Flex Potion](../potions/flex-potion.md) | 18k | 1.0% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/3-cultists-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Barricade](../cards/barricade.md) | +1.38 ±0.05 | +0.098 ±0.018 | 196k |
| Magnetism | +1.36 ±0.28 | +0.233 ±0.105 | 5,608 |
| [Clash](../cards/clash.md) | +1.04 ±0.14 | +0.125 ±0.067 | 22k |
| Apparition | +1.02 ±0.12 | +0.555 ±0.039 | 25k |
| [Impervious](../cards/impervious.md) | +0.97 ±0.04 | (+0.012 ±0.013) | 404k |
| [Defend](../cards/defend.md) | +0.89 ±0.05 | +0.031 ±0.017 | 1.7M |
| Blind | +0.85 ±0.18 | (+0.002 ±0.068) | 14k |
| [Searing Blow](../cards/searing-blow.md) | +0.82 ±0.15 | +0.088 ±0.069 | 18k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.98 ±0.18 | +0.694 ±0.094 | 15k |
| Curse of the Bell | +2.57 ±0.11 | +0.243 ±0.048 | 38k |
| Writhe | +2.45 ±0.28 | +0.315 ±0.109 | 6,020 |
| Pain | +2.43 ±0.24 | +0.138 ±0.106 | 7,206 |
| Clumsy | (-0.02 ±0.18) | (-0.023 ±0.069) | 12k |
| Necronomicurse | -2.24 ±0.14 | -0.166 ±0.061 | 27k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/3-cultists-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.66 ±0.03 | (-0.007 ±0.012) | 512k |
| [Feed](../cards/feed.md) | -2.59 ±0.03 | -0.045 ±0.012 | 626k |
| Bite | -1.89 ±0.15 | +0.118 ±0.051 | 17k |
| [Shockwave](../cards/shockwave.md) | -1.42 ±0.03 | -0.106 ±0.011 | 754k |
| [Immolate](../cards/immolate.md) | -1.28 ±0.05 | -0.112 ±0.019 | 202k |
| [Battle Trance](../cards/battle-trance.md) | -1.09 ±0.03 | -0.080 ±0.011 | 729k |
| [Whirlwind](../cards/whirlwind.md) | -0.92 ±0.06 | -0.086 ±0.023 | 128k |
| Dramatic Entrance | -0.85 ±0.09 | -0.053 ±0.033 | 59k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/3-cultists-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Charon's Ashes](../relics/charon-s-ashes.md) | -1.98 ±0.08 | -0.084 ±0.028 | 56k |
| [Enchiridion](../relics/enchiridion.md) | -1.96 ±0.10 | -0.105 ±0.041 | 46k |
| [Brimstone](../relics/brimstone.md) | -1.91 ±0.12 | -0.121 ±0.053 | 27k |
| [Necronomicon](../relics/necronomicon.md) | -1.77 ±0.13 | -0.115 ±0.055 | 27k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.73 ±0.07 | -0.065 ±0.022 | 68k |
| [Dead Branch](../relics/dead-branch.md) | -1.55 ±0.07 | -0.039 ±0.021 | 65k |
| [Gremlin Horn](../relics/gremlin-horn.md) | -1.44 ±0.06 | -0.084 ±0.023 | 112k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -1.36 ±0.04 | -0.047 ±0.014 | 257k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-cultists-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +3.48 ±0.08 | +0.366 ±0.035 | 61k |
| [Tiny House](../relics/tiny-house.md) | +2.84 ±0.13 | +0.195 ±0.057 | 26k |
| [Calling Bell](../relics/calling-bell.md) | +2.55 ±0.10 | +0.235 ±0.045 | 42k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +2.47 ±0.30 | +0.223 ±0.124 | 5,142 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.08 ±0.14 | +0.076 ±0.051 | 22k |
| [Runic Cube](../relics/runic-cube.md) | +1.59 ±0.06 | +0.027 ±0.022 | 141k |
| [Empty Cage](../relics/empty-cage.md) | +1.42 ±0.11 | +0.129 ±0.044 | 41k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.12 ±0.06 | +0.063 ±0.021 | 128k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/3-cultists-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.18 ±0.10 | -0.086 ±0.040 | 37k |
| [Blood Potion](../potions/blood-potion.md) | -3.19 ±0.09 | (-0.008 ±0.025) | 36k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.58 ±0.21 | -0.168 ±0.084 | 9,135 |
| [Explosive Potion](../potions/explosive-potion.md) | -0.75 ±0.06 | -0.092 ±0.023 | 113k |
| [Energy Potion](../potions/energy-potion.md) | -0.60 ±0.07 | -0.079 ±0.026 | 92k |
| [Block Potion](../potions/block-potion.md) | -0.60 ±0.07 | -0.047 ±0.027 | 76k |
| [Flex Potion](../potions/flex-potion.md) | -0.53 ±0.07 | -0.093 ±0.026 | 90k |
| [Fire Potion](../potions/fire-potion.md) | -0.51 ±0.06 | -0.093 ±0.021 | 128k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-cultists-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +0.68 ±0.09 | +0.055 ±0.033 | 53k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.34 ±0.16 | -0.135 ±0.072 | 17k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.26 ±0.10 | -0.089 ±0.035 | 47k |
| [Weak Potion](../potions/weak-potion.md) | +0.25 ±0.08 | (-0.016 ±0.028) | 67k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.25 ±0.09 | -0.074 ±0.035 | 45k |
| [Elixir](../potions/elixir.md) | +0.22 ±0.07 | (-0.013 ±0.026) | 92k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.22 ±0.04 | -0.211 ±0.019 | 271k |
| [Power Potion](../potions/power-potion.md) | +0.15 ±0.07 | -0.110 ±0.026 | 100k |

</details>
