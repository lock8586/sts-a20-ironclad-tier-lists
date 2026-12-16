# Masked Bandits

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/masked-bandits.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 event fight. Ranked 16 of 68 overall, 1 of 3 among Act 2 event fights.

**Starts from:** [Masked Bandits](../events/masked-bandits.md).

## The short answer

- **It kills 0.35 per 100 fights** at equal HP (0.40 as actually fought, 2,593 deaths in 644k fights).
- **It takes 16.0% of max HP** on average, over 4.0 turns. The AI drinks 0.69 potions per fight (56% of fights use one or more).
- **HP going in:** under 35% HP it kills 7.82 per 100; at 85%+ it kills 0.08.
- **Goes with less HP lost (relics):** [Charon's Ashes](../relics/charon-s-ashes.md), [Dead Branch](../relics/dead-branch.md), [Brimstone](../relics/brimstone.md).
- **Goes with less HP lost (potions):** [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md), [Entropic Brew](../potions/entropic-brew.md).

## HP going in

![HP going in](charts/masked-bandits-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 7.82 | 10.2% | 0.69 | 5,215 |
| 35-59% | 2.14 | 14.9% | 0.69 | 42k |
| 60-84% | 0.50 | 16.6% | 0.72 | 188k |
| 85%+ | 0.08 | 16.0% | 0.67 | 408k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/masked-bandits-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 19 | 0.68 | 21.0% | 4.0 | 112k |
| 20 | 0.58 | 18.9% | 4.0 | 98k |
| 21 | 0.43 | 17.3% | 4.0 | 88k |
| 22 | 0.35 | 16.3% | 4.0 | 82k |
| 23 | 0.60 | 16.1% | 4.1 | 2,827 |
| 24 | 0.23 | 15.0% | 4.0 | 37k |
| 25 | 0.37 | 14.2% | 4.0 | 31k |
| 27 | 0.26 | 12.6% | 3.9 | 34k |
| 28 | 0.20 | 11.8% | 3.9 | 42k |
| 29 | 0.22 | 11.4% | 3.9 | 40k |
| 30 | 0.16 | 10.8% | 3.8 | 39k |
| 31 | 0.14 | 10.7% | 3.8 | 36k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/masked-bandits-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Attack Potion](../potions/attack-potion.md) | 32k | 5.0% |
| [Fire Potion](../potions/fire-potion.md) | 26k | 4.0% |
| [Explosive Potion](../potions/explosive-potion.md) | 24k | 3.7% |
| [Power Potion](../potions/power-potion.md) | 22k | 3.4% |
| [Swift Potion](../potions/swift-potion.md) | 21k | 3.3% |
| [Colorless Potion](../potions/colorless-potion.md) | 20k | 3.1% |
| [Strength Potion](../potions/strength-potion.md) | 19k | 3.0% |
| [Flex Potion](../potions/flex-potion.md) | 19k | 3.0% |

</details>

## Cards

Cards have not been tested in this event fight.

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/masked-bandits-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Charon's Ashes](../relics/charon-s-ashes.md) | -3.94 ±0.23 | -0.184 ±0.083 | 16k |
| [Dead Branch](../relics/dead-branch.md) | -3.62 ±0.21 | (-0.062 ±0.063) | 18k |
| [Brimstone](../relics/brimstone.md) | -3.47 ±0.30 | -0.202 ±0.136 | 9,859 |
| [Horn Cleat](../relics/horn-cleat.md) | -3.43 ±0.16 | -0.138 ±0.056 | 36k |
| [Necronomicon](../relics/necronomicon.md) | -3.24 ±0.38 | -0.231 ±0.186 | 6,585 |
| [Snecko Eye](../relics/snecko-eye.md) | -3.15 ±0.15 | (+0.031 ±0.054) | 42k |
| [Enchiridion](../relics/enchiridion.md) | -2.95 ±0.32 | -0.173 ±0.139 | 9,873 |
| [Pandora's Box](../relics/pandora-s-box.md) | -2.84 ±0.12 | -0.189 ±0.047 | 73k |

</details>

**More HP lost with it**

![More HP lost with it](charts/masked-bandits-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +3.27 ±0.19 | +0.122 ±0.084 | 26k |
| [Tiny House](../relics/tiny-house.md) | +3.08 ±0.30 | +0.379 ±0.138 | 10k |
| [Calling Bell](../relics/calling-bell.md) | +2.88 ±0.24 | +0.577 ±0.116 | 16k |
| [Busted Crown](../relics/busted-crown.md) | +2.27 ±0.43 | (+0.196 ±0.201) | 5,020 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.13 ±0.38 | (-0.056 ±0.149) | 6,175 |
| [Ectoplasm](../relics/ectoplasm.md) | +1.75 ±0.32 | (+0.026 ±0.151) | 8,986 |
| [Meal Ticket](../relics/meal-ticket.md) | +1.72 ±0.15 | +0.138 ±0.060 | 43k |
| [Empty Cage](../relics/empty-cage.md) | +1.71 ±0.25 | +0.126 ±0.112 | 15k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/masked-bandits-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Blood Potion](../potions/blood-potion.md) | -5.06 ±0.24 | -0.104 ±0.074 | 14k |
| [Regen Potion](../potions/regen-potion.md) | -4.19 ±0.26 | (-0.102 ±0.105) | 13k |
| [Entropic Brew](../potions/entropic-brew.md) | -4.07 ±0.36 | -0.338 ±0.166 | 7,103 |
| [Attack Potion](../potions/attack-potion.md) | -4.07 ±0.13 | -0.307 ±0.056 | 56k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -3.65 ±0.15 | -0.281 ±0.065 | 41k |
| [Fire Potion](../potions/fire-potion.md) | -3.42 ±0.14 | -0.287 ±0.058 | 48k |
| [Explosive Potion](../potions/explosive-potion.md) | -3.21 ±0.15 | -0.268 ±0.063 | 41k |
| [Snecko Oil](../potions/snecko-oil.md) | -2.59 ±0.26 | -0.239 ±0.118 | 14k |

</details>

**More HP lost with it**

![More HP lost with it](charts/masked-bandits-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +2.70 ±0.11 | -0.454 ±0.051 | 82k |
| [Cultist Potion](../potions/cultist-potion.md) | +1.21 ±0.24 | (-0.080 ±0.099) | 15k |
| [Elixir](../potions/elixir.md) | +0.77 ±0.17 | (+0.032 ±0.072) | 31k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.67 ±0.20 | (-0.044 ±0.083) | 22k |
| [Speed Potion](../potions/speed-potion.md) | +0.37 ±0.24 | +0.120 ±0.096 | 16k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.33 ±0.24 | (-0.001 ±0.095) | 15k |
| [Weak Potion](../potions/weak-potion.md) | +0.24 ±0.19 | (-0.028 ±0.077) | 24k |

</details>
