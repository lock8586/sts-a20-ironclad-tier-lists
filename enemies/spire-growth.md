# Spire Growth

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/spire-growth.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 3 hallway fight. Ranked 34 of 68 overall, 3 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.09 per 100 fights** at equal HP (0.03 as actually fought, 639 deaths in 2.2M fights).
- **It takes 8.0% of max HP** on average, over 4.7 turns. The AI drinks 0.16 potions per fight (15% of fights use one or more).
- **HP going in:** under 35% HP it kills 7.22 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), [Reaper](../cards/reaper.md), [Corruption](../cards/corruption.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Clockwork Souvenir](../relics/clockwork-souvenir.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Ancient Potion](../potions/ancient-potion.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +1.2, [Perfected Strike](../cards/perfected-strike.md) +0.9, Forethought +0.9.

## HP going in

![HP going in](charts/spire-growth-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 7.22 | 7.6% | 0.30 | 5,667 |
| 35-59% | 0.57 | 9.1% | 0.22 | 29k |
| 60-84% | 0.02 | 7.6% | 0.24 | 171k |
| 85%+ | <0.01 | 8.0% | 0.16 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/spire-growth-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 37 | 0.03 | 11.3% | 4.8 | 90k |
| 38 | 0.03 | 10.3% | 4.8 | 206k |
| 39 | 0.04 | 9.7% | 4.7 | 289k |
| 40 | 0.02 | 8.6% | 4.7 | 18k |
| 41 | 0.05 | 8.3% | 4.7 | 193k |
| 42 | 0.05 | 7.9% | 4.7 | 165k |
| 44 | 0.03 | 7.5% | 4.7 | 196k |
| 45 | 0.03 | 7.2% | 4.7 | 244k |
| 46 | 0.03 | 6.9% | 4.6 | 234k |
| 47 | 0.02 | 6.6% | 4.7 | 237k |
| 48 | 0.01 | 6.3% | 4.6 | 317k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/spire-growth-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | 33k | 1.5% |
| [Swift Potion](../potions/swift-potion.md) | 21k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 19k | 0.9% |
| [Skill Potion](../potions/skill-potion.md) | 18k | 0.8% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 18k | 0.8% |
| [Regen Potion](../potions/regen-potion.md) | 17k | 0.8% |
| [Speed Potion](../potions/speed-potion.md) | 17k | 0.8% |
| [Colorless Potion](../potions/colorless-potion.md) | 16k | 0.7% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Spire Growth twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/spire-growth-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.18 ±0.56 | (+0.100 ±0.347) | (+0.51 ±0.52) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.92 ±0.49 | (+0.100 ±0.200) | +0.46 ±0.45 | 1,000 |
| Forethought | +0.90 ±0.70 | 0.000 ±0.000 | (+0.63 ±0.72) | 344 |
| [Twin Strike](../cards/twin-strike.md) | +0.78 ±0.41 | (-0.100 ±0.200) | +0.39 ±0.38 | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.74 ±0.42 | (+0.100 ±0.200) | (+0.35 ±0.41) | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +0.73 ±0.38 | 0.000 ±0.000 | +0.47 ±0.33 | 1,000 |
| [Cleave](../cards/cleave.md) | +0.71 ±0.46 | (0.000 ±0.283) | (+0.23 ±0.43) | 1,000 |
| Bite | +0.62 ±0.54 | (+0.100 ±0.200) | (+0.49 ±0.51) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/spire-growth-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -2.58 ±0.37 | (+0.100 ±0.200) | +0.46 ±0.34 | 1,000 |
| [Reaper](../cards/reaper.md) | -1.57 ±0.42 | 0.000 ±0.000 | (+0.32 ±0.37) | 1,000 |
| [Corruption](../cards/corruption.md) | -1.49 ±0.49 | 0.000 ±0.000 | (-0.32 ±0.43) | 1,000 |
| Apotheosis | -1.16 ±0.44 | 0.000 ±0.000 | (+0.07 ±0.37) | 1,000 |
| Bandage Up | -0.97 ±0.47 | (+0.100 ±0.200) | (+0.27 ±0.42) | 1,000 |
| [Offering](../cards/offering.md) | -0.85 ±0.40 | (+0.100 ±0.200) | -0.36 ±0.34 | 1,000 |
| [Feel No Pain](../cards/feel-no-pain.md) | -0.84 ±0.40 | 0.000 ±0.000 | (-0.31 ±0.35) | 1,000 |
| J.A.X. | -0.78 ±0.38 | 0.000 ±0.000 | (-0.20 ±0.36) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.57 ±0.39 | 0.000 ±0.000 | (+0.35 ±0.38) | 1,000 |
| [Bash](../cards/bash.md) | +0.56 ±0.38 | 0.000 ±0.000 | +0.53 ±0.36 | 1,000 |
| [Defend](../cards/defend.md) | +0.40 ±0.37 | 0.000 ±0.000 | (+0.33 ±0.36) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +2.69 ±0.16 | +0.195 ±0.058 | 7,330 |
| Regret | +1.50 ±0.12 | (+0.035 ±0.036) | 11k |
| Pain | +1.47 ±0.11 | +0.070 ±0.036 | 14k |
| Writhe | +1.42 ±0.10 | +0.119 ±0.039 | 17k |
| Decay | +1.09 ±0.08 | +0.055 ±0.026 | 29k |
| Shame | +1.06 ±0.12 | (+0.001 ±0.032) | 12k |
| Curse of the Bell | +0.91 ±0.04 | +0.016 ±0.014 | 91k |
| Doubt | +0.69 ±0.12 | (+0.021 ±0.035) | 11k |
| Injury | +0.58 ±0.11 | (-0.021 ±0.029) | 13k |
| Necronomicurse | +0.51 ±0.06 | (-0.001 ±0.017) | 46k |
| Parasite | +0.51 ±0.05 | +0.020 ±0.015 | 58k |
| Clumsy | +0.16 ±0.08 | (-0.001 ±0.020) | 25k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/spire-growth-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -1.22 ±0.02 | -0.010 ±0.004 | 525k |
| [Clockwork Souvenir](../relics/clockwork-souvenir.md) | -1.12 ±0.03 | -0.018 ±0.007 | 176k |
| [Pocketwatch](../relics/pocketwatch.md) | -0.77 ±0.03 | -0.011 ±0.007 | 149k |
| [Horn Cleat](../relics/horn-cleat.md) | -0.59 ±0.03 | -0.012 ±0.006 | 252k |
| [Orange Pellets](../relics/orange-pellets.md) | -0.57 ±0.09 | (+0.003 ±0.019) | 16k |
| [Sozu](../relics/sozu.md) | -0.48 ±0.03 | (+0.003 ±0.008) | 179k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.44 ±0.03 | (0.000 ±0.008) | 130k |
| [Magic Flower](../relics/magic-flower.md) | -0.40 ±0.03 | (+0.002 ±0.008) | 129k |

</details>

**More HP lost with it**

![More HP lost with it](charts/spire-growth-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.94 ±0.07 | (+0.002 ±0.023) | 38k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.93 ±0.03 | +0.025 ±0.007 | 250k |
| [Black Star](../relics/black-star.md) | +0.90 ±0.09 | (-0.002 ±0.029) | 20k |
| [Calling Bell](../relics/calling-bell.md) | +0.88 ±0.04 | +0.013 ±0.013 | 103k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +0.82 ±0.14 | +0.056 ±0.055 | 9,157 |
| [Sacred Bark](../relics/sacred-bark.md) | +0.81 ±0.11 | (-0.027 ±0.037) | 15k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.61 ±0.04 | (+0.010 ±0.012) | 113k |
| [Tiny House](../relics/tiny-house.md) | +0.58 ±0.05 | (-0.010 ±0.014) | 80k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/spire-growth-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | -1.09 ±0.05 | -0.033 ±0.015 | 56k |
| [Regen Potion](../potions/regen-potion.md) | -0.62 ±0.05 | -0.023 ±0.012 | 58k |
| [Blood Potion](../potions/blood-potion.md) | -0.59 ±0.04 | (-0.007 ±0.007) | 88k |
| [Block Potion](../potions/block-potion.md) | -0.16 ±0.03 | (-0.006 ±0.007) | 133k |

</details>

**More HP lost with it**

![More HP lost with it](charts/spire-growth-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +1.05 ±0.12 | (-0.034 ±0.038) | 11k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.45 ±0.06 | (-0.019 ±0.019) | 45k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.35 ±0.05 | (-0.005 ±0.015) | 58k |
| [Attack Potion](../potions/attack-potion.md) | +0.31 ±0.03 | (+0.002 ±0.007) | 160k |
| [Power Potion](../potions/power-potion.md) | +0.19 ±0.04 | -0.012 ±0.009 | 104k |
| [Fire Potion](../potions/fire-potion.md) | +0.19 ±0.03 | (+0.002 ±0.008) | 137k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.15 ±0.02 | -0.043 ±0.006 | 501k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.15 ±0.07 | (0.000 ±0.017) | 33k |

</details>
