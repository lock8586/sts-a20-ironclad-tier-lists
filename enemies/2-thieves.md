# 2 Thieves

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/2-thieves.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 47 of 68 overall, 10 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.04 per 100 fights** at equal HP (0.02 as actually fought, 298 deaths in 2.0M fights).
- **It takes 12.8% of max HP** on average, over 3.8 turns. The AI drinks 0.35 potions per fight (32% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.92 per 100; at 85%+ it kills 0.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Apotheosis, Bandage Up.
- **Goes with less HP lost (relics):** [Anchor](../relics/anchor.md), [Necronomicon](../relics/necronomicon.md), [Enchiridion](../relics/enchiridion.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Perfected Strike](../cards/perfected-strike.md) +1.7, [Barricade](../cards/barricade.md) +1.7, [Brutality](../cards/brutality.md) +1.7.

## HP going in

![HP going in](charts/2-thieves-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.92 | 9.9% | 0.42 | 4,998 |
| 35-59% | 0.10 | 12.4% | 0.29 | 50k |
| 60-84% | <0.01 | 13.6% | 0.33 | 436k |
| 85%+ | 0 | 12.6% | 0.36 | 1.5M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/2-thieves-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 18 | 0 | 13.4% | 3.8 | 984k |
| 19 | 0.02 | 12.8% | 3.9 | 366k |
| 20 | 0.02 | 12.4% | 3.9 | 292k |
| 21 | 0.04 | 11.9% | 3.8 | 180k |
| 22 | 0.05 | 11.6% | 3.8 | 88k |
| 23 | 0.15 | 11.2% | 3.9 | 2,027 |
| 24 | 0.06 | 10.4% | 3.8 | 20k |
| 25 | 0.09 | 9.8% | 3.7 | 12k |
| 27 | 0.11 | 8.8% | 3.6 | 7,607 |
| 28 | 0.06 | 8.4% | 3.6 | 6,820 |
| 29 | 0.03 | 7.7% | 3.5 | 3,541 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/2-thieves-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Block Potion](../potions/block-potion.md) | 44k | 2.3% |
| [Skill Potion](../potions/skill-potion.md) | 44k | 2.2% |
| [Swift Potion](../potions/swift-potion.md) | 40k | 2.1% |
| [Colorless Potion](../potions/colorless-potion.md) | 33k | 1.7% |
| [Fire Potion](../potions/fire-potion.md) | 33k | 1.7% |
| [Speed Potion](../potions/speed-potion.md) | 32k | 1.6% |
| [Attack Potion](../potions/attack-potion.md) | 31k | 1.6% |
| [Flex Potion](../potions/flex-potion.md) | 30k | 1.5% |

</details>

## Cards: tested in this fight

Real decks from the published games fought 2 Thieves twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/2-thieves-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Perfected Strike](../cards/perfected-strike.md) | +1.72 ±0.64 | 0.000 ±0.000 | (+0.40 ±0.62) | 1,000 |
| [Barricade](../cards/barricade.md) | +1.66 ±0.62 | 0.000 ±0.000 | +1.32 ±0.60 | 1,000 |
| [Brutality](../cards/brutality.md) | +1.65 ±0.61 | 0.000 ±0.000 | +1.20 ±0.60 | 1,000 |
| [Rupture](../cards/rupture.md) | +1.53 ±0.67 | 0.000 ±0.000 | (+0.48 ±0.62) | 1,000 |
| [Sword Boomerang](../cards/sword-boomerang.md) | +1.52 ±0.63 | 0.000 ±0.000 | +0.82 ±0.59 | 1,000 |
| [Combust](../cards/combust.md) | +1.42 ±0.60 | 0.000 ±0.000 | (+0.38 ±0.57) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +1.38 ±0.69 | (-0.100 ±0.200) | (-0.04 ±0.66) | 1,000 |
| [Juggernaut](../cards/juggernaut.md) | +1.30 ±0.63 | 0.000 ±0.000 | +1.11 ±0.62 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/2-thieves-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -5.56 ±0.68 | (-0.100 ±0.200) | -2.51 ±0.63 | 1,000 |
| Apotheosis | -3.64 ±0.67 | 0.000 ±0.000 | +1.40 ±0.66 | 1,000 |
| Bandage Up | -3.15 ±0.62 | 0.000 ±0.000 | (-0.19 ±0.61) | 1,000 |
| [Power Through](../cards/power-through.md) | -3.08 ±0.63 | (-0.100 ±0.200) | -1.25 ±0.62 | 1,000 |
| [Impervious](../cards/impervious.md) | -3.00 ±0.65 | 0.000 ±0.000 | -1.05 ±0.63 | 1,000 |
| Panic Button | -2.81 ±0.65 | 0.000 ±0.000 | -0.81 ±0.63 | 1,000 |
| Master of Strategy | -2.79 ±0.62 | 0.000 ±0.000 | (-0.25 ±0.59) | 1,000 |
| [Feed](../cards/feed.md) | -2.75 ±0.59 | (-0.100 ±0.200) | (-0.53 ±0.56) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.52 ±0.57 | 0.000 ±0.000 | (+0.13 ±0.56) | 1,000 |
| [Bash](../cards/bash.md) | +0.84 ±0.57 | 0.000 ±0.000 | (+0.04 ±0.57) | 1,000 |
| [Defend](../cards/defend.md) | (+0.19 ±0.59) | (-0.100 ±0.200) | (-0.49 ±0.58) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +4.62 ±0.21 | +0.053 ±0.048 | 9,781 |
| Curse of the Bell | +2.74 ±0.09 | +0.024 ±0.015 | 43k |
| Pain | +2.57 ±0.16 | +0.043 ±0.022 | 13k |
| Doubt | +1.96 ±0.26 | (+0.001 ±0.035) | 5,373 |
| Clumsy | +0.30 ±0.18 | (-0.015 ±0.022) | 11k |
| Necronomicurse | -5.15 ±0.25 | -0.144 ±0.091 | 9,044 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/2-thieves-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Anchor](../relics/anchor.md) | -3.88 ±0.06 | -0.008 ±0.007 | 123k |
| [Necronomicon](../relics/necronomicon.md) | -3.72 ±0.30 | (-0.089 ±0.104) | 6,049 |
| [Enchiridion](../relics/enchiridion.md) | -2.84 ±0.25 | (-0.067 ±0.081) | 8,604 |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.43 ±0.09 | (-0.006 ±0.009) | 43k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -2.30 ±0.05 | -0.006 ±0.006 | 142k |
| [Snecko Eye](../relics/snecko-eye.md) | -2.26 ±0.07 | (-0.011 ±0.011) | 69k |
| [Horn Cleat](../relics/horn-cleat.md) | -2.17 ±0.06 | (-0.004 ±0.007) | 93k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -2.08 ±0.09 | (-0.003 ±0.010) | 43k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-thieves-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Tiny House](../relics/tiny-house.md) | +2.08 ±0.16 | (-0.013 ±0.029) | 15k |
| [Calling Bell](../relics/calling-bell.md) | +1.75 ±0.13 | +0.038 ±0.029 | 24k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +1.69 ±0.10 | (+0.004 ±0.022) | 39k |
| [Blood Vial](../relics/blood-vial.md) | +1.40 ±0.06 | (+0.003 ±0.007) | 117k |
| [Pantograph](../relics/pantograph.md) | +1.30 ±0.06 | -0.009 ±0.008 | 89k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.27 ±0.06 | (+0.005 ±0.007) | 116k |
| [Golden Idol](../relics/golden-idol.md) | +1.26 ±0.13 | +0.021 ±0.018 | 24k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.19 ±0.18 | (-0.005 ±0.027) | 11k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/2-thieves-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -8.43 ±0.16 | (-0.016 ±0.022) | 13k |
| [Blood Potion](../potions/blood-potion.md) | -6.58 ±0.09 | (-0.002 ±0.005) | 44k |
| [Regen Potion](../potions/regen-potion.md) | -5.84 ±0.09 | -0.015 ±0.014 | 40k |
| [Block Potion](../potions/block-potion.md) | -3.53 ±0.06 | -0.013 ±0.008 | 91k |
| [Skill Potion](../potions/skill-potion.md) | -2.08 ±0.06 | -0.010 ±0.007 | 116k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -1.85 ±0.06 | -0.014 ±0.007 | 118k |
| [Snecko Oil](../potions/snecko-oil.md) | -1.59 ±0.09 | -0.013 ±0.012 | 45k |
| [Speed Potion](../potions/speed-potion.md) | -1.52 ±0.08 | (-0.007 ±0.010) | 56k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-thieves-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +1.18 ±0.07 | +0.012 ±0.009 | 67k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +1.10 ±0.07 | (+0.003 ±0.007) | 76k |
| [Cultist Potion](../potions/cultist-potion.md) | +1.10 ±0.10 | (+0.009 ±0.012) | 38k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.95 ±0.05 | -0.032 ±0.008 | 198k |
| [Power Potion](../potions/power-potion.md) | +0.82 ±0.06 | -0.010 ±0.008 | 93k |
| [Elixir](../potions/elixir.md) | +0.74 ±0.07 | (0.000 ±0.008) | 88k |
| [Strength Potion](../potions/strength-potion.md) | +0.66 ±0.07 | (-0.002 ±0.008) | 80k |

</details>
