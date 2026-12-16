# Lagavulin

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/lagavulin.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 1 elite. Ranked 28 of 68 overall, 3 of 3 among Act 1 elites.

## The short answer

- **It kills 0.13 per 100 fights** at equal HP (0.16 as actually fought, 6,374 deaths in 3.9M fights).
- **It takes 19.0% of max HP** on average, over 6.7 turns. The AI drinks 0.58 potions per fight (50% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.53 per 100; at 85%+ it kills 0.06.
- **Cards that help most here (tested):** Apotheosis, Metamorphosis, [Demon Form](../cards/demon-form.md).
- **Goes with less HP lost (relics):** [Brimstone](../relics/brimstone.md), [Ice Cream](../relics/ice-cream.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Entrench](../cards/entrench.md) +2.9, [Dual Wield](../cards/dual-wield.md) +2.1, [Searing Blow](../cards/searing-blow.md) +2.1.

## HP going in

![HP going in](charts/lagavulin-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.53 | 11.2% | 0.56 | 34k |
| 35-59% | 0.48 | 14.9% | 0.47 | 401k |
| 60-84% | 0.11 | 17.9% | 0.55 | 1.5M |
| 85%+ | 0.06 | 20.9% | 0.63 | 1.9M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/lagavulin-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 6 | 0.22 | 27.4% | 6.9 | 533k |
| 7 | 0.17 | 25.0% | 6.9 | 611k |
| 8 | 0.18 | 21.4% | 6.8 | 499k |
| 10 | 0.24 | 18.0% | 6.7 | 548k |
| 11 | 0.15 | 16.2% | 6.7 | 376k |
| 12 | 0.13 | 14.6% | 6.6 | 422k |
| 13 | 0.10 | 13.3% | 6.6 | 421k |
| 14 | 0.08 | 12.1% | 6.6 | 498k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/lagavulin-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 162k | 4.1% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 136k | 3.5% |
| [Block Potion](../potions/block-potion.md) | 115k | 2.9% |
| [Skill Potion](../potions/skill-potion.md) | 114k | 2.9% |
| [Colorless Potion](../potions/colorless-potion.md) | 107k | 2.7% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 106k | 2.7% |
| [Weak Potion](../potions/weak-potion.md) | 104k | 2.6% |
| [Attack Potion](../potions/attack-potion.md) | 102k | 2.6% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Lagavulin twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/lagavulin-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +2.95 ±0.84 | (0.000 ±0.283) | (-0.63 ±1.06) | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +2.12 ±0.84 | (+0.100 ±0.447) | (-0.34 ±1.08) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +2.06 ±0.82 | (0.000 ±0.283) | +1.98 ±1.08 | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +1.14 ±0.83 | (-0.100 ±0.200) | +2.36 ±1.08 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/lagavulin-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -23.52 ±1.18 | -1.200 ±0.689 | -13.00 ±1.30 | 1,000 |
| Metamorphosis | -20.56 ±1.39 | -3.100 ±1.097 | -12.61 ±1.39 | 1,000 |
| [Demon Form](../cards/demon-form.md) | -11.35 ±1.05 | -0.600 ±0.489 | -10.46 ±1.17 | 1,000 |
| The Bomb | -10.90 ±1.16 | -1.804 ±0.843 | -4.79 ±1.27 | 998 |
| Magnetism | -10.16 ±1.18 | -0.900 ±0.598 | -11.00 ±1.34 | 1,000 |
| [Bludgeon](../cards/bludgeon.md) | -9.86 ±1.18 | -2.300 ±0.949 | +2.05 ±1.20 | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -8.48 ±0.95 | (-0.300 ±0.447) | (+0.15 ±1.11) | 1,000 |
| [Juggernaut](../cards/juggernaut.md) | -8.17 ±1.03 | -1.000 ±0.630 | -7.05 ±1.20 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.99 ±0.80 | (0.000 ±0.400) | +1.15 ±1.02 | 1,000 |
| [Defend](../cards/defend.md) | +1.00 ±0.80 | (+0.200 ±0.283) | (+0.02 ±1.04) | 1,000 |
| [Bash](../cards/bash.md) | -2.56 ±0.93 | -0.900 ±0.661 | (-0.30 ±1.08) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +9.90 ±0.38 | +0.645 ±0.096 | 6,111 |
| Decay | +6.69 ±0.28 | +0.440 ±0.075 | 10k |
| Doubt | +5.73 ±0.24 | +0.753 ±0.061 | 14k |
| Parasite | +1.23 ±0.33 | (+0.054 ±0.085) | 7,699 |
| Pain | +1.21 ±0.15 | (-0.017 ±0.034) | 41k |
| Injury | +0.85 ±0.37 | +0.215 ±0.095 | 6,395 |
| Clumsy | -1.67 ±0.19 | -0.056 ±0.049 | 23k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/lagavulin-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Brimstone](../relics/brimstone.md) | -8.58 ±0.13 | -0.178 ±0.038 | 53k |
| [Ice Cream](../relics/ice-cream.md) | -8.56 ±0.15 | -0.134 ±0.040 | 37k |
| [Pocketwatch](../relics/pocketwatch.md) | -7.98 ±0.14 | -0.112 ±0.036 | 45k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -7.22 ±0.15 | -0.096 ±0.040 | 38k |
| [Preserved Insect](../relics/preserved-insect.md) | -4.89 ±0.08 | -0.146 ±0.025 | 125k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -4.49 ±0.15 | -0.080 ±0.041 | 38k |
| [Thread and Needle](../relics/thread-and-needle.md) | -4.43 ±0.15 | -0.054 ±0.039 | 39k |
| [Dead Branch](../relics/dead-branch.md) | -4.25 ±0.15 | (+0.006 ±0.030) | 39k |

</details>

**More HP lost with it**

![More HP lost with it](charts/lagavulin-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +5.46 ±0.14 | +0.244 ±0.043 | 41k |
| [Bottled Flame](../relics/bottled-flame.md) | +4.25 ±0.18 | +0.107 ±0.057 | 25k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.58 ±0.28 | (-0.023 ±0.066) | 11k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +2.56 ±0.11 | +0.088 ±0.033 | 69k |
| [Tiny Chest](../relics/tiny-chest.md) | +2.35 ±0.11 | +0.061 ±0.033 | 67k |
| [Regal Pillow](../relics/regal-pillow.md) | +2.31 ±0.10 | +0.035 ±0.025 | 92k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +2.16 ±0.14 | +0.080 ±0.044 | 41k |
| [Turnip](../relics/turnip.md) | +1.98 ±0.15 | +0.106 ±0.044 | 35k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/lagavulin-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -16.67 ±0.22 | -0.184 ±0.064 | 17k |
| [Blood Potion](../potions/blood-potion.md) | -8.11 ±0.10 | (-0.018 ±0.020) | 89k |
| [Regen Potion](../potions/regen-potion.md) | -7.76 ±0.09 | -0.084 ±0.027 | 98k |
| [Power Potion](../potions/power-potion.md) | -4.79 ±0.06 | -0.116 ±0.018 | 234k |
| [Block Potion](../potions/block-potion.md) | -4.60 ±0.07 | -0.072 ±0.020 | 175k |
| [Entropic Brew](../potions/entropic-brew.md) | -3.64 ±0.15 | -0.156 ±0.049 | 37k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | -3.55 ±0.06 | -0.118 ±0.018 | 220k |
| [Skill Potion](../potions/skill-potion.md) | -3.38 ±0.07 | -0.099 ±0.019 | 200k |

</details>

**More HP lost with it**

![More HP lost with it](charts/lagavulin-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +2.96 ±0.06 | -0.269 ±0.022 | 233k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +2.38 ±0.07 | +0.023 ±0.019 | 158k |
| [Ancient Potion](../potions/ancient-potion.md) | +2.01 ±0.08 | +0.099 ±0.022 | 136k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.94 ±0.11 | (+0.023 ±0.032) | 70k |
| [Explosive Potion](../potions/explosive-potion.md) | +0.69 ±0.07 | (-0.003 ±0.019) | 184k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.28 ±0.08 | -0.039 ±0.021 | 155k |

</details>
