# Maw

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/maw.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 hallway fight. Ranked 46 of 68 overall, 7 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.05 per 100 fights** at equal HP (0.02 as actually fought, 357 deaths in 2.2M fights).
- **It takes 5.5% of max HP** on average, over 6.0 turns. The AI drinks 0.10 potions per fight (9% of fights use one or more).
- **HP going in:** under 35% HP it kills 3.35 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), [Reaper](../cards/reaper.md), Apotheosis.
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Sozu](../relics/sozu.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Liquid Bronze](../potions/liquid-bronze.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Perfected Strike](../cards/perfected-strike.md) +0.6, [Clash](../cards/clash.md) +0.6, [Whirlwind](../cards/whirlwind.md) +0.6.

## HP going in

![HP going in](charts/maw-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 3.35 | 5.4% | 0.16 | 5,992 |
| 35-59% | 0.22 | 6.1% | 0.12 | 29k |
| 60-84% | 0.03 | 4.8% | 0.15 | 174k |
| 85%+ | <0.01 | 5.6% | 0.09 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/maw-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 37 | 0.02 | 8.1% | 6.4 | 91k |
| 38 | 0.02 | 7.4% | 6.3 | 207k |
| 39 | 0.02 | 6.8% | 6.2 | 289k |
| 40 | 0 | 6.0% | 6.1 | 18k |
| 41 | 0.03 | 5.8% | 6.0 | 193k |
| 42 | 0.03 | 5.5% | 6.0 | 165k |
| 44 | 0.01 | 5.2% | 6.0 | 196k |
| 45 | 0.02 | 5.0% | 5.9 | 244k |
| 46 | 0.01 | 4.7% | 5.9 | 235k |
| 47 | 0.01 | 4.5% | 5.9 | 237k |
| 48 | <0.01 | 4.3% | 5.8 | 317k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/maw-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 15k | 0.7% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 14k | 0.6% |
| [Ancient Potion](../potions/ancient-potion.md) | 13k | 0.6% |
| [Speed Potion](../potions/speed-potion.md) | 13k | 0.6% |
| [Block Potion](../potions/block-potion.md) | 11k | 0.5% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 11k | 0.5% |
| [Colorless Potion](../potions/colorless-potion.md) | 9,574 | 0.4% |
| [Swift Potion](../potions/swift-potion.md) | 9,567 | 0.4% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Maw twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/maw-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Perfected Strike](../cards/perfected-strike.md) | +0.62 ±0.33 | 0.000 ±0.000 | (+0.10 ±0.37) | 1,000 |
| [Clash](../cards/clash.md) | +0.61 ±0.42 | 0.000 ±0.000 | (-0.17 ±0.44) | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | +0.58 ±0.32 | (0.000 ±0.283) | (+0.17 ±0.34) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.54 ±0.28 | 0.000 ±0.000 | (+0.11 ±0.31) | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +0.53 ±0.32 | 0.000 ±0.000 | (+0.23 ±0.32) | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +0.34 ±0.27 | (+0.100 ±0.200) | (+0.01 ±0.30) | 1,000 |
| [Twin Strike](../cards/twin-strike.md) | +0.34 ±0.33 | (+0.200 ±0.283) | (-0.12 ±0.35) | 1,000 |
| [Blood for Blood](../cards/blood-for-blood.md) | +0.27 ±0.27 | 0.000 ±0.000 | (+0.06 ±0.29) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/maw-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -2.87 ±0.26 | (+0.100 ±0.200) | (+0.12 ±0.28) | 1,000 |
| [Reaper](../cards/reaper.md) | -1.42 ±0.35 | 0.000 ±0.000 | +0.49 ±0.32 | 1,000 |
| Apotheosis | -1.39 ±0.35 | 0.000 ±0.000 | (-0.20 ±0.33) | 1,000 |
| [Corruption](../cards/corruption.md) | -1.31 ±0.37 | 0.000 ±0.000 | (-0.12 ±0.34) | 1,000 |
| Bandage Up | -1.17 ±0.31 | 0.000 ±0.000 | (+0.05 ±0.34) | 1,000 |
| J.A.X. | -0.83 ±0.32 | 0.000 ±0.000 | (-0.26 ±0.31) | 1,000 |
| [Barricade](../cards/barricade.md) | -0.78 ±0.30 | 0.000 ±0.000 | -0.68 ±0.33 | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | -0.68 ±0.29 | 0.000 ±0.000 | (0.00 ±0.30) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.29 ±0.28 | 0.000 ±0.000 | (+0.03 ±0.30) | 1,000 |
| [Bash](../cards/bash.md) | (+0.13 ±0.25) | (+0.100 ±0.200) | (+0.02 ±0.29) | 1,000 |
| [Defend](../cards/defend.md) | (+0.07 ±0.26) | 0.000 ±0.000 | (-0.06 ±0.30) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +1.62 ±0.14 | +0.151 ±0.036 | 7,421 |
| Regret | +1.27 ±0.10 | +0.044 ±0.026 | 11k |
| Pain | +1.06 ±0.10 | (+0.016 ±0.025) | 14k |
| Writhe | +0.92 ±0.09 | (+0.022 ±0.026) | 18k |
| Decay | +0.69 ±0.07 | (+0.017 ±0.020) | 29k |
| Curse of the Bell | +0.61 ±0.04 | (+0.007 ±0.010) | 91k |
| Shame | +0.51 ±0.10 | (-0.003 ±0.025) | 12k |
| Necronomicurse | +0.35 ±0.05 | (0.000 ±0.013) | 45k |
| Injury | +0.28 ±0.09 | (+0.007 ±0.022) | 13k |
| Doubt | +0.27 ±0.11 | (-0.008 ±0.025) | 11k |
| Parasite | +0.16 ±0.05 | +0.022 ±0.010 | 58k |
| Clumsy | (+0.04 ±0.07) | (+0.004 ±0.014) | 25k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/maw-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.72 ±0.02 | -0.007 ±0.003 | 526k |
| [Sozu](../relics/sozu.md) | -0.61 ±0.03 | (0.000 ±0.006) | 180k |
| [Pocketwatch](../relics/pocketwatch.md) | -0.43 ±0.03 | -0.005 ±0.005 | 149k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.40 ±0.03 | (-0.003 ±0.006) | 130k |
| [Pandora's Box](../relics/pandora-s-box.md) | -0.30 ±0.02 | (-0.001 ±0.004) | 402k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -0.30 ±0.03 | -0.007 ±0.006 | 129k |
| [Magic Flower](../relics/magic-flower.md) | -0.25 ±0.03 | -0.007 ±0.006 | 129k |
| [Horn Cleat](../relics/horn-cleat.md) | -0.25 ±0.02 | (-0.003 ±0.004) | 252k |

</details>

**More HP lost with it**

![More HP lost with it](charts/maw-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Black Star](../relics/black-star.md) | +0.78 ±0.08 | (+0.005 ±0.022) | 20k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.68 ±0.02 | +0.017 ±0.006 | 252k |
| [Calling Bell](../relics/calling-bell.md) | +0.60 ±0.04 | +0.011 ±0.009 | 103k |
| [Sacred Bark](../relics/sacred-bark.md) | +0.60 ±0.09 | (-0.014 ±0.026) | 15k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.56 ±0.06 | (-0.008 ±0.017) | 38k |
| [Tiny House](../relics/tiny-house.md) | +0.54 ±0.04 | (+0.003 ±0.011) | 80k |
| [Runic Cube](../relics/runic-cube.md) | +0.46 ±0.02 | (+0.003 ±0.004) | 399k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.45 ±0.03 | (+0.005 ±0.009) | 113k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/maw-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -0.39 ±0.04 | -0.011 ±0.009 | 58k |
| [Blood Potion](../potions/blood-potion.md) | -0.25 ±0.03 | (-0.005 ±0.005) | 88k |
| [Liquid Bronze](../potions/liquid-bronze.md) | -0.11 ±0.04 | (-0.003 ±0.009) | 64k |
| [Speed Potion](../potions/speed-potion.md) | -0.07 ±0.05 | (-0.005 ±0.012) | 49k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | -0.04 ±0.02 | -0.021 ±0.004 | 501k |

</details>

**More HP lost with it**

![More HP lost with it](charts/maw-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.86 ±0.11 | (-0.018 ±0.030) | 11k |
| [Smoke Bomb](../potions/smoke-bomb.md) | +0.79 ±0.12 | (-0.026 ±0.036) | 7,722 |
| [Snecko Oil](../potions/snecko-oil.md) | +0.46 ±0.05 | (-0.006 ±0.014) | 45k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.45 ±0.03 | -0.006 ±0.006 | 132k |
| [Skill Potion](../potions/skill-potion.md) | +0.41 ±0.03 | (-0.005 ±0.005) | 168k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.39 ±0.04 | (+0.005 ±0.007) | 71k |
| [Swift Potion](../potions/swift-potion.md) | +0.38 ±0.02 | -0.006 ±0.005 | 190k |
| [Attack Potion](../potions/attack-potion.md) | +0.34 ±0.03 | (-0.001 ±0.006) | 160k |

</details>
