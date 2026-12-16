# Cultist

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/cultist.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 67 of 68 overall, 14 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (<0.01 as actually fought, 10 deaths in 3.7M fights).
- **It takes 4.1% of max HP** on average, over 3.6 turns. The AI drinks 0.02 potions per fight (2% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.05 per 100; at 85%+ it kills 0.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), [Bludgeon](../cards/bludgeon.md), [Fiend Fire](../cards/fiend-fire.md).
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Orichalcum](../relics/orichalcum.md), [Brimstone](../relics/brimstone.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Barricade](../cards/barricade.md) +2.0, [Entrench](../cards/entrench.md) +1.8, [Rupture](../cards/rupture.md) +1.8.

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

## Cards: tested in this fight

Real decks from the published games fought Cultist twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/cultist-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Barricade](../cards/barricade.md) | +2.05 ±0.43 | 0.000 ±0.000 | +0.54 ±0.47 | 1,000 |
| [Entrench](../cards/entrench.md) | +1.85 ±0.42 | 0.000 ±0.000 | +0.59 ±0.47 | 1,000 |
| [Rupture](../cards/rupture.md) | +1.77 ±0.41 | 0.000 ±0.000 | (+0.41 ±0.46) | 1,000 |
| [Limit Break](../cards/limit-break.md) | +1.64 ±0.40 | 0.000 ±0.000 | (+0.13 ±0.45) | 1,000 |
| [Brutality](../cards/brutality.md) | +1.48 ±0.39 | 0.000 ±0.000 | (+0.07 ±0.45) | 1,000 |
| Magnetism | +1.38 ±0.41 | 0.000 ±0.000 | (+0.41 ±0.47) | 1,000 |
| [Exhume](../cards/exhume.md) | +1.22 ±0.36 | 0.000 ±0.000 | (+0.03 ±0.41) | 1,000 |
| Purity | +1.15 ±0.36 | 0.000 ±0.000 | +0.60 ±0.43 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/cultist-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -3.26 ±0.35 | 0.000 ±0.000 | +0.55 ±0.40 | 1,000 |
| [Bludgeon](../cards/bludgeon.md) | -2.58 ±0.31 | 0.000 ±0.000 | -1.06 ±0.36 | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -2.34 ±0.31 | 0.000 ±0.000 | -0.68 ±0.35 | 1,000 |
| [Immolate](../cards/immolate.md) | -2.25 ±0.31 | 0.000 ±0.000 | (+0.12 ±0.37) | 1,000 |
| Bandage Up | -2.20 ±0.31 | 0.000 ±0.000 | +0.67 ±0.38 | 1,000 |
| Swift Strike | -2.15 ±0.31 | 0.000 ±0.000 | -0.60 ±0.38 | 1,000 |
| [Carnage](../cards/carnage.md) | -1.91 ±0.29 | 0.000 ±0.000 | -0.53 ±0.35 | 1,000 |
| [Wild Strike](../cards/wild-strike.md) | -1.86 ±0.32 | 0.000 ±0.000 | -0.75 ±0.37 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Defend](../cards/defend.md) | +0.57 ±0.30 | 0.000 ±0.000 | +1.16 ±0.38 | 1,000 |
| [Strike](../cards/strike.md) | -0.41 ±0.33 | 0.000 ±0.000 | -0.82 ±0.41 | 1,000 |
| [Bash](../cards/bash.md) | -2.87 ±0.46 | (-0.100 ±0.200) | -2.63 ±0.51 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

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

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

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
