# Red Slaver

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/red-slaver.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 57 of 68 overall, 6 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.01 per 100 fights** at equal HP (0.03 as actually fought, 312 deaths in 984k fights).
- **It takes 8.2% of max HP** on average, over 3.6 turns. The AI drinks 0.13 potions per fight (13% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.02 per 100; at 85%+ it kills 0.
- **Cards that help most here (tested):** Bandage Up, Apotheosis, Panic Button.
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Anchor](../relics/anchor.md), [Thread and Needle](../relics/thread-and-needle.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Dual Wield](../cards/dual-wield.md) +1.5, [Entrench](../cards/entrench.md) +1.4, [Rupture](../cards/rupture.md) +1.1.

## HP going in

![HP going in](charts/red-slaver-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 1.02 | 6.6% | 0.11 | 30k |
| 35-59% | <0.01 | 7.0% | 0.10 | 171k |
| 60-84% | <0.01 | 7.7% | 0.14 | 389k |
| 85%+ | 0 | 9.4% | 0.14 | 394k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/red-slaver-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | <0.01 | 13.8% | 4.1 | 51k |
| 5 | 0.01 | 12.8% | 4.1 | 135k |
| 6 | 0.07 | 12.1% | 4.1 | 5,696 |
| 7 | 0.03 | 10.2% | 3.9 | 80k |
| 8 | 0.05 | 9.0% | 3.7 | 77k |
| 10 | 0.05 | 7.6% | 3.6 | 92k |
| 11 | 0.04 | 6.8% | 3.5 | 125k |
| 12 | 0.04 | 6.4% | 3.5 | 122k |
| 13 | 0.03 | 5.9% | 3.4 | 124k |
| 14 | 0.04 | 5.7% | 3.4 | 172k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/red-slaver-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Speed Potion](../potions/speed-potion.md) | 13k | 1.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 10k | 1.0% |
| [Regen Potion](../potions/regen-potion.md) | 10k | 1.0% |
| [Block Potion](../potions/block-potion.md) | 10k | 1.0% |
| [Weak Potion](../potions/weak-potion.md) | 8,568 | 0.9% |
| [Fire Potion](../potions/fire-potion.md) | 6,046 | 0.6% |
| [Skill Potion](../potions/skill-potion.md) | 5,964 | 0.6% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 5,897 | 0.6% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Red Slaver twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/red-slaver-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Dual Wield](../cards/dual-wield.md) | +1.47 ±0.52 | (+0.100 ±0.200) | (+0.38 ±0.50) | 1,000 |
| [Entrench](../cards/entrench.md) | +1.36 ±0.51 | (-0.100 ±0.200) | (-0.07 ±0.50) | 1,000 |
| [Rupture](../cards/rupture.md) | +1.14 ±0.52 | (0.000 ±0.283) | (+0.12 ±0.49) | 1,000 |
| [Barricade](../cards/barricade.md) | +0.98 ±0.47 | 0.000 ±0.000 | (+0.10 ±0.45) | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +0.96 ±0.51 | (+0.100 ±0.347) | +0.92 ±0.48 | 1,000 |
| [Limit Break](../cards/limit-break.md) | +0.88 ±0.51 | 0.000 ±0.000 | (-0.22 ±0.50) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +0.79 ±0.50 | (-0.100 ±0.200) | (-0.28 ±0.47) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.76 ±0.51 | 0.000 ±0.000 | (+0.05 ±0.49) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/red-slaver-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Bandage Up | -4.05 ±0.49 | (-0.100 ±0.200) | (-0.34 ±0.46) | 1,000 |
| Apotheosis | -3.20 ±0.55 | 0.000 ±0.000 | +0.54 ±0.48 | 1,000 |
| Panic Button | -2.78 ±0.51 | 0.000 ±0.000 | -1.07 ±0.48 | 1,000 |
| Dark Shackles | -2.78 ±0.50 | (-0.100 ±0.200) | -0.62 ±0.45 | 1,000 |
| [Power Through](../cards/power-through.md) | -2.65 ±0.47 | 0.000 ±0.000 | -0.63 ±0.43 | 1,000 |
| [Armaments](../cards/armaments.md) | -2.18 ±0.49 | 0.000 ±0.000 | (0.00 ±0.46) | 1,000 |
| [Feed](../cards/feed.md) | -2.07 ±0.45 | (-0.100 ±0.200) | +1.54 ±0.43 | 1,000 |
| [Ghostly Armor](../cards/ghostly-armor.md) | -2.07 ±0.50 | (+0.100 ±0.200) | -0.59 ±0.48 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.68 ±0.46 | (-0.100 ±0.200) | (+0.07 ±0.47) | 1,000 |
| [Bash](../cards/bash.md) | +0.48 ±0.46 | 0.000 ±0.000 | (+0.12 ±0.45) | 1,000 |
| [Defend](../cards/defend.md) | (-0.17 ±0.47) | 0.000 ±0.000 | (-0.02 ±0.46) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Pain | +1.72 ±0.15 | (+0.010 ±0.031) | 9,390 |
| Clumsy | +0.30 ±0.20 | (-0.026 ±0.044) | 5,359 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/red-slaver-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -4.44 ±0.14 | (-0.028 ±0.032) | 11k |
| [Anchor](../relics/anchor.md) | -3.70 ±0.09 | -0.032 ±0.022 | 30k |
| [Thread and Needle](../relics/thread-and-needle.md) | -3.21 ±0.14 | (-0.030 ±0.033) | 11k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -2.67 ±0.11 | (-0.010 ±0.017) | 20k |
| [Magic Flower](../relics/magic-flower.md) | -2.54 ±0.14 | (-0.011 ±0.033) | 11k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.12 ±0.14 | (-0.010 ±0.026) | 12k |
| [Toolbox](../relics/toolbox.md) | -1.61 ±0.11 | (-0.006 ±0.026) | 17k |
| [Gambling Chip](../relics/gambling-chip.md) | -1.61 ±0.14 | (-0.014 ±0.035) | 11k |

</details>

**More HP lost with it**

![More HP lost with it](charts/red-slaver-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +1.73 ±0.14 | (+0.027 ±0.045) | 11k |
| [Bottled Flame](../relics/bottled-flame.md) | +1.28 ±0.17 | (+0.028 ±0.059) | 7,478 |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +1.01 ±0.11 | (-0.011 ±0.035) | 18k |
| [Bottled Tornado](../relics/bottled-tornado.md) | +1.00 ±0.14 | (+0.032 ±0.040) | 11k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.91 ±0.14 | (+0.007 ±0.046) | 12k |
| [Tiny Chest](../relics/tiny-chest.md) | +0.91 ±0.11 | (+0.029 ±0.033) | 19k |
| [Blood Vial](../relics/blood-vial.md) | +0.84 ±0.09 | (-0.004 ±0.021) | 28k |
| [Turnip](../relics/turnip.md) | +0.83 ±0.15 | (-0.006 ±0.043) | 10k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/red-slaver-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -6.59 ±0.19 | (-0.029 ±0.044) | 5,911 |
| [Regen Potion](../potions/regen-potion.md) | -5.78 ±0.10 | (-0.023 ±0.024) | 22k |
| [Blood Potion](../potions/blood-potion.md) | -4.74 ±0.11 | (-0.004 ±0.009) | 17k |
| [Block Potion](../potions/block-potion.md) | -2.18 ±0.08 | -0.033 ±0.018 | 39k |
| [Speed Potion](../potions/speed-potion.md) | -1.61 ±0.08 | (-0.018 ±0.021) | 31k |
| [Fire Potion](../potions/fire-potion.md) | -1.04 ±0.07 | -0.022 ±0.015 | 51k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -0.93 ±0.08 | (-0.004 ±0.019) | 32k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.77 ±0.07 | (-0.004 ±0.017) | 46k |

</details>

**More HP lost with it**

![More HP lost with it](charts/red-slaver-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.61 ±0.07 | (-0.010 ±0.017) | 47k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.47 ±0.09 | (+0.008 ±0.023) | 25k |
| [Elixir](../potions/elixir.md) | +0.45 ±0.08 | (+0.016 ±0.019) | 37k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.42 ±0.07 | (-0.007 ±0.016) | 43k |
| [Strength Potion](../potions/strength-potion.md) | +0.38 ±0.07 | (-0.007 ±0.015) | 46k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.31 ±0.10 | -0.037 ±0.027 | 20k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.24 ±0.08 | -0.021 ±0.019 | 34k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.16 ±0.07 | (-0.007 ±0.017) | 45k |

</details>
