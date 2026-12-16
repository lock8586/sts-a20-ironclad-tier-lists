# Sentry and Sphere

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/sentry-and-sphere.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 36 of 68 overall, 6 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.08 per 100 fights** at equal HP (0.14 as actually fought, 1,778 deaths in 1.3M fights).
- **It takes 9.7% of max HP** on average, over 5.6 turns. The AI drinks 0.24 potions per fight (22% of fights use one or more).
- **HP going in:** under 35% HP it kills 6.33 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Apotheosis, [Corruption](../cards/corruption.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +1.5, [Dropkick](../cards/dropkick.md) +1.3, [Thunderclap](../cards/thunderclap.md) +0.9.

## HP going in

![HP going in](charts/sentry-and-sphere-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 6.33 | 8.2% | 0.38 | 19k |
| 35-59% | 0.44 | 10.0% | 0.27 | 111k |
| 60-84% | 0.02 | 9.9% | 0.28 | 368k |
| 85%+ | <0.01 | 9.7% | 0.21 | 758k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/sentry-and-sphere-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.23 | 14.3% | 5.7 | 36k |
| 21 | 0.22 | 13.6% | 5.7 | 93k |
| 22 | 0.24 | 12.9% | 5.7 | 145k |
| 23 | 0.37 | 12.0% | 6.0 | 10k |
| 24 | 0.11 | 11.3% | 5.8 | 115k |
| 25 | 0.24 | 10.5% | 5.8 | 101k |
| 27 | 0.17 | 9.2% | 5.7 | 117k |
| 28 | 0.11 | 8.6% | 5.6 | 148k |
| 29 | 0.08 | 8.1% | 5.5 | 147k |
| 30 | 0.09 | 7.6% | 5.5 | 150k |
| 31 | 0.08 | 7.4% | 5.5 | 194k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/sentry-and-sphere-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Swift Potion](../potions/swift-potion.md) | 15k | 1.2% |
| [Block Potion](../potions/block-potion.md) | 15k | 1.2% |
| [Regen Potion](../potions/regen-potion.md) | 14k | 1.1% |
| [Skill Potion](../potions/skill-potion.md) | 14k | 1.1% |
| [Speed Potion](../potions/speed-potion.md) | 14k | 1.1% |
| [Fire Potion](../potions/fire-potion.md) | 14k | 1.1% |
| [Flex Potion](../potions/flex-potion.md) | 13k | 1.0% |
| [Colorless Potion](../potions/colorless-potion.md) | 13k | 1.0% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Sentry and Sphere twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/sentry-and-sphere-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.52 ±0.72 | (-0.200 ±0.283) | (+0.45 ±0.66) | 1,000 |
| [Dropkick](../cards/dropkick.md) | +1.30 ±0.64 | 0.000 ±0.000 | +1.01 ±0.60 | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +0.93 ±0.66 | (0.000 ±0.283) | (+0.37 ±0.61) | 1,000 |
| [Rampage](../cards/rampage.md) | +0.91 ±0.56 | 0.000 ±0.000 | (-0.02 ±0.54) | 1,000 |
| Hand of Greed | +0.90 ±0.61 | (-0.300 ±0.346) | (+0.16 ±0.56) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.88 ±0.69 | (+0.100 ±0.200) | (-0.58 ±0.65) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.88 ±0.64 | 0.000 ±0.000 | (-0.30 ±0.61) | 1,000 |
| [Wild Strike](../cards/wild-strike.md) | +0.86 ±0.65 | (-0.200 ±0.283) | (+0.36 ±0.59) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/sentry-and-sphere-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.87 ±0.70 | 0.000 ±0.000 | (+0.22 ±0.59) | 1,000 |
| Apotheosis | -4.70 ±0.80 | (-0.400 ±0.489) | -0.85 ±0.68 | 1,000 |
| [Corruption](../cards/corruption.md) | -4.01 ±0.68 | 0.000 ±0.000 | -1.35 ±0.56 | 1,000 |
| J.A.X. | -3.70 ±0.74 | 0.000 ±0.000 | -1.43 ±0.68 | 1,000 |
| Apparition | -3.44 ±1.05 | (-0.600 ±0.692) | (-0.75 ±0.96) | 1,000 |
| [Feed](../cards/feed.md) | -3.05 ±0.59 | (0.000 ±0.283) | (-0.22 ±0.57) | 1,000 |
| Master of Strategy | -2.89 ±0.63 | 0.000 ±0.000 | -0.93 ±0.58 | 1,000 |
| [Feel No Pain](../cards/feel-no-pain.md) | -2.88 ±0.65 | (-0.200 ±0.283) | -1.04 ±0.61 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bash](../cards/bash.md) | +1.38 ±0.55 | 0.000 ±0.000 | +0.77 ±0.54 | 1,000 |
| [Strike](../cards/strike.md) | +1.33 ±0.55 | 0.000 ±0.000 | (+0.33 ±0.53) | 1,000 |
| [Defend](../cards/defend.md) | +0.91 ±0.57 | 0.000 ±0.000 | (+0.40 ±0.54) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +4.23 ±0.21 | +0.614 ±0.114 | 10k |
| Curse of the Bell | +2.36 ±0.13 | +0.178 ±0.056 | 25k |
| Clumsy | (-0.16 ±0.22) | (+0.063 ±0.076) | 8,067 |
| Necronomicurse | -2.17 ±0.16 | -0.151 ±0.075 | 18k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/sentry-and-sphere-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.54 ±0.05 | -0.044 ±0.014 | 173k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.23 ±0.12 | -0.068 ±0.048 | 30k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.22 ±0.09 | -0.060 ±0.025 | 46k |
| [Dead Branch](../relics/dead-branch.md) | -2.18 ±0.09 | -0.032 ±0.022 | 44k |
| [Enchiridion](../relics/enchiridion.md) | -2.03 ±0.12 | -0.101 ±0.049 | 31k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -1.92 ±0.10 | -0.063 ±0.030 | 38k |
| [Necronomicon](../relics/necronomicon.md) | -1.87 ±0.16 | -0.097 ±0.069 | 18k |
| [Horn Cleat](../relics/horn-cleat.md) | -1.64 ±0.07 | -0.051 ±0.020 | 87k |

</details>

**More HP lost with it**

![More HP lost with it](charts/sentry-and-sphere-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +3.18 ±0.10 | +0.166 ±0.041 | 39k |
| [Tiny House](../relics/tiny-house.md) | +2.65 ±0.16 | +0.192 ±0.073 | 17k |
| [Calling Bell](../relics/calling-bell.md) | +2.27 ±0.13 | +0.182 ±0.053 | 28k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.19 ±0.17 | (+0.001 ±0.063) | 15k |
| [Runic Cube](../relics/runic-cube.md) | +1.97 ±0.07 | +0.043 ±0.025 | 94k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.14 ±0.07 | +0.031 ±0.024 | 86k |
| [Mark of Pain](../relics/mark-of-pain.md) | +1.05 ±0.09 | (+0.027 ±0.035) | 55k |
| [Tiny Chest](../relics/tiny-chest.md) | +1.04 ±0.09 | +0.120 ±0.036 | 55k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/sentry-and-sphere-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -5.01 ±0.12 | -0.107 ±0.046 | 25k |
| [Blood Potion](../potions/blood-potion.md) | -4.09 ±0.11 | -0.027 ±0.023 | 24k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.61 ±0.26 | -0.143 ±0.093 | 6,213 |
| [Block Potion](../potions/block-potion.md) | -1.41 ±0.09 | -0.072 ±0.031 | 51k |
| [Duplication Potion](../potions/duplication-potion.md) | -0.78 ±0.09 | -0.069 ±0.035 | 43k |
| [Flex Potion](../potions/flex-potion.md) | -0.74 ±0.08 | -0.056 ±0.029 | 60k |
| [Speed Potion](../potions/speed-potion.md) | -0.66 ±0.11 | (-0.005 ±0.042) | 32k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.65 ±0.12 | -0.060 ±0.043 | 25k |

</details>

**More HP lost with it**

![More HP lost with it](charts/sentry-and-sphere-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fear Potion](../potions/fear-potion.md) | +0.44 ±0.09 | (+0.019 ±0.031) | 50k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.37 ±0.10 | (-0.004 ±0.031) | 42k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.33 ±0.11 | -0.060 ±0.040 | 31k |
| [Weak Potion](../potions/weak-potion.md) | +0.31 ±0.09 | (+0.030 ±0.031) | 44k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.31 ±0.19 | -0.175 ±0.086 | 11k |
| [Power Potion](../potions/power-potion.md) | +0.22 ±0.08 | -0.101 ±0.030 | 66k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.15 ±0.13 | -0.095 ±0.057 | 23k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.13 ±0.05 | -0.257 ±0.022 | 183k |

</details>
