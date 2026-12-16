# 3 Darklings

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-darklings.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 3 hallway fight. Ranked 41 of 68 overall, 4 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.06 per 100 fights** at equal HP (0.01 as actually fought, 654 deaths in 5.0M fights).
- **It takes 11.1% of max HP** on average, over 4.9 turns. The AI drinks 0.16 potions per fight (15% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.89 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), Bandage Up.
- **Goes with less HP lost (relics):** [Mutagenic Strength](../relics/mutagenic-strength.md), [Dead Branch](../relics/dead-branch.md), [Bag of Preparation](../relics/bag-of-preparation.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +1.0, [Clash](../cards/clash.md) +0.8, [Sword Boomerang](../cards/sword-boomerang.md) +0.7.

## HP going in

![HP going in](charts/3-darklings-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.89 | 7.5% | 0.25 | 6,217 |
| 35-59% | 0.32 | 9.4% | 0.17 | 32k |
| 60-84% | 0.03 | 10.7% | 0.19 | 314k |
| 85%+ | <0.01 | 11.1% | 0.16 | 4.7M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-darklings-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 35 | 0.01 | 12.9% | 5.0 | 1.6M |
| 36 | 0.01 | 12.7% | 5.0 | 615k |
| 37 | 0.01 | 11.9% | 4.9 | 527k |
| 38 | 0.01 | 11.2% | 4.9 | 422k |
| 39 | 0.02 | 10.7% | 4.9 | 335k |
| 40 | 0.02 | 9.9% | 4.9 | 17k |
| 41 | 0.03 | 9.6% | 4.8 | 177k |
| 42 | 0.03 | 9.2% | 4.8 | 150k |
| 44 | 0.01 | 8.7% | 4.8 | 180k |
| 45 | 0.02 | 8.4% | 4.8 | 229k |
| 46 | 0.02 | 8.2% | 4.8 | 225k |
| 47 | 0.01 | 7.8% | 4.8 | 231k |
| 48 | 0.01 | 7.5% | 4.7 | 315k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-darklings-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Block Potion](../potions/block-potion.md) | 46k | 0.9% |
| [Swift Potion](../potions/swift-potion.md) | 43k | 0.9% |
| [Skill Potion](../potions/skill-potion.md) | 42k | 0.8% |
| [Speed Potion](../potions/speed-potion.md) | 42k | 0.8% |
| [Regen Potion](../potions/regen-potion.md) | 39k | 0.8% |
| [Colorless Potion](../potions/colorless-potion.md) | 37k | 0.7% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 36k | 0.7% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 35k | 0.7% |

</details>

## Cards: tested in this fight

Real decks from the published games fought 3 Darklings twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/3-darklings-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +1.03 ±0.49 | (+0.100 ±0.200) | +0.60 ±0.51 | 1,000 |
| [Clash](../cards/clash.md) | +0.81 ±0.52 | 0.000 ±0.000 | (+0.40 ±0.52) | 1,000 |
| [Sword Boomerang](../cards/sword-boomerang.md) | +0.73 ±0.40 | 0.000 ±0.000 | (+0.19 ±0.44) | 1,000 |
| [Rampage](../cards/rampage.md) | +0.72 ±0.49 | 0.000 ±0.000 | (+0.29 ±0.48) | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +0.71 ±0.45 | 0.000 ±0.000 | +0.59 ±0.44 | 1,000 |
| [Combust](../cards/combust.md) | +0.63 ±0.48 | (+0.100 ±0.200) | (+0.27 ±0.48) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.58 ±0.50 | 0.000 ±0.000 | (+0.18 ±0.49) | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +0.53 ±0.44 | (-0.100 ±0.200) | (+0.24 ±0.44) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/3-darklings-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -3.86 ±0.51 | 0.000 ±0.000 | -2.63 ±0.45 | 1,000 |
| [Feed](../cards/feed.md) | -3.09 ±0.40 | 0.000 ±0.000 | +0.44 ±0.41 | 1,000 |
| Bandage Up | -2.24 ±0.53 | 0.000 ±0.000 | -0.52 ±0.50 | 1,000 |
| [Corruption](../cards/corruption.md) | -1.70 ±0.46 | 0.000 ±0.000 | -1.24 ±0.48 | 1,000 |
| Apparition | -1.29 ±0.81 | (-0.100 ±0.347) | (-0.56 ±0.86) | 1,000 |
| Apotheosis | -1.28 ±0.44 | 0.000 ±0.000 | -0.53 ±0.46 | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -1.18 ±0.50 | 0.000 ±0.000 | -0.73 ±0.48 | 1,000 |
| Master of Strategy | -0.89 ±0.45 | 0.000 ±0.000 | -0.53 ±0.45 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bash](../cards/bash.md) | (+0.32 ±0.48) | (-0.100 ±0.200) | (+0.18 ±0.48) | 1,000 |
| [Defend](../cards/defend.md) | (+0.26 ±0.44) | 0.000 ±0.000 | (+0.06 ±0.43) | 1,000 |
| [Strike](../cards/strike.md) | (+0.10 ±0.41) | 0.000 ±0.000 | (-0.17 ±0.41) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +2.05 ±0.18 | +0.134 ±0.046 | 8,385 |
| Regret | +1.56 ±0.12 | (+0.011 ±0.024) | 15k |
| Writhe | +1.38 ±0.09 | +0.025 ±0.021 | 29k |
| Decay | +1.13 ±0.07 | +0.039 ±0.014 | 54k |
| Curse of the Bell | +0.97 ±0.03 | +0.012 ±0.006 | 214k |
| Pain | +0.91 ±0.10 | (+0.016 ±0.019) | 22k |
| Shame | +0.76 ±0.11 | (-0.002 ±0.021) | 19k |
| Doubt | +0.50 ±0.12 | +0.031 ±0.022 | 14k |
| Injury | +0.32 ±0.11 | (-0.013 ±0.020) | 18k |
| Parasite | +0.29 ±0.06 | (-0.004 ±0.011) | 61k |
| Clumsy | +0.24 ±0.07 | (+0.008 ±0.012) | 43k |
| Necronomicurse | -0.08 ±0.04 | (-0.001 ±0.008) | 106k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/3-darklings-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Mutagenic Strength](../relics/mutagenic-strength.md) | -1.29 ±0.16 | (-0.007 ±0.020) | 6,455 |
| [Dead Branch](../relics/dead-branch.md) | -0.59 ±0.03 | -0.004 ±0.003 | 259k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -0.54 ±0.02 | -0.005 ±0.002 | 852k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.54 ±0.03 | (+0.002 ±0.004) | 248k |
| [Horn Cleat](../relics/horn-cleat.md) | -0.51 ±0.02 | -0.006 ±0.003 | 519k |
| [Gambling Chip](../relics/gambling-chip.md) | -0.49 ±0.03 | -0.004 ±0.004 | 257k |
| [Brimstone](../relics/brimstone.md) | -0.48 ±0.05 | (0.000 ±0.008) | 81k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.48 ±0.02 | -0.003 ±0.002 | 1.0M |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-darklings-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.84 ±0.02 | +0.015 ±0.004 | 464k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.78 ±0.05 | (+0.006 ±0.010) | 82k |
| [Calling Bell](../relics/calling-bell.md) | +0.74 ±0.03 | +0.015 ±0.006 | 201k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +0.71 ±0.10 | +0.044 ±0.023 | 21k |
| [Black Star](../relics/black-star.md) | +0.68 ±0.08 | (0.000 ±0.014) | 37k |
| [Tiny House](../relics/tiny-house.md) | +0.67 ±0.04 | (+0.001 ±0.007) | 152k |
| [Sacred Bark](../relics/sacred-bark.md) | +0.67 ±0.09 | (+0.013 ±0.017) | 28k |
| [Cauldron](../relics/cauldron.md) | +0.61 ±0.21 | (+0.002 ±0.048) | 5,698 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/3-darklings-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -1.11 ±0.04 | (-0.003 ±0.006) | 123k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -1.08 ±0.08 | (-0.011 ±0.013) | 27k |
| [Blood Potion](../potions/blood-potion.md) | -0.99 ±0.03 | (-0.001 ±0.004) | 159k |
| [Block Potion](../potions/block-potion.md) | -0.42 ±0.03 | -0.005 ±0.004 | 274k |
| [Speed Potion](../potions/speed-potion.md) | -0.25 ±0.04 | (+0.004 ±0.006) | 124k |
| [Swift Potion](../potions/swift-potion.md) | -0.25 ±0.02 | -0.006 ±0.003 | 391k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -0.24 ±0.02 | -0.007 ±0.003 | 379k |
| [Skill Potion](../potions/skill-potion.md) | -0.20 ±0.02 | -0.006 ±0.003 | 341k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-darklings-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.67 ±0.09 | (-0.011 ±0.018) | 24k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.37 ±0.04 | +0.007 ±0.006 | 127k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.37 ±0.05 | (+0.001 ±0.009) | 66k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.31 ±0.04 | (-0.005 ±0.005) | 146k |
| [Strength Potion](../potions/strength-potion.md) | +0.29 ±0.04 | (-0.001 ±0.005) | 157k |
| [Elixir](../potions/elixir.md) | +0.24 ±0.03 | -0.005 ±0.004 | 298k |
| [Power Potion](../potions/power-potion.md) | +0.22 ±0.03 | -0.006 ±0.005 | 204k |
| [Fear Potion](../potions/fear-potion.md) | +0.15 ±0.03 | (-0.001 ±0.005) | 197k |

</details>
