# Centurion and Healer

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/centurion-and-healer.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 50 of 68 overall, 12 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.03 per 100 fights** at equal HP (0.05 as actually fought, 1,664 deaths in 3.2M fights).
- **It takes 8.0% of max HP** on average, over 6.2 turns. The AI drinks 0.14 potions per fight (13% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.89 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Bandage Up, [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Bird-Faced Urn](../relics/bird-faced-urn.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Necronomicon](../relics/necronomicon.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +1.5, [Perfected Strike](../cards/perfected-strike.md) +1.2, [Clash](../cards/clash.md) +1.0.

## HP going in

![HP going in](charts/centurion-and-healer-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.89 | 7.0% | 0.20 | 48k |
| 35-59% | 0.07 | 8.2% | 0.14 | 286k |
| 60-84% | <0.01 | 8.0% | 0.17 | 955k |
| 85%+ | <0.01 | 8.1% | 0.12 | 1.9M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/centurion-and-healer-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.06 | 10.4% | 6.2 | 133k |
| 21 | 0.06 | 10.1% | 6.2 | 326k |
| 22 | 0.08 | 9.7% | 6.2 | 447k |
| 23 | 0.09 | 9.4% | 6.5 | 28k |
| 24 | 0.04 | 8.9% | 6.3 | 303k |
| 25 | 0.09 | 8.4% | 6.3 | 254k |
| 27 | 0.06 | 7.5% | 6.2 | 280k |
| 28 | 0.04 | 7.1% | 6.2 | 343k |
| 29 | 0.03 | 6.8% | 6.1 | 330k |
| 30 | 0.03 | 6.5% | 6.2 | 328k |
| 31 | 0.04 | 6.4% | 6.1 | 421k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/centurion-and-healer-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 29k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 29k | 0.9% |
| [Speed Potion](../potions/speed-potion.md) | 28k | 0.9% |
| [Skill Potion](../potions/skill-potion.md) | 27k | 0.8% |
| [Swift Potion](../potions/swift-potion.md) | 23k | 0.7% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 22k | 0.7% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 21k | 0.7% |
| [Colorless Potion](../potions/colorless-potion.md) | 21k | 0.7% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Centurion and Healer twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/centurion-and-healer-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +1.53 ±0.53 | (+0.100 ±0.200) | (+0.16 ±0.55) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.18 ±0.54 | (+0.200 ±0.283) | (+0.23 ±0.57) | 1,000 |
| [Clash](../cards/clash.md) | +0.96 ±0.57 | (+0.100 ±0.200) | (-0.20 ±0.58) | 1,000 |
| Hand of Greed | +0.88 ±0.50 | (-0.100 ±0.347) | (+0.14 ±0.48) | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +0.86 ±0.48 | (-0.200 ±0.283) | (-0.05 ±0.49) | 1,000 |
| [Brutality](../cards/brutality.md) | +0.85 ±0.49 | (+0.100 ±0.200) | +0.88 ±0.51 | 1,000 |
| [Fire Breathing](../cards/fire-breathing.md) | +0.82 ±0.49 | 0.000 ±0.000 | +0.63 ±0.51 | 1,000 |
| [Cleave](../cards/cleave.md) | +0.80 ±0.52 | (+0.100 ±0.200) | (-0.39 ±0.55) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/centurion-and-healer-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -6.69 ±0.69 | (+0.100 ±0.200) | -1.86 ±0.58 | 1,000 |
| Bandage Up | -3.11 ±0.51 | 0.000 ±0.000 | (-0.31 ±0.48) | 1,000 |
| [Feed](../cards/feed.md) | -3.06 ±0.46 | 0.000 ±0.000 | (-0.23 ±0.49) | 1,000 |
| Apotheosis | -2.71 ±0.57 | (-0.200 ±0.283) | +1.43 ±0.59 | 1,000 |
| J.A.X. | -2.68 ±0.57 | (-0.100 ±0.200) | (-0.27 ±0.58) | 1,000 |
| [Corruption](../cards/corruption.md) | -1.70 ±0.52 | (+0.100 ±0.200) | +1.30 ±0.53 | 1,000 |
| Apparition | -1.60 ±0.84 | (+0.300 ±0.447) | +1.35 ±0.84 | 1,000 |
| Master of Strategy | -1.60 ±0.47 | (-0.100 ±0.200) | +0.54 ±0.52 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.59 ±0.44 | 0.000 ±0.000 | -0.51 ±0.48 | 1,000 |
| [Bash](../cards/bash.md) | (+0.23 ±0.45) | 0.000 ±0.000 | -0.54 ±0.49 | 1,000 |
| [Defend](../cards/defend.md) | (+0.07 ±0.46) | (-0.100 ±0.200) | -0.55 ±0.49 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +4.63 ±0.23 | +0.144 ±0.061 | 6,373 |
| Decay | +3.20 ±0.13 | +0.207 ±0.046 | 27k |
| Writhe | +2.00 ±0.19 | +0.081 ±0.053 | 10k |
| Pain | +1.74 ±0.17 | +0.072 ±0.044 | 13k |
| Curse of the Bell | +1.60 ±0.08 | +0.053 ±0.022 | 64k |
| Shame | +1.49 ±0.24 | (+0.027 ±0.064) | 6,343 |
| Doubt | +1.18 ±0.27 | (+0.003 ±0.076) | 5,025 |
| Parasite | +0.96 ±0.24 | (+0.031 ±0.063) | 6,249 |
| Clumsy | +0.25 ±0.13 | (+0.009 ±0.031) | 20k |
| Necronomicurse | -1.89 ±0.10 | -0.051 ±0.029 | 45k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/centurion-and-healer-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.82 ±0.06 | (+0.001 ±0.014) | 93k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -1.69 ±0.07 | (-0.019 ±0.020) | 74k |
| [Necronomicon](../relics/necronomicon.md) | -1.43 ±0.10 | -0.039 ±0.027 | 46k |
| [Magic Flower](../relics/magic-flower.md) | -1.42 ±0.06 | (-0.011 ±0.012) | 93k |
| [Brimstone](../relics/brimstone.md) | -1.31 ±0.09 | (+0.006 ±0.024) | 46k |
| [Enchiridion](../relics/enchiridion.md) | -1.26 ±0.07 | -0.023 ±0.019 | 77k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.17 ±0.06 | -0.023 ±0.012 | 94k |
| [Velvet Choker](../relics/velvet-choker.md) | -1.14 ±0.07 | (-0.019 ±0.019) | 75k |

</details>

**More HP lost with it**

![More HP lost with it](charts/centurion-and-healer-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Tiny House](../relics/tiny-house.md) | +2.08 ±0.09 | +0.035 ±0.027 | 44k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +1.93 ±0.06 | +0.050 ±0.016 | 105k |
| [Sacred Bark](../relics/sacred-bark.md) | +1.66 ±0.23 | (+0.014 ±0.070) | 6,914 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.55 ±0.10 | (+0.014 ±0.024) | 37k |
| [Calling Bell](../relics/calling-bell.md) | +1.54 ±0.07 | +0.049 ±0.021 | 71k |
| [Black Star](../relics/black-star.md) | +1.33 ±0.22 | (+0.011 ±0.054) | 7,496 |
| [Runic Cube](../relics/runic-cube.md) | +1.19 ±0.04 | (+0.008 ±0.010) | 241k |
| [Empty Cage](../relics/empty-cage.md) | +1.05 ±0.07 | (+0.010 ±0.020) | 70k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/centurion-and-healer-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.57 ±0.07 | -0.048 ±0.019 | 63k |
| [Blood Potion](../potions/blood-potion.md) | -3.45 ±0.06 | -0.012 ±0.009 | 61k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -1.30 ±0.15 | -0.061 ±0.039 | 15k |
| [Block Potion](../potions/block-potion.md) | -1.04 ±0.05 | -0.032 ±0.012 | 129k |
| [Speed Potion](../potions/speed-potion.md) | -0.70 ±0.06 | -0.024 ±0.016 | 81k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.23 ±0.07 | (-0.009 ±0.017) | 61k |
| [Skill Potion](../potions/skill-potion.md) | -0.22 ±0.04 | -0.042 ±0.011 | 167k |
| [Duplication Potion](../potions/duplication-potion.md) | -0.22 ±0.05 | -0.023 ±0.013 | 110k |

</details>

**More HP lost with it**

![More HP lost with it](charts/centurion-and-healer-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.75 ±0.05 | -0.027 ±0.012 | 167k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.50 ±0.07 | (-0.004 ±0.015) | 78k |
| [Strength Potion](../potions/strength-potion.md) | +0.40 ±0.05 | (-0.006 ±0.011) | 138k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.40 ±0.11 | -0.051 ±0.033 | 29k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.36 ±0.06 | (+0.010 ±0.015) | 89k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.28 ±0.06 | (+0.011 ±0.012) | 105k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.26 ±0.06 | -0.034 ±0.015 | 75k |
| [Attack Potion](../potions/attack-potion.md) | +0.25 ±0.04 | -0.030 ±0.009 | 237k |

</details>
