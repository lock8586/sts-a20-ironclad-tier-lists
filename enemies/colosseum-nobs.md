# Colosseum Nobs

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/colosseum-nobs.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 event fight. Ranked 18 of 68 overall, 2 of 3 among Act 2 event fights.

**Starts from:** [The Colosseum](../events/the-colosseum.md).

## The short answer

- **It kills 0.32 per 100 fights** at equal HP (0.42 as actually fought, 877 deaths in 208k fights).
- **It takes 11.7% of max HP** on average, over 4.2 turns. The AI drinks 0.27 potions per fight (25% of fights use one or more).
- **HP going in:** under 35% HP it kills 6.32 per 100; at 85%+ it kills 0.12.
- **Goes with less HP lost (cards):** [Feed](../cards/feed.md), [Fiend Fire](../cards/fiend-fire.md), [Reaper](../cards/reaper.md).
- **Goes with less HP lost (relics):** [Preserved Insect](../relics/preserved-insect.md), [Dead Branch](../relics/dead-branch.md), [Horn Cleat](../relics/horn-cleat.md).
- **Goes with less HP lost (potions):** [Liquid Memories](../potions/liquid-memories.md), [Attack Potion](../potions/attack-potion.md), [Distilled Chaos](../potions/distilled-chaos.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Combust](../cards/combust.md) +1.6, [Juggernaut](../cards/juggernaut.md) +1.6, [True Grit](../cards/true-grit.md) +1.1.

## HP going in

![HP going in](charts/colosseum-nobs-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 6.32 | 10.0% | 0.37 | 3,448 |
| 35-59% | 1.65 | 12.0% | 0.29 | 17k |
| 60-84% | 0.41 | 12.2% | 0.26 | 51k |
| 85%+ | 0.12 | 11.6% | 0.27 | 136k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/colosseum-nobs-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 27 | 0.61 | 13.2% | 4.3 | 36k |
| 28 | 0.47 | 12.3% | 4.3 | 46k |
| 29 | 0.43 | 11.7% | 4.2 | 43k |
| 30 | 0.25 | 11.0% | 4.2 | 43k |
| 31 | 0.38 | 10.6% | 4.2 | 40k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/colosseum-nobs-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Strength Potion](../potions/strength-potion.md) | 3,985 | 1.9% |
| [Attack Potion](../potions/attack-potion.md) | 3,956 | 1.9% |
| [Power Potion](../potions/power-potion.md) | 3,609 | 1.7% |
| [Fear Potion](../potions/fear-potion.md) | 3,269 | 1.6% |
| [Fire Potion](../potions/fire-potion.md) | 3,123 | 1.5% |
| [Energy Potion](../potions/energy-potion.md) | 3,022 | 1.5% |
| [Flex Potion](../potions/flex-potion.md) | 2,911 | 1.4% |
| [Swift Potion](../potions/swift-potion.md) | 2,662 | 1.3% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/colosseum-nobs-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Combust](../cards/combust.md) | +1.65 ±0.25 | +0.187 ±0.140 | 9,281 |
| [Juggernaut](../cards/juggernaut.md) | +1.59 ±0.20 | +0.257 ±0.104 | 15k |
| [True Grit](../cards/true-grit.md) | +1.12 ±0.14 | +0.091 ±0.074 | 35k |
| [Disarm](../cards/disarm.md) | +1.08 ±0.12 | +0.143 ±0.063 | 56k |
| [Havoc](../cards/havoc.md) | +1.02 ±0.13 | +0.246 ±0.074 | 41k |
| [Entrench](../cards/entrench.md) | +0.98 ±0.28 | +0.234 ±0.146 | 7,484 |
| [Barricade](../cards/barricade.md) | +0.92 ±0.16 | (+0.002 ±0.086) | 24k |
| [Warcry](../cards/warcry.md) | +0.91 ±0.13 | (+0.058 ±0.067) | 46k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/colosseum-nobs-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feed](../cards/feed.md) | -1.96 ±0.12 | -0.247 ±0.067 | 53k |
| [Fiend Fire](../cards/fiend-fire.md) | -1.55 ±0.13 | -0.155 ±0.070 | 42k |
| [Reaper](../cards/reaper.md) | -1.49 ±0.11 | (+0.008 ±0.051) | 61k |
| [Offering](../cards/offering.md) | -1.33 ±0.11 | -0.279 ±0.060 | 70k |
| [Uppercut](../cards/uppercut.md) | -0.90 ±0.12 | -0.123 ±0.068 | 47k |
| [Body Slam](../cards/body-slam.md) | -0.86 ±0.11 | -0.102 ±0.057 | 75k |
| [Pommel Strike](../cards/pommel-strike.md) | -0.83 ±0.11 | -0.154 ±0.060 | 137k |
| [Bludgeon](../cards/bludgeon.md) | -0.75 ±0.22 | (-0.028 ±0.120) | 12k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/colosseum-nobs-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Preserved Insect](../relics/preserved-insect.md) | -3.86 ±0.17 | -0.330 ±0.094 | 22k |
| [Dead Branch](../relics/dead-branch.md) | -2.64 ±0.26 | -0.138 ±0.107 | 8,306 |
| [Horn Cleat](../relics/horn-cleat.md) | -2.37 ±0.19 | -0.147 ±0.095 | 16k |
| [Snecko Eye](../relics/snecko-eye.md) | -2.20 ±0.20 | -0.117 ±0.087 | 15k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.18 ±0.27 | -0.272 ±0.122 | 7,919 |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -2.17 ±0.28 | -0.208 ±0.143 | 7,094 |
| [Slaver's Collar](../relics/slaver-s-collar.md) | -2.06 ±0.27 | (-0.115 ±0.155) | 8,325 |
| [Enchiridion](../relics/enchiridion.md) | -1.94 ±0.30 | (-0.118 ±0.170) | 6,484 |

</details>

**More HP lost with it**

![More HP lost with it](charts/colosseum-nobs-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Cube](../relics/runic-cube.md) | +1.99 ±0.20 | (+0.004 ±0.112) | 16k |
| [Astrolabe](../relics/astrolabe.md) | +1.65 ±0.20 | +0.200 ±0.106 | 16k |
| [Blood Vial](../relics/blood-vial.md) | +1.06 ±0.19 | +0.098 ±0.096 | 17k |
| [Regal Pillow](../relics/regal-pillow.md) | +0.97 ±0.21 | +0.178 ±0.116 | 14k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.96 ±0.27 | (+0.057 ±0.156) | 8,459 |
| [Dream Catcher](../relics/dream-catcher.md) | +0.95 ±0.19 | (-0.002 ±0.101) | 17k |
| [Tiny Chest](../relics/tiny-chest.md) | +0.95 ±0.27 | (+0.055 ±0.157) | 8,231 |
| [Turnip](../relics/turnip.md) | +0.90 ±0.30 | (+0.082 ±0.170) | 6,332 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/colosseum-nobs-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Liquid Memories](../potions/liquid-memories.md) | -2.18 ±0.24 | -0.262 ±0.132 | 9,866 |
| [Attack Potion](../potions/attack-potion.md) | -2.15 ±0.22 | -0.194 ±0.119 | 11k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -1.91 ±0.25 | -0.179 ±0.129 | 9,094 |
| [Fire Potion](../potions/fire-potion.md) | -1.80 ±0.23 | -0.137 ±0.116 | 11k |
| [Duplication Potion](../potions/duplication-potion.md) | -1.73 ±0.33 | (-0.149 ±0.174) | 5,059 |
| [Energy Potion](../potions/energy-potion.md) | -1.70 ±0.28 | (-0.125 ±0.149) | 7,347 |
| [Fear Potion](../potions/fear-potion.md) | -1.61 ±0.30 | (-0.113 ±0.153) | 6,146 |
| [Block Potion](../potions/block-potion.md) | -1.55 ±0.32 | (-0.131 ±0.155) | 5,321 |

</details>

**More HP lost with it**

![More HP lost with it](charts/colosseum-nobs-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.66 ±0.14 | -0.565 ±0.086 | 34k |
| [Elixir](../potions/elixir.md) | +0.26 ±0.25 | (+0.050 ±0.138) | 9,709 |

</details>
