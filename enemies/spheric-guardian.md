# Spheric Guardian

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/spheric-guardian.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 48 of 68 overall, 11 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.04 per 100 fights** at equal HP (0.01 as actually fought, 277 deaths in 2.0M fights).
- **It takes 9.4% of max HP** on average, over 4.3 turns. The AI drinks 0.29 potions per fight (26% of fights use one or more).
- **HP going in:** under 35% HP it kills 3.74 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** Apotheosis, [Corruption](../cards/corruption.md), [Fiend Fire](../cards/fiend-fire.md).
- **Goes with less HP lost (relics):** [Captain's Wheel](../relics/captain-s-wheel.md), [Runic Pyramid](../relics/runic-pyramid.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Perfected Strike](../cards/perfected-strike.md) +1.4, [Searing Blow](../cards/searing-blow.md) +1.2, [Cleave](../cards/cleave.md) +1.2.

## HP going in

![HP going in](charts/spheric-guardian-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 3.74 | 7.4% | 0.34 | 4,727 |
| 35-59% | 0.15 | 9.2% | 0.23 | 51k |
| 60-84% | <0.01 | 10.2% | 0.29 | 451k |
| 85%+ | <0.01 | 9.1% | 0.29 | 1.5M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/spheric-guardian-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 18 | <0.01 | 10.0% | 4.2 | 983k |
| 19 | 0.02 | 9.2% | 4.3 | 367k |
| 20 | 0.03 | 8.9% | 4.3 | 292k |
| 21 | 0.03 | 8.5% | 4.3 | 180k |
| 22 | 0.05 | 8.2% | 4.3 | 88k |
| 23 | 0.05 | 7.6% | 4.5 | 2,093 |
| 24 | 0.02 | 7.1% | 4.4 | 19k |
| 25 | 0.10 | 6.7% | 4.2 | 12k |
| 27 | 0 | 5.7% | 4.1 | 7,703 |
| 28 | 0.04 | 5.4% | 4.0 | 6,861 |
| 29 | 0 | 5.0% | 3.9 | 3,508 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/spheric-guardian-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Block Potion](../potions/block-potion.md) | 32k | 1.6% |
| [Swift Potion](../potions/swift-potion.md) | 31k | 1.6% |
| [Ancient Potion](../potions/ancient-potion.md) | 29k | 1.5% |
| [Fire Potion](../potions/fire-potion.md) | 28k | 1.4% |
| [Flex Potion](../potions/flex-potion.md) | 28k | 1.4% |
| [Skill Potion](../potions/skill-potion.md) | 27k | 1.4% |
| [Speed Potion](../potions/speed-potion.md) | 26k | 1.3% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 23k | 1.2% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Spheric Guardian twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/spheric-guardian-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Perfected Strike](../cards/perfected-strike.md) | +1.41 ±0.61 | 0.000 ±0.000 | (+0.02 ±0.67) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +1.19 ±0.63 | 0.000 ±0.000 | (-0.28 ±0.68) | 1,000 |
| [Cleave](../cards/cleave.md) | +1.17 ±0.62 | (-0.100 ±0.200) | (+0.27 ±0.66) | 1,000 |
| [Rupture](../cards/rupture.md) | +1.12 ±0.56 | 0.000 ±0.000 | (-0.02 ±0.60) | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +1.11 ±0.61 | (+0.100 ±0.200) | +0.64 ±0.63 | 1,000 |
| [Combust](../cards/combust.md) | +1.09 ±0.60 | 0.000 ±0.000 | (-0.03 ±0.64) | 1,000 |
| [Dropkick](../cards/dropkick.md) | +0.99 ±0.66 | 0.000 ±0.000 | +1.15 ±0.69 | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +0.88 ±0.61 | (-0.100 ±0.200) | (-0.26 ±0.66) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/spheric-guardian-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -6.16 ±0.73 | 0.000 ±0.000 | -1.75 ±0.74 | 1,000 |
| [Corruption](../cards/corruption.md) | -4.35 ±0.67 | 0.000 ±0.000 | -2.63 ±0.67 | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -3.64 ±0.68 | 0.000 ±0.000 | -1.76 ±0.64 | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -3.34 ±0.59 | 0.000 ±0.000 | -0.62 ±0.62 | 1,000 |
| Apparition | -3.05 ±1.01 | (-0.100 ±0.347) | -1.62 ±1.06 | 1,000 |
| Master of Strategy | -2.88 ±0.66 | 0.000 ±0.000 | (-0.36 ±0.69) | 1,000 |
| Bandage Up | -2.88 ±0.63 | (+0.100 ±0.200) | (+0.15 ±0.67) | 1,000 |
| [Armaments](../cards/armaments.md) | -2.77 ±0.66 | 0.000 ±0.000 | (-0.53 ±0.67) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.49 ±0.57 | (+0.100 ±0.200) | (+0.09 ±0.58) | 1,000 |
| [Bash](../cards/bash.md) | +1.22 ±0.57 | (+0.100 ±0.200) | (+0.51 ±0.58) | 1,000 |
| [Defend](../cards/defend.md) | +1.17 ±0.57 | (+0.100 ±0.200) | +0.74 ±0.59 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.89 ±0.20 | (+0.039 ±0.041) | 9,755 |
| Curse of the Bell | +3.56 ±0.09 | +0.033 ±0.015 | 42k |
| Pain | +2.52 ±0.16 | (+0.002 ±0.019) | 13k |
| Doubt | +1.78 ±0.25 | +0.043 ±0.031 | 5,351 |
| Clumsy | (-0.10 ±0.17) | (-0.004 ±0.020) | 11k |
| Necronomicurse | -3.86 ±0.23 | -0.107 ±0.080 | 8,929 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/spheric-guardian-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Captain's Wheel](../relics/captain-s-wheel.md) | -3.95 ±0.09 | (-0.006 ±0.009) | 43k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -3.46 ±0.06 | (-0.007 ±0.008) | 122k |
| [Pocketwatch](../relics/pocketwatch.md) | -3.00 ±0.08 | (-0.004 ±0.007) | 48k |
| [Necronomicon](../relics/necronomicon.md) | -2.87 ±0.28 | (-0.060 ±0.091) | 5,934 |
| [Brimstone](../relics/brimstone.md) | -2.85 ±0.11 | (-0.004 ±0.022) | 27k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.66 ±0.23 | (-0.026 ±0.062) | 8,762 |
| [Enchiridion](../relics/enchiridion.md) | -2.63 ±0.24 | (-0.065 ±0.068) | 8,340 |
| [Dead Branch](../relics/dead-branch.md) | -2.12 ±0.08 | (-0.002 ±0.006) | 48k |

</details>

**More HP lost with it**

![More HP lost with it](charts/spheric-guardian-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.92 ±0.10 | +0.025 ±0.019 | 39k |
| [Tiny House](../relics/tiny-house.md) | +2.50 ±0.16 | (-0.014 ±0.030) | 15k |
| [Calling Bell](../relics/calling-bell.md) | +2.40 ±0.13 | +0.069 ±0.029 | 23k |
| [Runic Cube](../relics/runic-cube.md) | +1.99 ±0.07 | +0.016 ±0.012 | 78k |
| [Mark of Pain](../relics/mark-of-pain.md) | +1.54 ±0.09 | (-0.002 ±0.017) | 45k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.35 ±0.17 | (-0.005 ±0.022) | 12k |
| [Blood Vial](../relics/blood-vial.md) | +1.34 ±0.05 | (+0.004 ±0.006) | 117k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.20 ±0.06 | (0.000 ±0.007) | 116k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/spheric-guardian-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -6.71 ±0.16 | (-0.021 ±0.024) | 13k |
| [Blood Potion](../potions/blood-potion.md) | -4.93 ±0.09 | (-0.004 ±0.006) | 43k |
| [Regen Potion](../potions/regen-potion.md) | -4.51 ±0.09 | -0.013 ±0.012 | 40k |
| [Block Potion](../potions/block-potion.md) | -2.40 ±0.06 | -0.010 ±0.008 | 89k |
| [Duplication Potion](../potions/duplication-potion.md) | -1.39 ±0.07 | (-0.007 ±0.008) | 80k |
| [Fire Potion](../potions/fire-potion.md) | -1.35 ±0.05 | -0.010 ±0.006 | 133k |
| [Flex Potion](../potions/flex-potion.md) | -1.26 ±0.06 | -0.009 ±0.007 | 105k |
| [Liquid Memories](../potions/liquid-memories.md) | -1.20 ±0.06 | -0.013 ±0.007 | 109k |

</details>

**More HP lost with it**

![More HP lost with it](charts/spheric-guardian-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.67 ±0.04 | -0.029 ±0.007 | 196k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.66 ±0.07 | (+0.002 ±0.007) | 76k |
| [Fear Potion](../potions/fear-potion.md) | +0.61 ±0.07 | +0.008 ±0.008 | 77k |
| [Weak Potion](../potions/weak-potion.md) | +0.56 ±0.07 | (-0.006 ±0.007) | 81k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.42 ±0.10 | (-0.003 ±0.012) | 37k |
| [Power Potion](../potions/power-potion.md) | +0.13 ±0.06 | -0.011 ±0.008 | 94k |

</details>
