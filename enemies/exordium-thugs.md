# Exordium Thugs

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/exordium-thugs.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 1 hallway fight. Ranked 39 of 68 overall, 2 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.07 per 100 fights** at equal HP (0.22 as actually fought, 3,059 deaths in 1.4M fights).
- **It takes 13.7% of max HP** on average, over 4.7 turns. The AI drinks 0.24 potions per fight (23% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.84 per 100; at 85%+ it kills 0.01.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), [Immolate](../cards/immolate.md).
- **Goes with less HP lost (relics):** [Thread and Needle](../relics/thread-and-needle.md), [Fossilized Helix](../relics/fossilized-helix.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Rupture](../cards/rupture.md) +2.0, [Entrench](../cards/entrench.md) +2.0, [Dark Embrace](../cards/dark-embrace.md) +2.0.

## HP going in

![HP going in](charts/exordium-thugs-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.84 | 9.4% | 0.32 | 40k |
| 35-59% | 0.37 | 11.4% | 0.21 | 238k |
| 60-84% | 0.04 | 13.0% | 0.23 | 557k |
| 85%+ | 0.01 | 15.7% | 0.26 | 583k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/exordium-thugs-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0.10 | 22.6% | 5.3 | 77k |
| 5 | 0.12 | 21.1% | 5.2 | 201k |
| 6 | 0.28 | 19.9% | 5.2 | 8,345 |
| 7 | 0.23 | 17.2% | 5.0 | 117k |
| 8 | 0.37 | 15.2% | 4.8 | 112k |
| 10 | 0.32 | 12.8% | 4.6 | 132k |
| 11 | 0.27 | 11.5% | 4.5 | 180k |
| 12 | 0.23 | 10.6% | 4.5 | 174k |
| 13 | 0.17 | 9.9% | 4.4 | 176k |
| 14 | 0.17 | 9.4% | 4.4 | 241k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/exordium-thugs-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Explosive Potion](../potions/explosive-potion.md) | 24k | 1.7% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 23k | 1.6% |
| [Fire Potion](../potions/fire-potion.md) | 22k | 1.6% |
| [Speed Potion](../potions/speed-potion.md) | 22k | 1.5% |
| [Block Potion](../potions/block-potion.md) | 22k | 1.5% |
| [Regen Potion](../potions/regen-potion.md) | 20k | 1.4% |
| [Weak Potion](../potions/weak-potion.md) | 17k | 1.2% |
| [Skill Potion](../potions/skill-potion.md) | 16k | 1.1% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/exordium-thugs-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Rupture](../cards/rupture.md) | +2.05 ±0.24 | +0.129 ±0.102 | 9,886 |
| [Entrench](../cards/entrench.md) | +2.01 ±0.28 | (+0.067 ±0.120) | 7,133 |
| [Dark Embrace](../cards/dark-embrace.md) | +1.95 ±0.06 | +0.061 ±0.022 | 182k |
| [Searing Blow](../cards/searing-blow.md) | +1.95 ±0.29 | +0.137 ±0.115 | 6,623 |
| [Dual Wield](../cards/dual-wield.md) | +1.87 ±0.24 | +0.211 ±0.103 | 9,651 |
| [Limit Break](../cards/limit-break.md) | +1.68 ±0.22 | (+0.050 ±0.091) | 12k |
| [Berserk](../cards/berserk.md) | +1.32 ±0.20 | +0.102 ±0.080 | 15k |
| [Burning Pact](../cards/burning-pact.md) | +1.20 ±0.06 | +0.034 ±0.024 | 154k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Pain | +2.08 ±0.21 | +0.159 ±0.064 | 13k |
| Clumsy | (-0.05 ±0.28) | +0.142 ±0.087 | 7,593 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/exordium-thugs-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -3.48 ±0.09 | (-0.009 ±0.030) | 85k |
| [Feed](../cards/feed.md) | -2.42 ±0.08 | -0.064 ±0.028 | 106k |
| [Immolate](../cards/immolate.md) | -2.37 ±0.10 | -0.115 ±0.036 | 63k |
| [Battle Trance](../cards/battle-trance.md) | -2.03 ±0.05 | -0.077 ±0.019 | 257k |
| Dramatic Entrance | -2.02 ±0.12 | -0.096 ±0.041 | 41k |
| [Power Through](../cards/power-through.md) | -1.66 ±0.06 | -0.052 ±0.022 | 191k |
| [Fiend Fire](../cards/fiend-fire.md) | -1.50 ±0.09 | -0.067 ±0.032 | 76k |
| [Shrug It Off](../cards/shrug-it-off.md) | -1.29 ±0.04 | -0.062 ±0.016 | 500k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/exordium-thugs-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Thread and Needle](../relics/thread-and-needle.md) | -4.23 ±0.19 | -0.106 ±0.069 | 15k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -3.86 ±0.20 | -0.099 ±0.069 | 15k |
| [Pocketwatch](../relics/pocketwatch.md) | -3.60 ±0.19 | -0.078 ±0.058 | 17k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -3.53 ±0.14 | (-0.008 ±0.041) | 29k |
| [Anchor](../relics/anchor.md) | -3.33 ±0.12 | -0.129 ±0.044 | 43k |
| [Horn Cleat](../relics/horn-cleat.md) | -3.13 ±0.14 | -0.060 ±0.050 | 30k |
| [Akabeko](../relics/akabeko.md) | -2.87 ±0.12 | -0.122 ±0.043 | 44k |
| [Brimstone](../relics/brimstone.md) | -2.72 ±0.21 | (-0.031 ±0.068) | 14k |

</details>

**More HP lost with it**

![More HP lost with it](charts/exordium-thugs-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +2.93 ±0.19 | +0.315 ±0.090 | 16k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +1.61 ±0.15 | +0.088 ±0.069 | 26k |
| [Regal Pillow](../relics/regal-pillow.md) | +1.45 ±0.13 | +0.096 ±0.050 | 37k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.36 ±0.12 | +0.067 ±0.050 | 38k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +1.34 ±0.18 | +0.164 ±0.088 | 17k |
| [Tiny Chest](../relics/tiny-chest.md) | +1.34 ±0.15 | +0.110 ±0.065 | 27k |
| [Peace Pipe](../relics/peace-pipe.md) | +1.34 ±0.20 | +0.155 ±0.087 | 14k |
| [Unceasing Top](../relics/unceasing-top.md) | +1.30 ±0.20 | (+0.084 ±0.088) | 14k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/exordium-thugs-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -11.91 ±0.26 | -0.229 ±0.102 | 8,333 |
| [Regen Potion](../potions/regen-potion.md) | -8.48 ±0.14 | -0.175 ±0.050 | 31k |
| [Blood Potion](../potions/blood-potion.md) | -7.44 ±0.16 | -0.029 ±0.023 | 24k |
| [Block Potion](../potions/block-potion.md) | -3.33 ±0.10 | -0.153 ±0.038 | 56k |
| [Fire Potion](../potions/fire-potion.md) | -3.05 ±0.09 | -0.175 ±0.033 | 74k |
| [Explosive Potion](../potions/explosive-potion.md) | -2.57 ±0.09 | -0.126 ±0.036 | 67k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -1.68 ±0.11 | -0.083 ±0.042 | 47k |
| [Speed Potion](../potions/speed-potion.md) | -1.68 ±0.11 | (-0.029 ±0.044) | 46k |

</details>

**More HP lost with it**

![More HP lost with it](charts/exordium-thugs-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Elixir](../potions/elixir.md) | +1.04 ±0.10 | +0.129 ±0.040 | 54k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.92 ±0.13 | (+0.019 ±0.050) | 36k |
| [Power Potion](../potions/power-potion.md) | +0.83 ±0.09 | -0.103 ±0.036 | 68k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.77 ±0.10 | (-0.004 ±0.036) | 61k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.66 ±0.11 | (-0.005 ±0.040) | 49k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.40 ±0.09 | -0.443 ±0.046 | 79k |
| [Strength Potion](../potions/strength-potion.md) | +0.40 ±0.09 | -0.107 ±0.034 | 68k |

</details>
