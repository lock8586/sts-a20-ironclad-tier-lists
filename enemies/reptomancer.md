# Reptomancer

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/reptomancer.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 3 elite. Ranked 7 of 68 overall, 1 of 3 among Act 3 elites.

## The short answer

- **It kills 0.78 per 100 fights** at equal HP (0.30 as actually fought, 10k deaths in 3.5M fights).
- **It takes 16.0% of max HP** on average, over 4.8 turns. The AI drinks 0.46 potions per fight (38% of fights use one or more).
- **HP going in:** under 35% HP it kills 20.40 per 100; at 85%+ it kills 0.14.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), [Corruption](../cards/corruption.md), [Offering](../cards/offering.md).
- **Goes with less HP lost (relics):** [Gremlin Horn](../relics/gremlin-horn.md), [Dead Branch](../relics/dead-branch.md), [Charon's Ashes](../relics/charon-s-ashes.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Distilled Chaos](../potions/distilled-chaos.md), [Swift Potion](../potions/swift-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): Metamorphosis +1.9, The Bomb +1.3, [Bludgeon](../cards/bludgeon.md) +1.1.

## HP going in

![HP going in](charts/reptomancer-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 20.40 | 12.2% | 0.74 | 5,882 |
| 35-59% | 5.45 | 16.5% | 0.65 | 38k |
| 60-84% | 1.00 | 15.7% | 0.58 | 283k |
| 85%+ | 0.14 | 16.0% | 0.44 | 3.1M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/reptomancer-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 40 | 0.52 | 18.4% | 5.0 | 802k |
| 41 | 0.36 | 17.5% | 4.9 | 376k |
| 42 | 0.30 | 15.9% | 4.8 | 535k |
| 44 | 0.30 | 15.6% | 4.8 | 421k |
| 45 | 0.23 | 15.1% | 4.8 | 283k |
| 46 | 0.18 | 14.6% | 4.8 | 323k |
| 47 | 0.14 | 14.0% | 4.7 | 332k |
| 48 | 0.11 | 13.5% | 4.7 | 385k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/reptomancer-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Swift Potion](../potions/swift-potion.md) | 104k | 3.0% |
| [Attack Potion](../potions/attack-potion.md) | 101k | 2.9% |
| [Fire Potion](../potions/fire-potion.md) | 94k | 2.7% |
| [Power Potion](../potions/power-potion.md) | 90k | 2.6% |
| [Explosive Potion](../potions/explosive-potion.md) | 80k | 2.3% |
| [Skill Potion](../potions/skill-potion.md) | 76k | 2.2% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 72k | 2.1% |
| [Distilled Chaos](../potions/distilled-chaos.md) | 71k | 2.1% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Reptomancer twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/reptomancer-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Metamorphosis | +1.92 ±0.94 | (-0.100 ±0.447) | +2.43 ±0.96 | 1,000 |
| The Bomb | +1.31 ±0.97 | (+0.100 ±0.600) | +1.09 ±1.03 | 1,000 |
| [Bludgeon](../cards/bludgeon.md) | +1.08 ±0.85 | (+0.200 ±0.566) | +0.89 ±0.87 | 1,000 |
| [Berserk](../cards/berserk.md) | +1.04 ±0.83 | (+0.300 ±0.447) | +1.42 ±0.85 | 1,000 |
| [Rampage](../cards/rampage.md) | +1.04 ±0.84 | (+0.200 ±0.490) | (+0.69 ±0.88) | 1,000 |
| [Wild Strike](../cards/wild-strike.md) | +1.00 ±0.91 | (+0.200 ±0.400) | (+0.68 ±0.97) | 1,000 |
| [Sword Boomerang](../cards/sword-boomerang.md) | +0.95 ±0.80 | (-0.200 ±0.490) | (+0.72 ±0.86) | 1,000 |
| [Entrench](../cards/entrench.md) | +0.87 ±0.81 | +0.400 ±0.399 | +1.38 ±0.86 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/reptomancer-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.98 ±0.96 | (-0.100 ±0.529) | -2.95 ±0.95 | 1,000 |
| [Corruption](../cards/corruption.md) | -3.73 ±1.11 | (0.000 ±0.693) | (-0.79 ±1.13) | 1,000 |
| [Offering](../cards/offering.md) | -2.37 ±0.90 | (-0.200 ±0.490) | -1.67 ±0.93 | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | -2.27 ±1.06 | (-0.500 ±0.774) | (-0.33 ±1.01) | 1,000 |
| Apotheosis | -2.20 ±0.95 | (-0.200 ±0.566) | (+0.04 ±0.98) | 1,000 |
| Apparition | -2.09 ±1.06 | (-0.500 ±0.663) | -1.29 ±1.16 | 1,000 |
| J.A.X. | -1.89 ±0.76 | (-0.100 ±0.347) | (-0.35 ±0.77) | 1,000 |
| Master of Strategy | -1.74 ±0.91 | (0.000 ±0.490) | (-0.78 ±0.91) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Defend](../cards/defend.md) | +1.66 ±0.91 | (+0.300 ±0.529) | +1.46 ±0.93 | 1,000 |
| [Bash](../cards/bash.md) | +1.27 ±0.90 | (+0.400 ±0.565) | +0.94 ±0.89 | 1,000 |
| [Strike](../cards/strike.md) | +1.04 ±0.91 | (+0.200 ±0.633) | (+0.25 ±0.91) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +8.11 ±0.23 | +1.334 ±0.096 | 12k |
| Writhe | +3.25 ±0.14 | +0.300 ±0.070 | 31k |
| Regret | +2.23 ±0.18 | +0.262 ±0.077 | 18k |
| Pain | +2.11 ±0.16 | (+0.064 ±0.071) | 22k |
| Decay | +1.74 ±0.11 | +0.220 ±0.053 | 48k |
| Parasite | +1.49 ±0.08 | +0.123 ±0.033 | 95k |
| Shame | +1.37 ±0.17 | (+0.049 ±0.072) | 21k |
| Doubt | +1.36 ±0.18 | +0.100 ±0.072 | 18k |
| Curse of the Bell | +1.15 ±0.06 | +0.204 ±0.030 | 159k |
| Injury | +0.93 ±0.17 | +0.080 ±0.066 | 21k |
| Necronomicurse | +0.68 ±0.08 | +0.063 ±0.038 | 83k |
| Clumsy | +0.47 ±0.12 | (-0.001 ±0.051) | 38k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/reptomancer-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Gremlin Horn](../relics/gremlin-horn.md) | -3.13 ±0.04 | -0.238 ±0.019 | 362k |
| [Dead Branch](../relics/dead-branch.md) | -2.45 ±0.05 | -0.167 ±0.021 | 209k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -2.22 ±0.05 | -0.194 ±0.022 | 215k |
| [Brimstone](../relics/brimstone.md) | -1.88 ±0.09 | -0.177 ±0.042 | 67k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -1.58 ±0.03 | -0.153 ±0.013 | 744k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | -1.19 ±0.04 | -0.118 ±0.019 | 423k |
| [Gambling Chip](../relics/gambling-chip.md) | -1.18 ±0.05 | -0.107 ±0.023 | 200k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -1.15 ±0.03 | -0.107 ±0.014 | 641k |

</details>

**More HP lost with it**

![More HP lost with it](charts/reptomancer-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Velvet Choker](../relics/velvet-choker.md) | +3.50 ±0.07 | +0.378 ±0.034 | 116k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.69 ±0.10 | +0.087 ±0.048 | 67k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +1.48 ±0.19 | +0.218 ±0.099 | 17k |
| [Cauldron](../relics/cauldron.md) | +1.24 ±0.35 | (+0.130 ±0.186) | 5,321 |
| [Regal Pillow](../relics/regal-pillow.md) | +1.23 ±0.05 | +0.114 ±0.022 | 286k |
| [Sozu](../relics/sozu.md) | +1.17 ±0.05 | +0.239 ±0.021 | 267k |
| [Calling Bell](../relics/calling-bell.md) | +1.14 ±0.06 | +0.198 ±0.028 | 181k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.03 ±0.04 | +0.082 ±0.018 | 362k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/reptomancer-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.48 ±0.26 | -0.367 ±0.123 | 9,074 |
| [Distilled Chaos](../potions/distilled-chaos.md) | -1.65 ±0.04 | -0.169 ±0.019 | 340k |
| [Swift Potion](../potions/swift-potion.md) | -1.51 ±0.04 | -0.134 ±0.019 | 350k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -1.25 ±0.05 | -0.097 ±0.022 | 239k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.25 ±0.06 | -0.111 ±0.027 | 178k |
| [Regen Potion](../potions/regen-potion.md) | -1.20 ±0.08 | +0.058 ±0.032 | 101k |
| [Liquid Memories](../potions/liquid-memories.md) | -1.17 ±0.04 | -0.136 ±0.019 | 323k |
| [Skill Potion](../potions/skill-potion.md) | -1.15 ±0.05 | -0.103 ±0.019 | 302k |

</details>

**More HP lost with it**

![More HP lost with it](charts/reptomancer-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.18 ±0.03 | -0.282 ±0.014 | 759k |
| [Ancient Potion](../potions/ancient-potion.md) | +1.08 ±0.09 | +0.140 ±0.040 | 82k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.72 ±0.08 | +0.075 ±0.035 | 96k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.61 ±0.17 | -0.093 ±0.085 | 23k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.58 ±0.11 | +0.055 ±0.048 | 52k |
| [Fear Potion](../potions/fear-potion.md) | +0.52 ±0.07 | +0.062 ±0.031 | 128k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.50 ±0.09 | +0.056 ±0.038 | 82k |
| [Strength Potion](../potions/strength-potion.md) | +0.25 ±0.07 | (-0.004 ±0.033) | 113k |

</details>
