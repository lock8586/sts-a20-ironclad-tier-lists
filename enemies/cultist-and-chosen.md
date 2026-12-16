# Cultist and Chosen

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/cultist-and-chosen.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 33 of 68 overall, 4 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.10 per 100 fights** at equal HP (0.16 as actually fought, 2,903 deaths in 1.8M fights).
- **It takes 7.7% of max HP** on average, over 5.6 turns. The AI drinks 0.21 potions per fight (19% of fights use one or more).
- **HP going in:** under 35% HP it kills 5.53 per 100; at 85%+ it kills 0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Apotheosis, [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Pocketwatch](../relics/pocketwatch.md), [Enchiridion](../relics/enchiridion.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +1.1, [Inflame](../cards/inflame.md) +1.1, [Perfected Strike](../cards/perfected-strike.md) +1.1.

## HP going in

![HP going in](charts/cultist-and-chosen-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 5.53 | 7.0% | 0.33 | 27k |
| 35-59% | 0.60 | 8.2% | 0.24 | 160k |
| 60-84% | 0.07 | 7.8% | 0.24 | 528k |
| 85%+ | 0.01 | 7.7% | 0.18 | 1.1M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/cultist-and-chosen-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.25 | 11.7% | 5.8 | 52k |
| 21 | 0.24 | 10.9% | 5.7 | 136k |
| 22 | 0.28 | 10.4% | 5.7 | 210k |
| 23 | 0.41 | 9.8% | 5.9 | 15k |
| 24 | 0.15 | 9.0% | 5.8 | 164k |
| 25 | 0.25 | 8.4% | 5.7 | 144k |
| 27 | 0.16 | 7.2% | 5.6 | 167k |
| 28 | 0.12 | 6.7% | 5.6 | 210k |
| 29 | 0.10 | 6.3% | 5.6 | 206k |
| 30 | 0.09 | 5.9% | 5.6 | 208k |
| 31 | 0.10 | 5.8% | 5.6 | 269k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/cultist-and-chosen-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Swift Potion](../potions/swift-potion.md) | 18k | 1.0% |
| [Regen Potion](../potions/regen-potion.md) | 18k | 1.0% |
| [Ancient Potion](../potions/ancient-potion.md) | 18k | 1.0% |
| [Block Potion](../potions/block-potion.md) | 16k | 0.9% |
| [Attack Potion](../potions/attack-potion.md) | 15k | 0.9% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 15k | 0.9% |
| [Fire Potion](../potions/fire-potion.md) | 15k | 0.9% |
| [Fear Potion](../potions/fear-potion.md) | 15k | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Cultist and Chosen twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/cultist-and-chosen-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.12 ±0.81 | (+0.100 ±0.447) | (-0.01 ±0.74) | 1,000 |
| [Inflame](../cards/inflame.md) | +1.12 ±0.69 | (+0.300 ±0.447) | +1.33 ±0.64 | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.11 ±0.73 | (+0.200 ±0.400) | (+0.16 ±0.69) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +1.02 ±0.70 | (+0.100 ±0.200) | (-0.42 ±0.65) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.97 ±0.68 | (-0.100 ±0.200) | (-0.20 ±0.62) | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +0.91 ±0.71 | (-0.100 ±0.200) | (+0.01 ±0.66) | 1,000 |
| [Combust](../cards/combust.md) | +0.90 ±0.67 | (-0.100 ±0.200) | (+0.20 ±0.65) | 1,000 |
| [Entrench](../cards/entrench.md) | +0.84 ±0.65 | (+0.100 ±0.200) | (+0.22 ±0.63) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/cultist-and-chosen-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.18 ±0.76 | (-0.200 ±0.400) | +1.01 ±0.64 | 1,000 |
| Apotheosis | -3.80 ±0.80 | (-0.300 ±0.346) | (+0.18 ±0.69) | 1,000 |
| [Feed](../cards/feed.md) | -3.04 ±0.65 | (-0.200 ±0.490) | (-0.21 ±0.60) | 1,000 |
| [Feel No Pain](../cards/feel-no-pain.md) | -2.96 ±0.64 | (+0.100 ±0.200) | -1.13 ±0.59 | 1,000 |
| [Evolve](../cards/evolve.md) | -2.54 ±0.67 | 0.000 ±0.000 | -2.06 ±0.63 | 1,000 |
| Bandage Up | -2.46 ±0.70 | 0.000 ±0.000 | (+0.43 ±0.66) | 1,000 |
| J.A.X. | -2.43 ±0.80 | (-0.100 ±0.447) | (+0.02 ±0.73) | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -2.15 ±0.61 | (-0.100 ±0.347) | (-0.34 ±0.56) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.91 ±0.63 | (0.000 ±0.283) | (-0.15 ±0.59) | 1,000 |
| [Defend](../cards/defend.md) | +0.78 ±0.61 | (+0.100 ±0.200) | (+0.26 ±0.57) | 1,000 |
| [Bash](../cards/bash.md) | (+0.57 ±0.64) | (0.000 ±0.283) | (-0.15 ±0.61) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.65 ±0.18 | +0.612 ±0.100 | 15k |
| Pain | +2.77 ±0.25 | +0.218 ±0.109 | 6,628 |
| Writhe | +2.70 ±0.28 | +0.344 ±0.121 | 5,598 |
| Curse of the Bell | +2.60 ±0.11 | +0.205 ±0.050 | 36k |
| Clumsy | (-0.02 ±0.19) | (-0.031 ±0.068) | 11k |
| Necronomicurse | -1.79 ±0.14 | -0.126 ±0.067 | 25k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/cultist-and-chosen-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.60 ±0.04 | -0.086 ±0.014 | 245k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.37 ±0.08 | -0.072 ±0.023 | 65k |
| [Enchiridion](../relics/enchiridion.md) | -2.18 ±0.11 | -0.109 ±0.043 | 44k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -1.94 ±0.09 | -0.076 ±0.029 | 54k |
| [Dead Branch](../relics/dead-branch.md) | -1.89 ±0.08 | -0.058 ±0.021 | 62k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -1.73 ±0.11 | -0.076 ±0.043 | 42k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.67 ±0.09 | (-0.009 ±0.030) | 54k |
| [Brimstone](../relics/brimstone.md) | -1.54 ±0.13 | -0.116 ±0.055 | 25k |

</details>

**More HP lost with it**

![More HP lost with it](charts/cultist-and-chosen-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +3.35 ±0.09 | +0.226 ±0.037 | 56k |
| [Tiny House](../relics/tiny-house.md) | +3.07 ±0.14 | +0.221 ±0.062 | 24k |
| [Runic Cube](../relics/runic-cube.md) | +2.55 ±0.06 | (+0.021 ±0.023) | 133k |
| [Calling Bell](../relics/calling-bell.md) | +2.52 ±0.11 | +0.180 ±0.048 | 40k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.11 ±0.14 | (+0.026 ±0.055) | 21k |
| [Empty Cage](../relics/empty-cage.md) | +1.24 ±0.11 | +0.051 ±0.047 | 39k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.04 ±0.06 | +0.056 ±0.022 | 122k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +1.01 ±0.09 | +0.055 ±0.035 | 61k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/cultist-and-chosen-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.56 ±0.11 | -0.090 ±0.042 | 35k |
| [Blood Potion](../potions/blood-potion.md) | -3.88 ±0.10 | -0.033 ±0.025 | 33k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.06 ±0.22 | -0.183 ±0.089 | 8,715 |
| [Block Potion](../potions/block-potion.md) | -0.88 ±0.08 | -0.075 ±0.028 | 71k |
| [Ancient Potion](../potions/ancient-potion.md) | -0.48 ±0.09 | -0.083 ±0.034 | 51k |
| [Weak Potion](../potions/weak-potion.md) | -0.46 ±0.08 | -0.033 ±0.029 | 63k |
| [Liquid Memories](../potions/liquid-memories.md) | -0.46 ±0.07 | -0.114 ±0.026 | 98k |
| [Fire Potion](../potions/fire-potion.md) | -0.41 ±0.06 | -0.062 ±0.022 | 120k |

</details>

**More HP lost with it**

![More HP lost with it](charts/cultist-and-chosen-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.54 ±0.17 | -0.155 ±0.077 | 16k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.52 ±0.10 | (-0.023 ±0.036) | 44k |
| [Power Potion](../potions/power-potion.md) | +0.48 ±0.07 | -0.099 ±0.028 | 93k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.29 ±0.10 | -0.103 ±0.037 | 42k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.29 ±0.08 | (+0.006 ±0.030) | 58k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.23 ±0.08 | -0.041 ±0.034 | 60k |
| [Colorless Potion](../potions/colorless-potion.md) | +0.20 ±0.07 | -0.065 ±0.029 | 74k |
| [Elixir](../potions/elixir.md) | +0.18 ±0.07 | (-0.007 ±0.028) | 87k |

</details>
