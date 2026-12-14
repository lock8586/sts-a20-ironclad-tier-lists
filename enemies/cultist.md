# Cultist

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/cultist.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 67 of 68 overall, 14 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (<0.01 as actually fought, 10 deaths in 3.7M fights).
- **It takes 4.1% of max HP** on average, over 3.6 turns. The AI drinks 0.02 potions per fight (2% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.05 per 100; at 85%+ it kills 0.
- **Goes with less HP lost (cards):** [Feed](../cards/feed.md), Bandage Up, Swift Strike.
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Orichalcum](../relics/orichalcum.md), [Brimstone](../relics/brimstone.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Entrench](../cards/entrench.md) +2.6, [Rupture](../cards/rupture.md) +2.3, [Barricade](../cards/barricade.md) +2.2.

## HP going in

![HP going in](charts/cultist-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.05 | 1.5% | 0.02 | 13k |
| 35-59% | <0.01 | 2.2% | 0.03 | 131k |
| 60-84% | <0.01 | 3.4% | 0.03 | 945k |
| 85%+ | 0 | 4.5% | 0.02 | 2.7M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/cultist-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 1 | <0.01 | 5.9% | 3.7 | 1.3M |
| 2 | <0.01 | 4.1% | 3.6 | 734k |
| 3 | <0.01 | 3.4% | 3.6 | 715k |
| 4 | <0.01 | 2.7% | 3.5 | 559k |
| 5 | <0.01 | 2.4% | 3.5 | 310k |
| 6 | 0 | 2.2% | 3.5 | 6,582 |
| 7 | 0 | 1.6% | 3.3 | 62k |
| 8 | <0.01 | 1.2% | 3.2 | 38k |
| 10 | 0 | 0.9% | 3.1 | 27k |
| 11 | 0 | 0.8% | 3.0 | 24k |
| 12 | 0 | 0.7% | 3.0 | 12k |
| 13 | 0.02 | 0.6% | 2.9 | 5,797 |
| 14 | 0 | 0.6% | 2.9 | 3,535 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/cultist-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | 13k | 0.4% |
| [Regen Potion](../potions/regen-potion.md) | 12k | 0.3% |
| [Speed Potion](../potions/speed-potion.md) | 6,820 | 0.2% |
| [Blood Potion](../potions/blood-potion.md) | 5,717 | 0.2% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 4,296 | 0.1% |
| [Explosive Potion](../potions/explosive-potion.md) | 4,217 | 0.1% |
| [Block Potion](../potions/block-potion.md) | 3,326 | 0.1% |
| [Fear Potion](../potions/fear-potion.md) | 3,163 | 0.1% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/cultist-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +2.61 ±0.07 | +0.005 ±0.003 | 20k |
| [Rupture](../cards/rupture.md) | +2.34 ±0.06 | (0.000 ±0.003) | 22k |
| [Barricade](../cards/barricade.md) | +2.22 ±0.06 | +0.003 ±0.003 | 26k |
| Magnetism | +2.13 ±0.11 | (0.000 ±0.005) | 7,714 |
| [Brutality](../cards/brutality.md) | +1.84 ±0.06 | (0.000 ±0.002) | 26k |
| [Exhume](../cards/exhume.md) | +1.82 ±0.06 | +0.004 ±0.002 | 26k |
| [Limit Break](../cards/limit-break.md) | +1.82 ±0.06 | (0.000 ±0.003) | 24k |
| [Sentinel](../cards/sentinel.md) | +1.78 ±0.06 | (0.000 ±0.003) | 24k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +4.96 ±0.06 | +0.005 ±0.002 | 22k |
| Doubt | +4.29 ±0.05 | +0.003 ±0.002 | 30k |
| Decay | +3.49 ±0.07 | (0.000 ±0.002) | 16k |
| Shame | +3.10 ±0.09 | (0.000 ±0.002) | 12k |
| Pain | +3.03 ±0.05 | +0.002 ±0.001 | 38k |
| Writhe | +1.97 ±0.09 | (0.000 ±0.002) | 12k |
| Normality | +1.89 ±0.09 | (0.000 ±0.002) | 11k |
| Injury | +1.37 ±0.08 | (0.000 ±0.002) | 16k |
| Parasite | +1.37 ±0.07 | (0.000 ±0.002) | 16k |
| Clumsy | +0.30 ±0.06 | (0.000 ±0.002) | 22k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/cultist-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feed](../cards/feed.md) | -2.52 ±0.03 | (0.000 ±0.001) | 78k |
| Bandage Up | -2.51 ±0.06 | (0.000 ±0.002) | 25k |
| Swift Strike | -1.96 ±0.06 | (0.000 ±0.002) | 25k |
| Trip | -1.84 ±0.09 | (0.000 ±0.002) | 11k |
| [Bludgeon](../cards/bludgeon.md) | -1.59 ±0.04 | (0.000 ±0.002) | 47k |
| Dramatic Entrance | -1.49 ±0.04 | (0.000 ±0.001) | 70k |
| [Carnage](../cards/carnage.md) | -1.44 ±0.03 | (0.000 ±0.001) | 140k |
| Flash of Steel | -1.20 ±0.05 | (0.000 ±0.002) | 41k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/cultist-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Magic Flower](../relics/magic-flower.md) | -1.84 ±0.12 | (-0.001 ±0.006) | 6,518 |
| [Orichalcum](../relics/orichalcum.md) | -1.58 ±0.07 | (-0.001 ±0.004) | 16k |
| [Brimstone](../relics/brimstone.md) | -1.45 ±0.10 | (-0.001 ±0.006) | 9,402 |
| [Whetstone](../relics/whetstone.md) | -1.26 ±0.09 | (-0.001 ±0.004) | 11k |
| [Bag of Marbles](../relics/bag-of-marbles.md) | -1.25 ±0.08 | (-0.001 ±0.005) | 13k |
| [Vajra](../relics/vajra.md) | -1.18 ±0.08 | (-0.001 ±0.004) | 15k |
| [Happy Flower](../relics/happy-flower.md) | -1.15 ±0.08 | (-0.001 ±0.005) | 14k |
| [Pen Nib](../relics/pen-nib.md) | -1.15 ±0.08 | (-0.001 ±0.005) | 14k |

</details>

**More HP lost with it**

![More HP lost with it](charts/cultist-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Mango](../relics/mango.md) | +0.79 ±0.12 | (0.000 ±0.005) | 6,507 |
| [Anchor](../relics/anchor.md) | +0.57 ±0.08 | (-0.001 ±0.004) | 13k |
| [Blood Vial](../relics/blood-vial.md) | +0.44 ±0.09 | (0.000 ±0.004) | 12k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.38 ±0.09 | (0.000 ±0.004) | 12k |
| [Turnip](../relics/turnip.md) | +0.33 ±0.12 | (-0.001 ±0.008) | 6,327 |
| [Shovel](../relics/shovel.md) | +0.23 ±0.12 | (-0.001 ±0.008) | 6,614 |
| [Stone Calendar](../relics/stone-calendar.md) | +0.23 ±0.12 | (-0.001 ±0.008) | 6,501 |
| [Calipers](../relics/calipers.md) | +0.22 ±0.12 | (-0.001 ±0.008) | 6,500 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/cultist-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -3.85 ±0.05 | (0.000 ±0.002) | 44k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.47 ±0.08 | (0.000 ±0.004) | 13k |
| [Blood Potion](../potions/blood-potion.md) | -1.72 ±0.04 | (0.000 ±0.000) | 48k |
| [Speed Potion](../potions/speed-potion.md) | -0.59 ±0.04 | (0.000 ±0.002) | 51k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.58 ±0.04 | (0.000 ±0.002) | 69k |
| [Block Potion](../potions/block-potion.md) | -0.52 ±0.04 | (0.000 ±0.002) | 67k |
| [Entropic Brew](../potions/entropic-brew.md) | -0.47 ±0.08 | (0.000 ±0.004) | 13k |
| [Fear Potion](../potions/fear-potion.md) | -0.41 ±0.04 | (0.000 ±0.002) | 61k |

</details>
