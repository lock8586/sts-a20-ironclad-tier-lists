# Chosen

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/chosen.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 52 of 68 overall, 13 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (0.01 as actually fought, 179 deaths in 2.0M fights).
- **It takes 5.9% of max HP** on average, over 4.5 turns. The AI drinks 0.17 potions per fight (16% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.21 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** Apotheosis, [Reaper](../cards/reaper.md), [Feel No Pain](../cards/feel-no-pain.md).
- **Goes with less HP lost (relics):** [Necronomicon](../relics/necronomicon.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Runic Pyramid](../relics/runic-pyramid.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Heavy Blade](../cards/heavy-blade.md) +1.3, [Searing Blow](../cards/searing-blow.md) +1.2, [Clash](../cards/clash.md) +1.1.

## HP going in

![HP going in](charts/chosen-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.21 | 4.7% | 0.21 | 5,290 |
| 35-59% | 0.08 | 5.8% | 0.15 | 55k |
| 60-84% | <0.01 | 6.3% | 0.19 | 471k |
| 85%+ | <0.01 | 5.8% | 0.17 | 1.4M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/chosen-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 18 | <0.01 | 6.3% | 4.5 | 984k |
| 19 | 0.01 | 5.8% | 4.5 | 367k |
| 20 | 0.01 | 5.6% | 4.5 | 292k |
| 21 | 0.02 | 5.3% | 4.6 | 181k |
| 22 | 0.04 | 5.2% | 4.6 | 88k |
| 24 | 0.02 | 4.5% | 4.6 | 19k |
| 25 | 0.06 | 4.3% | 4.5 | 12k |
| 27 | 0.04 | 3.7% | 4.4 | 7,782 |
| 28 | 0.06 | 3.5% | 4.3 | 6,769 |
| 29 | 0 | 3.1% | 4.2 | 3,488 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/chosen-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | 20k | 1.0% |
| [Block Potion](../potions/block-potion.md) | 20k | 1.0% |
| [Swift Potion](../potions/swift-potion.md) | 19k | 1.0% |
| [Regen Potion](../potions/regen-potion.md) | 17k | 0.9% |
| [Weak Potion](../potions/weak-potion.md) | 16k | 0.8% |
| [Speed Potion](../potions/speed-potion.md) | 16k | 0.8% |
| [Flex Potion](../potions/flex-potion.md) | 16k | 0.8% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 16k | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Chosen twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/chosen-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Heavy Blade](../cards/heavy-blade.md) | +1.27 ±0.55 | 0.000 ±0.000 | (+0.24 ±0.64) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +1.17 ±0.56 | 0.000 ±0.000 | (-0.31 ±0.65) | 1,000 |
| [Clash](../cards/clash.md) | +1.15 ±0.57 | 0.000 ±0.000 | (+0.51 ±0.69) | 1,000 |
| [Combust](../cards/combust.md) | +1.13 ±0.53 | 0.000 ±0.000 | (+0.01 ±0.58) | 1,000 |
| [Reckless Charge](../cards/reckless-charge.md) | +0.95 ±0.54 | 0.000 ±0.000 | +1.19 ±0.62 | 1,000 |
| [Entrench](../cards/entrench.md) | +0.86 ±0.53 | 0.000 ±0.000 | (+0.40 ±0.60) | 1,000 |
| [Rupture](../cards/rupture.md) | +0.70 ±0.56 | 0.000 ±0.000 | (-0.55 ±0.61) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.69 ±0.56 | 0.000 ±0.000 | (-0.33 ±0.63) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/chosen-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -3.47 ±0.64 | 0.000 ±0.000 | +1.61 ±0.66 | 1,000 |
| [Reaper](../cards/reaper.md) | -2.89 ±0.59 | (-0.200 ±0.283) | +0.83 ±0.61 | 1,000 |
| [Feel No Pain](../cards/feel-no-pain.md) | -2.50 ±0.55 | 0.000 ±0.000 | -1.02 ±0.60 | 1,000 |
| [Feed](../cards/feed.md) | -2.11 ±0.54 | (-0.100 ±0.200) | (+0.28 ±0.58) | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -2.11 ±0.57 | 0.000 ±0.000 | +0.92 ±0.59 | 1,000 |
| Bandage Up | -1.96 ±0.54 | 0.000 ±0.000 | +1.29 ±0.60 | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -1.78 ±0.55 | 0.000 ±0.000 | (+0.57 ±0.58) | 1,000 |
| [Uppercut](../cards/uppercut.md) | -1.62 ±0.54 | 0.000 ±0.000 | -1.17 ±0.62 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.07 ±0.51 | (-0.100 ±0.200) | (-0.44 ±0.56) | 1,000 |
| [Defend](../cards/defend.md) | +0.76 ±0.53 | (-0.100 ±0.200) | (+0.22 ±0.58) | 1,000 |
| [Bash](../cards/bash.md) | (+0.26 ±0.56) | (-0.100 ±0.200) | -0.69 ±0.60 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.00 ±0.18 | +0.063 ±0.034 | 9,867 |
| Curse of the Bell | +2.86 ±0.08 | +0.023 ±0.013 | 43k |
| Pain | +1.89 ±0.14 | (+0.001 ±0.014) | 14k |
| Doubt | +0.26 ±0.23 | (-0.011 ±0.028) | 5,276 |
| Clumsy | (-0.03 ±0.15) | (+0.001 ±0.017) | 11k |
| Necronomicurse | -4.08 ±0.22 | -0.104 ±0.070 | 9,000 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/chosen-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Necronomicon](../relics/necronomicon.md) | -3.15 ±0.26 | (-0.068 ±0.081) | 5,989 |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.74 ±0.21 | (-0.015 ±0.057) | 8,767 |
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.60 ±0.05 | -0.011 ±0.006 | 122k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -2.25 ±0.08 | (-0.006 ±0.008) | 43k |
| [Enchiridion](../relics/enchiridion.md) | -2.12 ±0.22 | -0.065 ±0.064 | 8,337 |
| [Brimstone](../relics/brimstone.md) | -2.04 ±0.10 | (-0.011 ±0.016) | 28k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.82 ±0.07 | (-0.004 ±0.005) | 48k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.46 ±0.08 | (-0.004 ±0.008) | 43k |

</details>

**More HP lost with it**

![More HP lost with it](charts/chosen-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Tiny House](../relics/tiny-house.md) | +2.50 ±0.14 | (+0.005 ±0.024) | 15k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.36 ±0.09 | +0.029 ±0.015 | 39k |
| [Calling Bell](../relics/calling-bell.md) | +2.10 ±0.11 | +0.040 ±0.023 | 24k |
| [Runic Cube](../relics/runic-cube.md) | +2.09 ±0.06 | (-0.007 ±0.010) | 77k |
| [Empty Cage](../relics/empty-cage.md) | +1.25 ±0.12 | (0.000 ±0.018) | 22k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.15 ±0.15 | (-0.013 ±0.021) | 12k |
| [Blood Vial](../relics/blood-vial.md) | +1.10 ±0.05 | (-0.001 ±0.005) | 116k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.95 ±0.05 | (+0.001 ±0.005) | 116k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/chosen-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.61 ±0.14 | (-0.011 ±0.018) | 13k |
| [Regen Potion](../potions/regen-potion.md) | -3.55 ±0.08 | (-0.005 ±0.010) | 39k |
| [Blood Potion](../potions/blood-potion.md) | -3.37 ±0.08 | (0.000 ±0.005) | 42k |
| [Block Potion](../potions/block-potion.md) | -1.35 ±0.06 | (-0.005 ±0.006) | 88k |
| [Liquid Memories](../potions/liquid-memories.md) | -0.83 ±0.05 | -0.009 ±0.006 | 108k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.66 ±0.05 | (-0.005 ±0.006) | 95k |
| [Flex Potion](../potions/flex-potion.md) | -0.64 ±0.05 | -0.007 ±0.006 | 105k |
| [Fire Potion](../potions/fire-potion.md) | -0.63 ±0.05 | (-0.004 ±0.005) | 131k |

</details>

**More HP lost with it**

![More HP lost with it](charts/chosen-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.53 ±0.06 | -0.008 ±0.007 | 93k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.50 ±0.08 | (+0.001 ±0.010) | 37k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.50 ±0.06 | (+0.003 ±0.006) | 76k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.23 ±0.04 | -0.019 ±0.006 | 197k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.18 ±0.07 | (-0.003 ±0.008) | 49k |
| [Strength Potion](../potions/strength-potion.md) | +0.15 ±0.06 | (-0.005 ±0.007) | 80k |
| [Elixir](../potions/elixir.md) | +0.11 ±0.06 | (+0.001 ±0.006) | 89k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.10 ±0.07 | (-0.007 ±0.008) | 50k |

</details>
