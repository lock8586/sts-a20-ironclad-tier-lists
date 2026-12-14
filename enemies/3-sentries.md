# 3 Sentries

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-sentries.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 1 elite. Ranked 27 of 68 overall, 2 of 3 among Act 1 elites.

## The short answer

- **It kills 0.14 per 100 fights** at equal HP (0.18 as actually fought, 6,857 deaths in 3.9M fights).
- **It takes 20.6% of max HP** on average, over 8.0 turns. The AI drinks 0.55 potions per fight (48% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.85 per 100; at 85%+ it kills 0.05.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Feel No Pain](../cards/feel-no-pain.md), [Immolate](../cards/immolate.md).
- **Goes with less HP lost (relics):** [Pocketwatch](../relics/pocketwatch.md), [Dead Branch](../relics/dead-branch.md), [Charon's Ashes](../relics/charon-s-ashes.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Magnetism +6.2, Trip +4.3, [Rupture](../cards/rupture.md) +3.4.

## HP going in

![HP going in](charts/3-sentries-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.85 | 12.2% | 0.56 | 33k |
| 35-59% | 0.57 | 16.0% | 0.45 | 387k |
| 60-84% | 0.13 | 19.5% | 0.52 | 1.5M |
| 85%+ | 0.05 | 22.5% | 0.59 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-sentries-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 6 | 0.25 | 27.8% | 8.8 | 533k |
| 7 | 0.22 | 26.9% | 8.7 | 610k |
| 8 | 0.18 | 22.8% | 8.2 | 496k |
| 10 | 0.24 | 19.5% | 7.8 | 549k |
| 11 | 0.15 | 18.0% | 7.7 | 377k |
| 12 | 0.13 | 16.4% | 7.5 | 423k |
| 13 | 0.10 | 15.4% | 7.4 | 422k |
| 14 | 0.08 | 14.5% | 7.2 | 497k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-sentries-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Attack Potion](../potions/attack-potion.md) | 150k | 3.8% |
| [Fire Potion](../potions/fire-potion.md) | 135k | 3.5% |
| [Colorless Potion](../potions/colorless-potion.md) | 119k | 3.1% |
| [Skill Potion](../potions/skill-potion.md) | 112k | 2.9% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 111k | 2.9% |
| [Power Potion](../potions/power-potion.md) | 110k | 2.8% |
| [Block Potion](../potions/block-potion.md) | 107k | 2.7% |
| [Explosive Potion](../potions/explosive-potion.md) | 106k | 2.7% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/3-sentries-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Magnetism | +6.16 ±0.34 | +0.238 ±0.091 | 7,556 |
| Trip | +4.32 ±0.24 | +0.076 ±0.065 | 15k |
| [Rupture](../cards/rupture.md) | +3.39 ±0.19 | +0.165 ±0.053 | 25k |
| [Berserk](../cards/berserk.md) | +3.38 ±0.15 | +0.221 ±0.041 | 40k |
| Blind | +3.26 ±0.22 | +0.091 ±0.056 | 18k |
| [Dropkick](../cards/dropkick.md) | +3.20 ±0.07 | +0.121 ±0.018 | 213k |
| [Brutality](../cards/brutality.md) | +2.94 ±0.11 | +0.114 ±0.028 | 70k |
| [Searing Blow](../cards/searing-blow.md) | +2.69 ±0.23 | +0.210 ±0.063 | 17k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +9.72 ±0.38 | +0.860 ±0.091 | 6,079 |
| Decay | +6.58 ±0.29 | +0.401 ±0.071 | 10k |
| Doubt | +4.20 ±0.25 | +0.398 ±0.061 | 14k |
| Pain | +2.70 ±0.15 | +0.068 ±0.031 | 41k |
| Parasite | +0.45 ±0.34 | +0.084 ±0.083 | 7,719 |
| Injury | -0.58 ±0.37 | (+0.014 ±0.089) | 6,356 |
| Clumsy | -1.14 ±0.20 | (-0.008 ±0.047) | 23k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/3-sentries-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -8.57 ±0.07 | -0.031 ±0.016 | 200k |
| [Feel No Pain](../cards/feel-no-pain.md) | -8.10 ±0.04 | -0.164 ±0.010 | 747k |
| [Immolate](../cards/immolate.md) | -7.06 ±0.07 | -0.163 ±0.020 | 184k |
| [Fire Breathing](../cards/fire-breathing.md) | -5.88 ±0.05 | -0.167 ±0.015 | 335k |
| [Evolve](../cards/evolve.md) | -3.96 ±0.05 | -0.124 ±0.014 | 365k |
| [Whirlwind](../cards/whirlwind.md) | -2.93 ±0.08 | -0.132 ±0.023 | 159k |
| [Warcry](../cards/warcry.md) | -2.42 ±0.09 | -0.037 ±0.021 | 121k |
| Dramatic Entrance | -2.23 ±0.09 | -0.072 ±0.021 | 124k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/3-sentries-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Pocketwatch](../relics/pocketwatch.md) | -7.31 ±0.14 | -0.129 ±0.036 | 45k |
| [Dead Branch](../relics/dead-branch.md) | -7.03 ±0.15 | -0.063 ±0.029 | 39k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -6.43 ±0.15 | -0.125 ±0.039 | 37k |
| [Thread and Needle](../relics/thread-and-needle.md) | -5.97 ±0.15 | -0.088 ±0.040 | 39k |
| [Horn Cleat](../relics/horn-cleat.md) | -5.59 ±0.11 | -0.093 ±0.028 | 73k |
| [Preserved Insect](../relics/preserved-insect.md) | -5.10 ±0.08 | -0.141 ±0.025 | 124k |
| [Mercury Hourglass](../relics/mercury-hourglass.md) | -4.59 ±0.11 | -0.133 ±0.029 | 75k |
| [Orichalcum](../relics/orichalcum.md) | -4.35 ±0.08 | -0.155 ±0.024 | 129k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-sentries-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +5.13 ±0.15 | +0.335 ±0.046 | 41k |
| [Bottled Flame](../relics/bottled-flame.md) | +3.07 ±0.18 | (+0.048 ±0.058) | 25k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +2.36 ±0.11 | +0.078 ±0.034 | 69k |
| [Regal Pillow](../relics/regal-pillow.md) | +2.28 ±0.10 | +0.044 ±0.025 | 92k |
| [Unceasing Top](../relics/unceasing-top.md) | +2.26 ±0.16 | +0.118 ±0.045 | 33k |
| [Tiny Chest](../relics/tiny-chest.md) | +2.24 ±0.11 | +0.108 ±0.033 | 68k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +2.21 ±0.14 | +0.067 ±0.044 | 41k |
| [Turnip](../relics/turnip.md) | +2.08 ±0.16 | +0.078 ±0.046 | 34k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/3-sentries-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -17.90 ±0.22 | -0.191 ±0.066 | 17k |
| [Regen Potion](../potions/regen-potion.md) | -10.46 ±0.09 | -0.128 ±0.027 | 103k |
| [Blood Potion](../potions/blood-potion.md) | -8.93 ±0.10 | -0.070 ±0.020 | 89k |
| [Heart of Iron](../potions/heart-of-iron.md) | -8.04 ±0.09 | -0.229 ±0.030 | 100k |
| [Entropic Brew](../potions/entropic-brew.md) | -4.58 ±0.15 | -0.212 ±0.053 | 37k |
| [Essence of Steel](../potions/essence-of-steel.md) | -4.25 ±0.09 | -0.051 ±0.026 | 108k |
| [Attack Potion](../potions/attack-potion.md) | -3.91 ±0.06 | -0.177 ±0.018 | 294k |
| [Power Potion](../potions/power-potion.md) | -3.85 ±0.06 | -0.157 ±0.019 | 221k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-sentries-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +2.99 ±0.08 | +0.201 ±0.022 | 130k |
| [Fear Potion](../potions/fear-potion.md) | +2.70 ±0.07 | +0.121 ±0.021 | 164k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +2.64 ±0.06 | -0.301 ±0.022 | 233k |
| [Weak Potion](../potions/weak-potion.md) | +2.57 ±0.07 | +0.104 ±0.020 | 166k |
| [Cultist Potion](../potions/cultist-potion.md) | +2.50 ±0.09 | -0.048 ±0.026 | 102k |
| [Elixir](../potions/elixir.md) | +2.23 ±0.08 | +0.158 ±0.022 | 139k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +2.13 ±0.08 | -0.032 ±0.019 | 159k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +1.00 ±0.08 | -0.026 ±0.022 | 153k |

</details>
