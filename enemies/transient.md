# Transient

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/transient.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 3 hallway fight. Ranked 24 of 68 overall, 1 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.19 per 100 fights** at equal HP (0.06 as actually fought, 1,362 deaths in 2.2M fights).
- **It takes 8.8% of max HP** on average, over 6.0 turns. The AI drinks 0.19 potions per fight (17% of fights use one or more).
- **HP going in:** under 35% HP it kills 9.26 per 100; at 85%+ it kills 0.01.
- **Cards that help most here (tested):** [Corruption](../cards/corruption.md), Apparition, Apotheosis.
- **Goes with less HP lost (relics):** [Brimstone](../relics/brimstone.md), [Fossilized Helix](../relics/fossilized-helix.md), [Dead Branch](../relics/dead-branch.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +1.1, Panacea +0.8, [Disarm](../cards/disarm.md) +0.7.

## HP going in

![HP going in](charts/transient-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 9.26 | 8.9% | 0.33 | 5,444 |
| 35-59% | 1.30 | 10.2% | 0.26 | 27k |
| 60-84% | 0.16 | 8.8% | 0.27 | 168k |
| 85%+ | 0.01 | 8.8% | 0.18 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/transient-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 37 | 0.11 | 11.9% | 6.0 | 90k |
| 38 | 0.09 | 11.3% | 6.0 | 207k |
| 39 | 0.07 | 10.8% | 6.0 | 288k |
| 40 | 0.06 | 9.5% | 6.0 | 18k |
| 41 | 0.10 | 9.3% | 6.0 | 193k |
| 42 | 0.08 | 8.9% | 6.0 | 165k |
| 44 | 0.06 | 8.4% | 6.0 | 197k |
| 45 | 0.06 | 8.0% | 6.0 | 246k |
| 46 | 0.04 | 7.7% | 6.0 | 235k |
| 47 | 0.04 | 7.5% | 6.0 | 237k |
| 48 | 0.03 | 7.1% | 6.0 | 316k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/transient-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Fire Potion](../potions/fire-potion.md) | 29k | 1.3% |
| [Attack Potion](../potions/attack-potion.md) | 27k | 1.2% |
| [Swift Potion](../potions/swift-potion.md) | 23k | 1.0% |
| [Skill Potion](../potions/skill-potion.md) | 20k | 0.9% |
| [Explosive Potion](../potions/explosive-potion.md) | 19k | 0.9% |
| [Colorless Potion](../potions/colorless-potion.md) | 19k | 0.9% |
| [Fear Potion](../potions/fear-potion.md) | 19k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 18k | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Transient twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/transient-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.08 ±0.62 | (+0.200 ±0.400) | (+0.39 ±0.60) | 1,000 |
| Panacea | +0.76 ±0.71 | (+0.100 ±0.447) | +0.85 ±0.65 | 1,000 |
| [Disarm](../cards/disarm.md) | +0.69 ±0.54 | (-0.100 ±0.200) | +0.83 ±0.53 | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.66 ±0.63 | (+0.100 ±0.347) | (+0.16 ±0.59) | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | +0.62 ±0.52 | (+0.300 ±0.346) | (+0.20 ±0.51) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.56 ±0.54 | (+0.200 ±0.400) | (+0.05 ±0.54) | 1,000 |
| [Twin Strike](../cards/twin-strike.md) | +0.52 ±0.52 | (+0.100 ±0.200) | (+0.09 ±0.50) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/transient-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Corruption](../cards/corruption.md) | -3.21 ±0.73 | (-0.300 ±0.346) | -2.33 ±0.68 | 1,000 |
| Apparition | -1.88 ±0.72 | (-0.100 ±0.200) | -1.09 ±0.69 | 1,000 |
| Apotheosis | -1.88 ±0.66 | (-0.200 ±0.283) | -0.77 ±0.60 | 1,000 |
| [Reaper](../cards/reaper.md) | -1.70 ±0.56 | 0.000 ±0.000 | (+0.16 ±0.53) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | -1.31 ±0.56 | 0.000 ±0.000 | -0.73 ±0.54 | 1,000 |
| Bandage Up | -1.15 ±0.57 | (+0.100 ±0.200) | (+0.07 ±0.53) | 1,000 |
| J.A.X. | -1.02 ±0.53 | (+0.100 ±0.200) | (-0.49 ±0.49) | 1,000 |
| Violence | -0.93 ±0.49 | 0.000 ±0.000 | -0.48 ±0.47 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | (+0.43 ±0.56) | (-0.200 ±0.283) | (+0.19 ±0.55) | 1,000 |
| [Defend](../cards/defend.md) | (+0.31 ±0.56) | (-0.200 ±0.283) | (+0.22 ±0.55) | 1,000 |
| [Bash](../cards/bash.md) | (-0.01 ±0.50) | (-0.100 ±0.200) | (-0.14 ±0.48) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +5.69 ±0.19 | +0.742 ±0.079 | 7,235 |
| Regret | +1.55 ±0.14 | +0.055 ±0.052 | 11k |
| Writhe | +1.52 ±0.12 | +0.097 ±0.049 | 18k |
| Pain | +1.26 ±0.13 | (+0.004 ±0.045) | 13k |
| Decay | +1.18 ±0.09 | +0.118 ±0.037 | 29k |
| Parasite | +1.04 ±0.06 | +0.023 ±0.021 | 58k |
| Curse of the Bell | +0.97 ±0.05 | +0.085 ±0.020 | 91k |
| Doubt | +0.73 ±0.14 | (-0.024 ±0.046) | 11k |
| Shame | +0.60 ±0.14 | (+0.020 ±0.049) | 12k |
| Injury | +0.49 ±0.13 | (+0.036 ±0.045) | 13k |
| Clumsy | +0.12 ±0.09 | (-0.010 ±0.030) | 25k |
| Necronomicurse | -0.60 ±0.07 | (-0.018 ±0.026) | 46k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/transient-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Brimstone](../relics/brimstone.md) | -1.57 ±0.08 | -0.040 ±0.025 | 34k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.14 ±0.04 | -0.016 ±0.012 | 129k |
| [Dead Branch](../relics/dead-branch.md) | -1.10 ±0.04 | -0.016 ±0.010 | 128k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.82 ±0.02 | -0.022 ±0.006 | 524k |
| [Snecko Eye](../relics/snecko-eye.md) | -0.77 ±0.03 | (-0.007 ±0.009) | 268k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -0.75 ±0.02 | -0.013 ±0.007 | 423k |
| [Mummified Hand](../relics/mummified-hand.md) | -0.69 ±0.03 | -0.021 ±0.009 | 244k |
| [Coffee Dripper](../relics/coffee-dripper.md) | -0.69 ±0.02 | -0.037 ±0.008 | 474k |

</details>

**More HP lost with it**

![More HP lost with it](charts/transient-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +1.66 ±0.03 | +0.090 ±0.011 | 252k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +1.25 ±0.16 | +0.119 ±0.076 | 9,204 |
| [Velvet Choker](../relics/velvet-choker.md) | +1.22 ±0.06 | +0.030 ±0.023 | 68k |
| [Sacred Bark](../relics/sacred-bark.md) | +0.95 ±0.13 | (-0.007 ±0.051) | 15k |
| [Calling Bell](../relics/calling-bell.md) | +0.95 ±0.05 | +0.082 ±0.018 | 103k |
| [Tiny House](../relics/tiny-house.md) | +0.81 ±0.05 | (+0.001 ±0.020) | 80k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.79 ±0.08 | (+0.024 ±0.031) | 38k |
| [Regal Pillow](../relics/regal-pillow.md) | +0.58 ±0.04 | +0.023 ±0.015 | 165k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/transient-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.55 ±0.17 | -0.084 ±0.064 | 7,734 |
| [Regen Potion](../potions/regen-potion.md) | -1.01 ±0.06 | (-0.014 ±0.018) | 58k |
| [Blood Potion](../potions/blood-potion.md) | -0.95 ±0.05 | (-0.011 ±0.011) | 88k |
| [Fire Potion](../potions/fire-potion.md) | -0.93 ±0.04 | -0.029 ±0.012 | 140k |
| [Attack Potion](../potions/attack-potion.md) | -0.66 ±0.04 | -0.023 ±0.011 | 162k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -0.51 ±0.03 | -0.032 ±0.010 | 194k |
| [Colorless Potion](../potions/colorless-potion.md) | -0.50 ±0.04 | (-0.009 ±0.013) | 108k |
| [Swift Potion](../potions/swift-potion.md) | -0.47 ±0.03 | -0.024 ±0.010 | 191k |

</details>

**More HP lost with it**

![More HP lost with it](charts/transient-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.92 ±0.15 | (-0.057 ±0.061) | 11k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.48 ±0.07 | (+0.014 ±0.023) | 53k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.38 ±0.06 | +0.019 ±0.019 | 64k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.26 ±0.02 | -0.084 ±0.008 | 502k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.21 ±0.06 | (-0.003 ±0.021) | 52k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.20 ±0.08 | (-0.013 ±0.026) | 33k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.12 ±0.07 | -0.040 ±0.026 | 45k |
| [Strength Potion](../potions/strength-potion.md) | +0.11 ±0.06 | (-0.009 ±0.019) | 70k |

</details>
