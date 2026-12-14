# Snake Plant

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/snake-plant.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 40 of 68 overall, 8 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.06 per 100 fights** at equal HP (0.11 as actually fought, 3,511 deaths in 3.2M fights).
- **It takes 10.5% of max HP** on average, over 4.3 turns. The AI drinks 0.25 potions per fight (24% of fights use one or more).
- **HP going in:** under 35% HP it kills 6.44 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** [Disarm](../cards/disarm.md), Bite, [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Pocketwatch](../relics/pocketwatch.md), [Enchiridion](../relics/enchiridion.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Clash](../cards/clash.md) +1.4, Dramatic Entrance +1.3, Metamorphosis +0.8.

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

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/snake-plant-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.42 ±0.10 | +0.067 ±0.041 | 37k |
| Dramatic Entrance | +1.28 ±0.06 | +0.037 ±0.020 | 100k |
| Metamorphosis | +0.77 ±0.23 | (+0.038 ±0.099) | 6,294 |
| [Pummel](../cards/pummel.md) | +0.71 ±0.04 | +0.020 ±0.014 | 236k |
| [Perfected Strike](../cards/perfected-strike.md) | +0.71 ±0.07 | +0.045 ±0.030 | 65k |
| [Thunderclap](../cards/thunderclap.md) | +0.70 ±0.05 | +0.062 ±0.019 | 154k |
| [Strike](../cards/strike.md) | +0.69 ±0.02 | -0.012 ±0.008 | 2.5M |
| Finesse | +0.69 ±0.12 | (+0.033 ±0.047) | 26k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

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

**Less HP lost with it**

![Less HP lost with it](charts/snake-plant-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Disarm](../cards/disarm.md) | -1.80 ±0.02 | -0.045 ±0.008 | 803k |
| Bite | -1.78 ±0.11 | +0.090 ±0.034 | 28k |
| [Feed](../cards/feed.md) | -1.55 ±0.02 | -0.021 ±0.007 | 1.0M |
| Apparition | -1.50 ±0.09 | +0.197 ±0.027 | 42k |
| Bandage Up | -1.40 ±0.07 | (-0.009 ±0.024) | 71k |
| Dark Shackles | -1.26 ±0.06 | (-0.014 ±0.019) | 112k |
| [Reaper](../cards/reaper.md) | -1.08 ±0.02 | +0.027 ±0.007 | 861k |
| [Battle Trance](../cards/battle-trance.md) | -1.05 ±0.02 | -0.031 ±0.007 | 1.2M |

</details>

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
