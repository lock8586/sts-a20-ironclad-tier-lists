# Gremlin Nob

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/gremlin-nob.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 1 elite. Ranked 21 of 68 overall, 1 of 3 among Act 1 elites.

## The short answer

- **It kills 0.25 per 100 fights** at equal HP (0.34 as actually fought, 13k deaths in 3.9M fights).
- **It takes 22.2% of max HP** on average, over 3.7 turns. The AI drinks 0.73 potions per fight (61% of fights use one or more).
- **HP going in:** under 35% HP it kills 6.36 per 100; at 85%+ it kills 0.07.
- **Cards that help most here (tested):** [Bludgeon](../cards/bludgeon.md), [Fiend Fire](../cards/fiend-fire.md), [Carnage](../cards/carnage.md).
- **Goes with less HP lost (relics):** [Brimstone](../relics/brimstone.md), [Preserved Insect](../relics/preserved-insect.md), [Captain's Wheel](../relics/captain-s-wheel.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Attack Potion](../potions/attack-potion.md), [Distilled Chaos](../potions/distilled-chaos.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Entrench](../cards/entrench.md) +4.4, Magnetism +3.1, [Barricade](../cards/barricade.md) +3.1.

## HP going in

![HP going in](charts/gremlin-nob-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 6.36 | 9.3% | 0.68 | 28k |
| 35-59% | 1.33 | 14.7% | 0.66 | 364k |
| 60-84% | 0.34 | 20.4% | 0.72 | 1.5M |
| 85%+ | 0.07 | 25.2% | 0.76 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/gremlin-nob-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 6 | 0.30 | 27.8% | 3.8 | 534k |
| 7 | 0.26 | 27.6% | 3.8 | 609k |
| 8 | 0.35 | 23.9% | 3.7 | 498k |
| 10 | 0.49 | 21.2% | 3.6 | 547k |
| 11 | 0.37 | 19.9% | 3.6 | 375k |
| 12 | 0.36 | 18.6% | 3.6 | 419k |
| 13 | 0.31 | 18.0% | 3.6 | 416k |
| 14 | 0.28 | 17.2% | 3.5 | 493k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/gremlin-nob-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Attack Potion](../potions/attack-potion.md) | 214k | 5.5% |
| [Strength Potion](../potions/strength-potion.md) | 183k | 4.7% |
| [Fire Potion](../potions/fire-potion.md) | 164k | 4.2% |
| [Fear Potion](../potions/fear-potion.md) | 162k | 4.2% |
| [Power Potion](../potions/power-potion.md) | 143k | 3.7% |
| [Flex Potion](../potions/flex-potion.md) | 137k | 3.5% |
| [Colorless Potion](../potions/colorless-potion.md) | 136k | 3.5% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 132k | 3.4% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Gremlin Nob twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/gremlin-nob-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +4.40 ±1.16 | +0.900 ±0.719 | +1.55 ±1.22 | 1,000 |
| Magnetism | +3.15 ±1.27 | (0.000 ±0.980) | +8.96 ±1.41 | 1,000 |
| [Barricade](../cards/barricade.md) | +3.08 ±1.14 | (+0.400 ±0.800) | +5.96 ±1.25 | 1,000 |
| Good Instincts | +2.95 ±1.16 | +0.800 ±0.747 | +6.13 ±1.28 | 1,000 |
| [Exhume](../cards/exhume.md) | +2.93 ±1.10 | (+0.300 ±0.663) | +2.58 ±1.19 | 1,000 |
| [True Grit](../cards/true-grit.md) | +2.89 ±1.13 | (+0.100 ±0.664) | +4.82 ±1.22 | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +2.70 ±1.15 | +0.700 ±0.599 | (+0.54 ±1.24) | 1,000 |
| [Limit Break](../cards/limit-break.md) | +2.53 ±1.10 | (+0.400 ±0.489) | +2.59 ±1.17 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/gremlin-nob-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bludgeon](../cards/bludgeon.md) | -16.47 ±1.41 | -1.900 ±0.952 | -7.86 ±1.35 | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -12.15 ±1.23 | (-0.500 ±0.528) | -5.37 ±1.25 | 1,000 |
| [Carnage](../cards/carnage.md) | -11.72 ±1.25 | -1.100 ±0.718 | -5.54 ±1.28 | 1,000 |
| [Immolate](../cards/immolate.md) | -11.61 ±1.31 | -1.800 ±0.888 | -2.00 ±1.35 | 1,000 |
| Metamorphosis | -9.61 ±1.55 | -1.900 ±1.071 | +3.81 ±1.51 | 1,000 |
| Apotheosis | -9.43 ±1.32 | -0.700 ±0.599 | +8.14 ±1.38 | 1,000 |
| [Offering](../cards/offering.md) | -9.31 ±1.18 | -0.700 ±0.528 | -4.75 ±1.23 | 1,000 |
| Hand of Greed | -8.27 ±1.19 | (-0.400 ±0.632) | -3.85 ±1.29 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Defend](../cards/defend.md) | +2.63 ±1.07 | +0.500 ±0.446 | +2.46 ±1.18 | 1,000 |
| [Strike](../cards/strike.md) | (+0.62 ±1.10) | (+0.300 ±0.529) | (-0.90 ±1.19) | 1,000 |
| [Bash](../cards/bash.md) | -5.53 ±1.19 | (-0.400 ±0.748) | -4.76 ±1.23 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Doubt | +6.25 ±0.30 | +0.873 ±0.090 | 14k |
| Regret | +5.30 ±0.47 | +1.036 ±0.138 | 6,146 |
| Decay | +5.22 ±0.36 | +0.621 ±0.111 | 10k |
| Parasite | +2.38 ±0.42 | +0.336 ±0.127 | 7,394 |
| Injury | +1.90 ±0.45 | +0.404 ±0.136 | 6,405 |
| Pain | +1.33 ±0.18 | +0.065 ±0.048 | 41k |
| Clumsy | (+0.12 ±0.24) | (+0.012 ±0.071) | 23k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-nob-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Brimstone](../relics/brimstone.md) | -12.35 ±0.16 | -0.347 ±0.056 | 53k |
| [Preserved Insect](../relics/preserved-insect.md) | -9.79 ±0.10 | -0.356 ±0.038 | 125k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -7.72 ±0.18 | -0.325 ±0.063 | 38k |
| [Pocketwatch](../relics/pocketwatch.md) | -6.86 ±0.17 | -0.263 ±0.054 | 46k |
| [Strike Dummy](../relics/strike-dummy.md) | -5.87 ±0.13 | -0.262 ±0.046 | 76k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -5.79 ±0.18 | -0.130 ±0.059 | 38k |
| [Horn Cleat](../relics/horn-cleat.md) | -4.98 ±0.13 | -0.174 ±0.044 | 73k |
| [Bag of Marbles](../relics/bag-of-marbles.md) | -4.46 ±0.11 | -0.161 ±0.038 | 105k |

</details>

**More HP lost with it**

![More HP lost with it](charts/gremlin-nob-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +3.32 ±0.18 | +0.437 ±0.064 | 40k |
| [Stone Calendar](../relics/stone-calendar.md) | +2.73 ±0.19 | +0.175 ±0.064 | 37k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +2.43 ±0.14 | +0.160 ±0.051 | 68k |
| [Tiny Chest](../relics/tiny-chest.md) | +2.34 ±0.14 | +0.149 ±0.050 | 67k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +2.29 ±0.17 | +0.252 ±0.066 | 41k |
| [Regal Pillow](../relics/regal-pillow.md) | +2.23 ±0.12 | +0.091 ±0.039 | 91k |
| [Turnip](../relics/turnip.md) | +2.16 ±0.19 | +0.219 ±0.069 | 34k |
| [Peace Pipe](../relics/peace-pipe.md) | +2.04 ±0.20 | +0.077 ±0.069 | 33k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-nob-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -20.08 ±0.27 | -0.384 ±0.093 | 17k |
| [Attack Potion](../potions/attack-potion.md) | -9.25 ±0.07 | -0.313 ±0.024 | 308k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -7.07 ±0.08 | -0.276 ±0.030 | 194k |
| [Entropic Brew](../potions/entropic-brew.md) | -6.81 ±0.18 | -0.313 ±0.067 | 40k |
| [Fire Potion](../potions/fire-potion.md) | -6.41 ±0.07 | -0.251 ±0.024 | 251k |
| [Liquid Memories](../potions/liquid-memories.md) | -6.34 ±0.09 | -0.243 ±0.030 | 177k |
| [Fear Potion](../potions/fear-potion.md) | -6.28 ±0.08 | -0.216 ±0.028 | 191k |
| [Duplication Potion](../potions/duplication-potion.md) | -5.77 ±0.09 | -0.189 ±0.031 | 159k |

</details>

**More HP lost with it**

![More HP lost with it](charts/gremlin-nob-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +5.11 ±0.08 | -0.535 ±0.030 | 233k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +5.04 ±0.11 | +0.215 ±0.032 | 117k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +3.86 ±0.09 | +0.084 ±0.028 | 161k |
| [Elixir](../potions/elixir.md) | +2.73 ±0.10 | +0.138 ±0.030 | 145k |
| [Speed Potion](../potions/speed-potion.md) | +2.72 ±0.11 | +0.079 ±0.034 | 116k |
| [Cultist Potion](../potions/cultist-potion.md) | +2.28 ±0.11 | -0.039 ±0.036 | 108k |
| [Essence of Steel](../potions/essence-of-steel.md) | +0.80 ±0.11 | -0.049 ±0.036 | 104k |
| [Skill Potion](../potions/skill-potion.md) | +0.52 ±0.09 | -0.039 ±0.028 | 188k |

</details>
