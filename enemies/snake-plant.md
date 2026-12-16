# Snake Plant

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/snake-plant.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 40 of 68 overall, 8 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.06 per 100 fights** at equal HP (0.11 as actually fought, 3,511 deaths in 3.2M fights).
- **It takes 10.5% of max HP** on average, over 4.3 turns. The AI drinks 0.25 potions per fight (24% of fights use one or more).
- **HP going in:** under 35% HP it kills 6.44 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** Apotheosis, [Reaper](../cards/reaper.md), Bandage Up.
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Pocketwatch](../relics/pocketwatch.md), [Enchiridion](../relics/enchiridion.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +1.9, [Cleave](../cards/cleave.md) +1.5, [Perfected Strike](../cards/perfected-strike.md) +1.5.

## HP going in

![HP going in](charts/snake-plant-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 6.44 | 9.5% | 0.35 | 44k |
| 35-59% | 0.23 | 11.2% | 0.24 | 269k |
| 60-84% | 0.01 | 10.9% | 0.27 | 929k |
| 85%+ | <0.01 | 10.2% | 0.24 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/snake-plant-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.12 | 13.9% | 4.3 | 134k |
| 21 | 0.12 | 13.4% | 4.3 | 328k |
| 22 | 0.16 | 12.9% | 4.3 | 446k |
| 23 | 0.27 | 12.4% | 4.5 | 28k |
| 24 | 0.08 | 11.7% | 4.4 | 303k |
| 25 | 0.16 | 10.9% | 4.3 | 251k |
| 27 | 0.12 | 9.8% | 4.3 | 280k |
| 28 | 0.09 | 9.2% | 4.2 | 344k |
| 29 | 0.08 | 8.7% | 4.2 | 331k |
| 30 | 0.07 | 8.2% | 4.2 | 328k |
| 31 | 0.08 | 8.0% | 4.3 | 421k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/snake-plant-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Block Potion](../potions/block-potion.md) | 52k | 1.6% |
| [Swift Potion](../potions/swift-potion.md) | 49k | 1.5% |
| [Skill Potion](../potions/skill-potion.md) | 48k | 1.5% |
| [Speed Potion](../potions/speed-potion.md) | 44k | 1.4% |
| [Weak Potion](../potions/weak-potion.md) | 43k | 1.4% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 38k | 1.2% |
| [Colorless Potion](../potions/colorless-potion.md) | 36k | 1.1% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 35k | 1.1% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Snake Plant twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/snake-plant-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +1.90 ±0.62 | (+0.200 ±0.400) | (+0.58 ±0.59) | 1,000 |
| [Cleave](../cards/cleave.md) | +1.50 ±0.60 | (+0.200 ±0.400) | (+0.42 ±0.57) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.49 ±0.65 | +0.400 ±0.399 | (+0.58 ±0.61) | 1,000 |
| [Clash](../cards/clash.md) | +1.25 ±0.68 | (+0.200 ±0.490) | (+0.14 ±0.66) | 1,000 |
| Hand of Greed | +1.22 ±0.62 | (-0.100 ±0.200) | (+0.53 ±0.59) | 1,000 |
| [Rampage](../cards/rampage.md) | +1.22 ±0.57 | (+0.100 ±0.200) | (+0.33 ±0.54) | 1,000 |
| Metamorphosis | +1.19 ±0.67 | (+0.300 ±0.346) | +0.85 ±0.66 | 1,000 |
| [Berserk](../cards/berserk.md) | +1.11 ±0.62 | (0.000 ±0.283) | +0.94 ±0.59 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/snake-plant-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -4.07 ±0.68 | (-0.200 ±0.283) | (-0.13 ±0.62) | 1,000 |
| [Reaper](../cards/reaper.md) | -3.50 ±0.61 | (+0.100 ±0.200) | +1.79 ±0.62 | 1,000 |
| Bandage Up | -3.21 ±0.61 | 0.000 ±0.000 | (-0.42 ±0.58) | 1,000 |
| Dark Shackles | -2.89 ±0.59 | (+0.200 ±0.283) | -2.04 ±0.56 | 1,000 |
| Panic Button | -2.80 ±0.61 | 0.000 ±0.000 | -1.62 ±0.55 | 1,000 |
| Apparition | -2.79 ±1.00 | (-0.100 ±0.529) | (-0.01 ±0.97) | 1,000 |
| [Corruption](../cards/corruption.md) | -2.50 ±0.60 | (-0.100 ±0.200) | (+0.38 ±0.57) | 1,000 |
| [Disarm](../cards/disarm.md) | -2.46 ±0.58 | 0.000 ±0.000 | -2.18 ±0.57 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.19 ±0.55 | (-0.100 ±0.200) | (+0.17 ±0.54) | 1,000 |
| [Bash](../cards/bash.md) | +0.77 ±0.58 | (-0.100 ±0.200) | (+0.07 ±0.57) | 1,000 |
| [Defend](../cards/defend.md) | (+0.34 ±0.57) | (-0.100 ±0.200) | (-0.25 ±0.56) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +4.54 ±0.23 | +0.206 ±0.085 | 6,391 |
| Decay | +3.90 ±0.12 | +0.507 ±0.067 | 27k |
| Writhe | +2.84 ±0.19 | +0.242 ±0.078 | 10k |
| Pain | +2.22 ±0.17 | +0.106 ±0.066 | 12k |
| Shame | +2.07 ±0.24 | (+0.066 ±0.093) | 6,239 |
| Curse of the Bell | +1.82 ±0.08 | +0.064 ±0.032 | 64k |
| Parasite | +1.05 ±0.24 | (+0.022 ±0.092) | 6,212 |
| Clumsy | +0.16 ±0.13 | (-0.014 ±0.043) | 20k |
| Necronomicurse | -0.78 ±0.09 | -0.052 ±0.043 | 45k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/snake-plant-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Magic Flower](../relics/magic-flower.md) | -1.78 ±0.06 | (-0.004 ±0.017) | 93k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.77 ±0.05 | -0.032 ±0.013 | 113k |
| [Enchiridion](../relics/enchiridion.md) | -1.77 ±0.07 | -0.042 ±0.029 | 77k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -1.75 ±0.07 | (-0.018 ±0.027) | 74k |
| [Dead Branch](../relics/dead-branch.md) | -1.63 ±0.05 | -0.012 ±0.011 | 108k |
| [Anchor](../relics/anchor.md) | -1.63 ±0.04 | -0.048 ±0.012 | 267k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.63 ±0.06 | -0.023 ±0.019 | 94k |
| [Gambling Chip](../relics/gambling-chip.md) | -1.51 ±0.06 | -0.026 ±0.017 | 96k |

</details>

**More HP lost with it**

![More HP lost with it](charts/snake-plant-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +2.53 ±0.21 | +0.178 ±0.083 | 8,678 |
| [Tiny House](../relics/tiny-house.md) | +2.14 ±0.09 | (+0.022 ±0.038) | 44k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.08 ±0.06 | +0.084 ±0.022 | 104k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.89 ±0.10 | (+0.017 ±0.034) | 37k |
| [Sacred Bark](../relics/sacred-bark.md) | +1.85 ±0.23 | (+0.022 ±0.105) | 6,969 |
| [Calling Bell](../relics/calling-bell.md) | +1.75 ±0.07 | +0.064 ±0.030 | 71k |
| [Runic Cube](../relics/runic-cube.md) | +1.32 ±0.04 | (-0.007 ±0.014) | 240k |
| [Black Star](../relics/black-star.md) | +1.20 ±0.22 | (-0.020 ±0.086) | 7,569 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/snake-plant-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -5.17 ±0.15 | -0.133 ±0.057 | 15k |
| [Regen Potion](../potions/regen-potion.md) | -4.91 ±0.07 | -0.068 ±0.025 | 64k |
| [Blood Potion](../potions/blood-potion.md) | -4.86 ±0.07 | -0.020 ±0.012 | 63k |
| [Block Potion](../potions/block-potion.md) | -2.65 ±0.05 | -0.074 ±0.017 | 132k |
| [Speed Potion](../potions/speed-potion.md) | -1.45 ±0.06 | (-0.014 ±0.023) | 82k |
| [Weak Potion](../potions/weak-potion.md) | -1.34 ±0.05 | -0.040 ±0.017 | 117k |
| [Skill Potion](../potions/skill-potion.md) | -1.20 ±0.05 | -0.077 ±0.016 | 170k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -1.14 ±0.05 | -0.064 ±0.017 | 131k |

</details>

**More HP lost with it**

![More HP lost with it](charts/snake-plant-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Cultist Potion](../potions/cultist-potion.md) | +0.53 ±0.07 | (-0.008 ±0.021) | 78k |
| [Power Potion](../potions/power-potion.md) | +0.46 ±0.05 | -0.060 ±0.017 | 168k |
| [Strength Potion](../potions/strength-potion.md) | +0.44 ±0.05 | -0.022 ±0.016 | 139k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.42 ±0.03 | -0.212 ±0.013 | 457k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.34 ±0.06 | (-0.011 ±0.017) | 106k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.17 ±0.11 | -0.110 ±0.045 | 29k |
| [Explosive Potion](../potions/explosive-potion.md) | +0.14 ±0.04 | +0.017 ±0.014 | 188k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.11 ±0.06 | (+0.003 ±0.020) | 92k |

</details>
