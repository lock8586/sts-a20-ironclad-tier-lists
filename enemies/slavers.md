# Slavers

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/slavers.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 2 elite. Ranked 10 of 68 overall, 1 of 3 among Act 2 elites.

## The short answer

- **It kills 0.58 per 100 fights** at equal HP (0.52 as actually fought, 17k deaths in 3.2M fights).
- **It takes 20.6% of max HP** on average, over 4.7 turns. The AI drinks 0.85 potions per fight (65% of fights use one or more).
- **HP going in:** under 35% HP it kills 16.81 per 100; at 85%+ it kills 0.23.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Shockwave](../cards/shockwave.md), [Offering](../cards/offering.md).
- **Goes with less HP lost (relics):** [Dead Branch](../relics/dead-branch.md), [Preserved Insect](../relics/preserved-insect.md), [Necronomicon](../relics/necronomicon.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Distilled Chaos](../potions/distilled-chaos.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Metamorphosis +2.7, Magnetism +2.5, Blind +1.9.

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

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/slavers-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Metamorphosis | +2.71 ±0.41 | +0.611 ±0.194 | 6,135 |
| Magnetism | +2.54 ±0.35 | +0.500 ±0.155 | 8,394 |
| Blind | +1.95 ±0.20 | +0.240 ±0.093 | 25k |
| [Clash](../cards/clash.md) | +1.91 ±0.18 | +0.528 ±0.085 | 34k |
| [Brutality](../cards/brutality.md) | +1.88 ±0.06 | +0.071 ±0.025 | 354k |
| [Searing Blow](../cards/searing-blow.md) | +1.51 ±0.19 | +0.308 ±0.090 | 27k |
| Finesse | +1.40 ±0.20 | +0.146 ±0.094 | 26k |
| [Berserk](../cards/berserk.md) | +1.39 ±0.10 | +0.214 ±0.045 | 96k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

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

**Less HP lost with it**

![Less HP lost with it](charts/slavers-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -5.87 ±0.04 | -0.024 ±0.016 | 885k |
| [Shockwave](../cards/shockwave.md) | -1.80 ±0.04 | -0.267 ±0.016 | 1.4M |
| [Offering](../cards/offering.md) | -1.78 ±0.04 | -0.314 ±0.017 | 1.1M |
| [Bash](../cards/bash.md) | -1.42 ±0.22 | -0.166 ±0.098 | 3.2M |
| Dramatic Entrance | -1.38 ±0.10 | -0.176 ±0.044 | 111k |
| [Battle Trance](../cards/battle-trance.md) | -1.21 ±0.04 | -0.159 ±0.016 | 1.3M |
| [Feed](../cards/feed.md) | -1.07 ±0.04 | -0.187 ±0.018 | 825k |
| [Body Slam](../cards/body-slam.md) | -1.05 ±0.04 | -0.080 ±0.017 | 987k |

</details>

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
