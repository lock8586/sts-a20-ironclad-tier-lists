# Chosen

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/chosen.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 52 of 68 overall, 13 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (0.01 as actually fought, 179 deaths in 2.0M fights).
- **It takes 5.9% of max HP** on average, over 4.5 turns. The AI drinks 0.17 potions per fight (16% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.21 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** Bite, [Feed](../cards/feed.md), [Feel No Pain](../cards/feel-no-pain.md).
- **Goes with less HP lost (relics):** [Necronomicon](../relics/necronomicon.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Runic Pyramid](../relics/runic-pyramid.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Apparition +2.4, [Brutality](../cards/brutality.md) +0.8, [Offering](../cards/offering.md) +0.8.

## HP going in

![HP going in](charts/chosen-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.21 | 4.7% | 0.21 | 5,290 |
| 35-59% | 0.08 | 5.8% | 0.15 | 55k |
| 60-84% | <0.01 | 6.3% | 0.19 | 471k |
| 85%+ | <0.01 | 5.8% | 0.17 | 1.4M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/chosen-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 18 | <0.01 | 6.3% | 4.5 | 984k |
| 19 | 0.01 | 5.8% | 4.5 | 367k |
| 20 | 0.01 | 5.6% | 4.5 | 292k |
| 21 | 0.02 | 5.3% | 4.6 | 181k |
| 22 | 0.04 | 5.2% | 4.6 | 88k |
| 24 | 0.02 | 4.5% | 4.6 | 19k |
| 25 | 0.06 | 4.3% | 4.5 | 12k |
| 27 | 0.04 | 3.7% | 4.4 | 7,782 |
| 28 | 0.06 | 3.5% | 4.3 | 6,769 |
| 29 | 0 | 3.1% | 4.2 | 3,488 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/chosen-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | 20k | 1.0% |
| [Block Potion](../potions/block-potion.md) | 20k | 1.0% |
| [Swift Potion](../potions/swift-potion.md) | 19k | 1.0% |
| [Regen Potion](../potions/regen-potion.md) | 17k | 0.9% |
| [Weak Potion](../potions/weak-potion.md) | 16k | 0.8% |
| [Speed Potion](../potions/speed-potion.md) | 16k | 0.8% |
| [Flex Potion](../potions/flex-potion.md) | 16k | 0.8% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 16k | 0.8% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/chosen-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Apparition | +2.39 ±0.19 | +0.146 ±0.035 | 7,414 |
| [Brutality](../cards/brutality.md) | +0.78 ±0.04 | (+0.004 ±0.005) | 187k |
| [Offering](../cards/offering.md) | +0.78 ±0.03 | -0.004 ±0.003 | 547k |
| [Rupture](../cards/rupture.md) | +0.73 ±0.08 | (+0.001 ±0.010) | 49k |
| [Combust](../cards/combust.md) | +0.72 ±0.06 | (+0.001 ±0.007) | 78k |
| [Spot Weakness](../cards/spot-weakness.md) | +0.68 ±0.03 | (+0.002 ±0.004) | 344k |
| [Defend](../cards/defend.md) | +0.66 ±0.04 | (0.000 ±0.004) | 1.7M |
| Finesse | +0.64 ±0.14 | (-0.008 ±0.020) | 14k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.00 ±0.18 | +0.063 ±0.034 | 9,867 |
| Curse of the Bell | +2.86 ±0.08 | +0.023 ±0.013 | 43k |
| Pain | +1.89 ±0.14 | (+0.001 ±0.014) | 14k |
| Doubt | +0.26 ±0.23 | (-0.011 ±0.028) | 5,276 |
| Clumsy | (-0.03 ±0.15) | (+0.001 ±0.017) | 11k |
| Necronomicurse | -4.08 ±0.22 | -0.104 ±0.070 | 9,000 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/chosen-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Bite | -2.72 ±0.22 | (-0.006 ±0.039) | 5,924 |
| [Feed](../cards/feed.md) | -2.01 ±0.03 | (-0.002 ±0.003) | 489k |
| [Feel No Pain](../cards/feel-no-pain.md) | -1.56 ±0.03 | -0.009 ±0.003 | 642k |
| Bandage Up | -1.38 ±0.10 | (-0.007 ±0.012) | 30k |
| [Reaper](../cards/reaper.md) | -1.34 ±0.03 | (0.000 ±0.003) | 459k |
| [Evolve](../cards/evolve.md) | -1.11 ±0.03 | -0.004 ±0.004 | 371k |
| [Fiend Fire](../cards/fiend-fire.md) | -0.82 ±0.03 | -0.003 ±0.003 | 352k |
| [Uppercut](../cards/uppercut.md) | -0.68 ±0.03 | (-0.004 ±0.004) | 370k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/chosen-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Necronomicon](../relics/necronomicon.md) | -3.15 ±0.26 | (-0.068 ±0.081) | 5,989 |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.74 ±0.21 | (-0.015 ±0.057) | 8,767 |
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.60 ±0.05 | -0.011 ±0.006 | 122k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -2.25 ±0.08 | (-0.006 ±0.008) | 43k |
| [Enchiridion](../relics/enchiridion.md) | -2.12 ±0.22 | -0.065 ±0.064 | 8,337 |
| [Brimstone](../relics/brimstone.md) | -2.04 ±0.10 | (-0.011 ±0.016) | 28k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.82 ±0.07 | (-0.004 ±0.005) | 48k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.46 ±0.08 | (-0.004 ±0.008) | 43k |

</details>

**More HP lost with it**

![More HP lost with it](charts/chosen-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Tiny House](../relics/tiny-house.md) | +2.50 ±0.14 | (+0.005 ±0.024) | 15k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.36 ±0.09 | +0.029 ±0.015 | 39k |
| [Calling Bell](../relics/calling-bell.md) | +2.10 ±0.11 | +0.040 ±0.023 | 24k |
| [Runic Cube](../relics/runic-cube.md) | +2.09 ±0.06 | (-0.007 ±0.010) | 77k |
| [Empty Cage](../relics/empty-cage.md) | +1.25 ±0.12 | (0.000 ±0.018) | 22k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.15 ±0.15 | (-0.013 ±0.021) | 12k |
| [Blood Vial](../relics/blood-vial.md) | +1.10 ±0.05 | (-0.001 ±0.005) | 116k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.95 ±0.05 | (+0.001 ±0.005) | 116k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/chosen-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.61 ±0.14 | (-0.011 ±0.018) | 13k |
| [Regen Potion](../potions/regen-potion.md) | -3.55 ±0.08 | (-0.005 ±0.010) | 39k |
| [Blood Potion](../potions/blood-potion.md) | -3.37 ±0.08 | (0.000 ±0.005) | 42k |
| [Block Potion](../potions/block-potion.md) | -1.35 ±0.06 | (-0.005 ±0.006) | 88k |
| [Liquid Memories](../potions/liquid-memories.md) | -0.83 ±0.05 | -0.009 ±0.006 | 108k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.66 ±0.05 | (-0.005 ±0.006) | 95k |
| [Flex Potion](../potions/flex-potion.md) | -0.64 ±0.05 | -0.007 ±0.006 | 105k |
| [Fire Potion](../potions/fire-potion.md) | -0.63 ±0.05 | (-0.004 ±0.005) | 131k |

</details>

**More HP lost with it**

![More HP lost with it](charts/chosen-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.53 ±0.06 | -0.008 ±0.007 | 93k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.50 ±0.08 | (+0.001 ±0.010) | 37k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.50 ±0.06 | (+0.003 ±0.006) | 76k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.23 ±0.04 | -0.019 ±0.006 | 197k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.18 ±0.07 | (-0.003 ±0.008) | 49k |
| [Strength Potion](../potions/strength-potion.md) | +0.15 ±0.06 | (-0.005 ±0.007) | 80k |
| [Elixir](../potions/elixir.md) | +0.11 ±0.06 | (+0.001 ±0.006) | 89k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.10 ±0.07 | (-0.007 ±0.008) | 50k |

</details>
