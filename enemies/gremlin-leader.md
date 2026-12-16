# Gremlin Leader

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/gremlin-leader.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 elite. Ranked 15 of 68 overall, 2 of 3 among Act 2 elites.

## The short answer

- **It kills 0.35 per 100 fights** at equal HP (0.34 as actually fought, 11k deaths in 3.2M fights).
- **It takes 14.6% of max HP** on average, over 5.1 turns. The AI drinks 0.51 potions per fight (43% of fights use one or more).
- **HP going in:** under 35% HP it kills 8.98 per 100; at 85%+ it kills 0.14.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Apotheosis, J.A.X..
- **Goes with less HP lost (relics):** [Gremlin Horn](../relics/gremlin-horn.md), [Runic Pyramid](../relics/runic-pyramid.md), [Brimstone](../relics/brimstone.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Perfected Strike](../cards/perfected-strike.md) +1.4, [Sword Boomerang](../cards/sword-boomerang.md) +1.3, [Clash](../cards/clash.md) +1.2.

## HP going in

![HP going in](charts/gremlin-leader-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 8.98 | 9.6% | 0.69 | 17k |
| 35-59% | 1.61 | 12.5% | 0.58 | 179k |
| 60-84% | 0.41 | 13.6% | 0.57 | 877k |
| 85%+ | 0.14 | 15.1% | 0.47 | 2.2M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/gremlin-leader-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 23 | 0.52 | 16.5% | 5.2 | 530k |
| 24 | 0.56 | 17.3% | 5.2 | 440k |
| 25 | 0.36 | 15.1% | 5.1 | 420k |
| 27 | 0.33 | 14.1% | 5.1 | 419k |
| 28 | 0.27 | 13.7% | 5.1 | 300k |
| 29 | 0.24 | 13.2% | 5.1 | 340k |
| 30 | 0.19 | 12.8% | 5.1 | 350k |
| 31 | 0.14 | 12.3% | 5.0 | 429k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/gremlin-leader-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Fire Potion](../potions/fire-potion.md) | 112k | 3.5% |
| [Attack Potion](../potions/attack-potion.md) | 111k | 3.4% |
| [Power Potion](../potions/power-potion.md) | 110k | 3.4% |
| [Explosive Potion](../potions/explosive-potion.md) | 108k | 3.3% |
| [Swift Potion](../potions/swift-potion.md) | 81k | 2.5% |
| [Strength Potion](../potions/strength-potion.md) | 81k | 2.5% |
| [Skill Potion](../potions/skill-potion.md) | 73k | 2.3% |
| [Colorless Potion](../potions/colorless-potion.md) | 73k | 2.2% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Gremlin Leader twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/gremlin-leader-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Perfected Strike](../cards/perfected-strike.md) | +1.36 ±1.05 | (+0.100 ±0.600) | (+0.19 ±1.20) | 1,000 |
| [Sword Boomerang](../cards/sword-boomerang.md) | +1.30 ±0.95 | (0.000 ±0.566) | (+0.55 ±1.06) | 1,000 |
| [Clash](../cards/clash.md) | +1.19 ±0.96 | (+0.300 ±0.721) | (-0.42 ±1.15) | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +1.19 ±0.99 | (-0.200 ±0.283) | (-0.41 ±1.08) | 1,000 |
| [Rampage](../cards/rampage.md) | +1.15 ±0.88 | (+0.100 ±0.347) | -1.15 ±0.99 | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +1.08 ±0.98 | (-0.200 ±0.633) | (-0.82 ±1.15) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/gremlin-leader-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -7.39 ±1.02 | (+0.100 ±0.600) | (-1.04 ±1.08) | 1,000 |
| Apotheosis | -6.49 ±1.19 | -1.200 ±0.689 | (-0.32 ±1.26) | 1,000 |
| J.A.X. | -6.33 ±1.13 | -1.000 ±0.630 | (-0.77 ±1.20) | 1,000 |
| [Corruption](../cards/corruption.md) | -5.68 ±1.10 | (-0.500 ±0.528) | (+0.23 ±1.16) | 1,000 |
| Master of Strategy | -3.95 ±1.08 | (-0.200 ±0.490) | (+0.96 ±1.22) | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -3.55 ±0.99 | -0.400 ±0.399 | (+0.58 ±1.16) | 1,000 |
| [Immolate](../cards/immolate.md) | -3.35 ±1.11 | -0.800 ±0.691 | -1.25 ±1.19 | 1,000 |
| [Shockwave](../cards/shockwave.md) | -3.12 ±0.92 | (-0.200 ±0.283) | +1.21 ±1.02 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.73 ±0.94 | (-0.200 ±0.400) | (+0.55 ±1.07) | 1,000 |
| [Defend](../cards/defend.md) | +1.16 ±0.88 | (0.000 ±0.283) | (+0.64 ±0.98) | 1,000 |
| [Bash](../cards/bash.md) | +1.08 ±0.91 | (-0.200 ±0.400) | (+0.32 ±1.07) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +5.02 ±0.19 | +1.064 ±0.097 | 25k |
| Writhe | +3.58 ±0.25 | +0.625 ±0.107 | 13k |
| Pain | +3.39 ±0.27 | +0.285 ±0.110 | 11k |
| Curse of the Bell | +2.89 ±0.11 | +0.406 ±0.049 | 66k |
| Shame | +2.69 ±0.31 | (+0.069 ±0.130) | 8,252 |
| Parasite | +1.43 ±0.36 | +0.218 ±0.145 | 6,191 |
| Clumsy | (+0.14 ±0.20) | (+0.030 ±0.080) | 19k |
| Necronomicurse | -1.74 ±0.12 | -0.180 ±0.058 | 64k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-leader-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Gremlin Horn](../relics/gremlin-horn.md) | -3.71 ±0.06 | -0.252 ±0.026 | 208k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -3.49 ±0.05 | -0.219 ±0.019 | 343k |
| [Brimstone](../relics/brimstone.md) | -3.09 ±0.11 | -0.247 ±0.049 | 64k |
| [Dead Branch](../relics/dead-branch.md) | -2.48 ±0.08 | -0.127 ±0.028 | 111k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.47 ±0.08 | -0.187 ±0.030 | 115k |
| [Enchiridion](../relics/enchiridion.md) | -2.45 ±0.10 | -0.197 ±0.045 | 91k |
| [Preserved Insect](../relics/preserved-insect.md) | -2.33 ±0.05 | -0.204 ±0.022 | 347k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -2.32 ±0.08 | -0.185 ±0.033 | 114k |

</details>

**More HP lost with it**

![More HP lost with it](charts/gremlin-leader-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +3.37 ±0.31 | +0.275 ±0.130 | 8,660 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.96 ±0.13 | +0.074 ±0.054 | 44k |
| [Tiny House](../relics/tiny-house.md) | +2.95 ±0.14 | +0.307 ±0.060 | 45k |
| [Calling Bell](../relics/calling-bell.md) | +2.83 ±0.11 | +0.396 ±0.047 | 73k |
| [Runic Cube](../relics/runic-cube.md) | +2.76 ±0.06 | +0.080 ±0.025 | 238k |
| [Black Star](../relics/black-star.md) | +2.20 ±0.30 | (+0.060 ±0.133) | 8,996 |
| [Velvet Choker](../relics/velvet-choker.md) | +2.19 ±0.10 | +0.207 ±0.042 | 85k |
| [Sacred Bark](../relics/sacred-bark.md) | +1.99 ±0.33 | (+0.099 ±0.148) | 7,709 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/gremlin-leader-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -6.48 ±0.26 | -0.377 ±0.112 | 12k |
| [Regen Potion](../potions/regen-potion.md) | -4.19 ±0.10 | -0.073 ±0.044 | 70k |
| [Blood Potion](../potions/blood-potion.md) | -3.55 ±0.10 | -0.051 ±0.034 | 74k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -1.90 ±0.06 | -0.174 ±0.027 | 220k |
| [Entropic Brew](../potions/entropic-brew.md) | -1.75 ±0.14 | -0.202 ±0.070 | 39k |
| [Skill Potion](../potions/skill-potion.md) | -1.62 ±0.06 | -0.092 ±0.028 | 198k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.57 ±0.06 | -0.150 ±0.025 | 214k |
| [Fire Potion](../potions/fire-potion.md) | -1.45 ±0.06 | -0.116 ±0.023 | 265k |

</details>

**More HP lost with it**

![More HP lost with it](charts/gremlin-leader-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.59 ±0.04 | -0.328 ±0.020 | 481k |
| [Ancient Potion](../potions/ancient-potion.md) | +1.40 ±0.10 | +0.168 ±0.038 | 87k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.69 ±0.09 | (-0.006 ±0.034) | 106k |
| [Fear Potion](../potions/fear-potion.md) | +0.46 ±0.08 | +0.049 ±0.032 | 133k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.45 ±0.09 | -0.055 ±0.040 | 88k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.44 ±0.10 | +0.080 ±0.041 | 77k |
| [Essence of Steel](../potions/essence-of-steel.md) | +0.40 ±0.11 | +0.103 ±0.045 | 61k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.33 ±0.10 | -0.105 ±0.039 | 82k |

</details>
