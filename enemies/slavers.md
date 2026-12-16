# Slavers

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/slavers.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 2 elite. Ranked 10 of 68 overall, 1 of 3 among Act 2 elites.

## The short answer

- **It kills 0.58 per 100 fights** at equal HP (0.52 as actually fought, 17k deaths in 3.2M fights).
- **It takes 20.6% of max HP** on average, over 4.7 turns. The AI drinks 0.85 potions per fight (65% of fights use one or more).
- **HP going in:** under 35% HP it kills 16.81 per 100; at 85%+ it kills 0.23.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), [Offering](../cards/offering.md), J.A.X..
- **Goes with less HP lost (relics):** [Dead Branch](../relics/dead-branch.md), [Preserved Insect](../relics/preserved-insect.md), [Necronomicon](../relics/necronomicon.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Distilled Chaos](../potions/distilled-chaos.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Rampage](../cards/rampage.md) +2.8, [Searing Blow](../cards/searing-blow.md) +2.3, [Clash](../cards/clash.md) +1.5.

## HP going in

![HP going in](charts/slavers-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 16.81 | 13.6% | 0.98 | 14k |
| 35-59% | 2.74 | 18.0% | 0.88 | 153k |
| 60-84% | 0.62 | 20.1% | 0.87 | 816k |
| 85%+ | 0.23 | 21.1% | 0.83 | 2.2M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/slavers-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 23 | 0.79 | 22.6% | 4.7 | 530k |
| 24 | 0.85 | 24.4% | 4.8 | 441k |
| 25 | 0.55 | 21.2% | 4.7 | 426k |
| 27 | 0.47 | 20.1% | 4.7 | 421k |
| 28 | 0.40 | 19.6% | 4.7 | 296k |
| 29 | 0.37 | 19.0% | 4.7 | 333k |
| 30 | 0.29 | 18.6% | 4.7 | 343k |
| 31 | 0.22 | 17.9% | 4.7 | 420k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/slavers-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Attack Potion](../potions/attack-potion.md) | 242k | 7.5% |
| [Fire Potion](../potions/fire-potion.md) | 162k | 5.0% |
| [Distilled Chaos](../potions/distilled-chaos.md) | 156k | 4.9% |
| [Power Potion](../potions/power-potion.md) | 150k | 4.7% |
| [Skill Potion](../potions/skill-potion.md) | 144k | 4.5% |
| [Swift Potion](../potions/swift-potion.md) | 139k | 4.3% |
| [Colorless Potion](../potions/colorless-potion.md) | 132k | 4.1% |
| [Energy Potion](../potions/energy-potion.md) | 120k | 3.7% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Slavers twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/slavers-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Rampage](../cards/rampage.md) | +2.82 ±1.12 | (+0.500 ±0.774) | +1.36 ±1.16 | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +2.28 ±1.18 | (-0.200 ±0.749) | (+0.98 ±1.21) | 1,000 |
| [Clash](../cards/clash.md) | +1.49 ±1.09 | (+0.300 ±0.775) | (+0.02 ±1.12) | 1,000 |
| [Wild Strike](../cards/wild-strike.md) | +1.34 ±1.07 | (-0.200 ±0.633) | (+1.09 ±1.11) | 1,000 |
| Bite | +1.26 ±1.25 | (+0.100 ±0.825) | (+0.28 ±1.33) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/slavers-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -8.81 ±1.07 | (-0.200 ±0.490) | -3.18 ±1.06 | 1,000 |
| [Offering](../cards/offering.md) | -6.30 ±1.07 | (-0.500 ±0.528) | -2.67 ±1.15 | 1,000 |
| J.A.X. | -6.05 ±1.23 | (-0.400 ±0.800) | (-0.34 ±1.27) | 1,000 |
| Apotheosis | -5.49 ±1.24 | -1.100 ±0.718 | (+1.18 ±1.24) | 1,000 |
| Master of Strategy | -5.36 ±1.16 | -1.200 ±0.689 | (-1.17 ±1.22) | 1,000 |
| [Corruption](../cards/corruption.md) | -4.60 ±1.03 | (+0.100 ±0.447) | +1.85 ±1.10 | 1,000 |
| [Shockwave](../cards/shockwave.md) | -4.58 ±1.07 | -0.500 ±0.446 | (-0.98 ±1.08) | 1,000 |
| [Immolate](../cards/immolate.md) | -4.53 ±1.10 | -0.700 ±0.662 | -3.01 ±1.15 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.95 ±0.95 | (+0.100 ±0.600) | (-0.63 ±1.06) | 1,000 |
| [Bash](../cards/bash.md) | (+0.82 ±1.02) | (+0.200 ±0.693) | (-0.07 ±1.13) | 1,000 |
| [Defend](../cards/defend.md) | (+0.66 ±0.93) | (+0.100 ±0.600) | (-0.11 ±1.02) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +6.09 ±0.21 | +1.580 ±0.117 | 25k |
| Writhe | +4.11 ±0.28 | +0.462 ±0.129 | 13k |
| Shame | +3.06 ±0.36 | +0.263 ±0.158 | 8,123 |
| Pain | +2.96 ±0.31 | +0.351 ±0.133 | 11k |
| Curse of the Bell | +1.82 ±0.13 | +0.268 ±0.059 | 65k |
| Parasite | +1.53 ±0.41 | +0.251 ±0.174 | 6,116 |
| Clumsy | +0.28 ±0.23 | (-0.039 ±0.096) | 19k |
| Necronomicurse | -4.10 ±0.13 | -0.404 ±0.071 | 64k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/slavers-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Dead Branch](../relics/dead-branch.md) | -4.74 ±0.10 | -0.230 ±0.035 | 109k |
| [Preserved Insect](../relics/preserved-insect.md) | -4.12 ±0.06 | -0.381 ±0.027 | 345k |
| [Necronomicon](../relics/necronomicon.md) | -3.75 ±0.13 | -0.326 ±0.068 | 66k |
| [Anchor](../relics/anchor.md) | -3.40 ±0.06 | -0.143 ±0.026 | 290k |
| [Snecko Eye](../relics/snecko-eye.md) | -3.31 ±0.06 | (-0.013 ±0.025) | 263k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -3.28 ±0.10 | -0.322 ±0.040 | 113k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -3.27 ±0.06 | -0.200 ±0.023 | 375k |
| [Enchiridion](../relics/enchiridion.md) | -2.96 ±0.11 | -0.231 ±0.056 | 91k |

</details>

**More HP lost with it**

![More HP lost with it](charts/slavers-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +4.19 ±0.35 | +0.521 ±0.162 | 8,647 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +3.77 ±0.15 | +0.154 ±0.066 | 44k |
| [Sozu](../relics/sozu.md) | +3.31 ±0.10 | +0.387 ±0.043 | 107k |
| [Tiny House](../relics/tiny-house.md) | +3.18 ±0.15 | +0.453 ±0.074 | 44k |
| [Regal Pillow](../relics/regal-pillow.md) | +2.10 ±0.07 | +0.117 ±0.032 | 205k |
| [Eternal Feather](../relics/eternal-feather.md) | +1.98 ±0.08 | +0.130 ±0.031 | 181k |
| [Busted Crown](../relics/busted-crown.md) | +1.92 ±0.22 | +0.325 ±0.106 | 23k |
| [Runic Cube](../relics/runic-cube.md) | +1.87 ±0.07 | -0.101 ±0.031 | 236k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/slavers-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -12.68 ±0.31 | -0.597 ±0.143 | 11k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -6.09 ±0.07 | -0.330 ±0.032 | 240k |
| [Regen Potion](../potions/regen-potion.md) | -5.71 ±0.12 | -0.109 ±0.053 | 72k |
| [Blood Potion](../potions/blood-potion.md) | -5.37 ±0.11 | (-0.016 ±0.040) | 78k |
| [Entropic Brew](../potions/entropic-brew.md) | -4.22 ±0.16 | -0.398 ±0.082 | 42k |
| [Attack Potion](../potions/attack-potion.md) | -4.07 ±0.06 | -0.355 ±0.027 | 334k |
| [Skill Potion](../potions/skill-potion.md) | -3.82 ±0.07 | -0.146 ±0.033 | 212k |
| [Snecko Oil](../potions/snecko-oil.md) | -3.53 ±0.12 | -0.179 ±0.060 | 70k |

</details>

**More HP lost with it**

![More HP lost with it](charts/slavers-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +4.11 ±0.05 | -0.441 ±0.024 | 478k |
| [Cultist Potion](../potions/cultist-potion.md) | +2.13 ±0.11 | (+0.004 ±0.048) | 81k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +1.80 ±0.10 | -0.045 ±0.041 | 106k |
| [Elixir](../potions/elixir.md) | +1.77 ±0.08 | +0.132 ±0.035 | 156k |
| [Ancient Potion](../potions/ancient-potion.md) | +1.69 ±0.11 | (-0.025 ±0.047) | 87k |
| [Weak Potion](../potions/weak-potion.md) | +0.96 ±0.10 | +0.084 ±0.040 | 115k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.58 ±0.12 | +0.139 ±0.049 | 76k |
| [Speed Potion](../potions/speed-potion.md) | +0.15 ±0.12 | +0.257 ±0.050 | 76k |

</details>
