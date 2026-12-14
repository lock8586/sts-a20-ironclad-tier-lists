# Spheric Guardian

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/spheric-guardian.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 48 of 68 overall, 11 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.04 per 100 fights** at equal HP (0.01 as actually fought, 277 deaths in 2.0M fights).
- **It takes 9.4% of max HP** on average, over 4.3 turns. The AI drinks 0.29 potions per fight (26% of fights use one or more).
- **HP going in:** under 35% HP it kills 3.74 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** Bite, [Fiend Fire](../cards/fiend-fire.md), [Battle Trance](../cards/battle-trance.md).
- **Goes with less HP lost (relics):** [Captain's Wheel](../relics/captain-s-wheel.md), [Runic Pyramid](../relics/runic-pyramid.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Dropkick](../cards/dropkick.md) +1.6, [Shockwave](../cards/shockwave.md) +1.4, [Reaper](../cards/reaper.md) +1.4.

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

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/spheric-guardian-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Dropkick](../cards/dropkick.md) | +1.55 ±0.04 | +0.009 ±0.006 | 187k |
| [Shockwave](../cards/shockwave.md) | +1.39 ±0.03 | (-0.001 ±0.003) | 588k |
| [Reaper](../cards/reaper.md) | +1.37 ±0.03 | +0.011 ±0.004 | 459k |
| Trip | +1.27 ±0.21 | (+0.031 ±0.032) | 7,715 |
| [Disarm](../cards/disarm.md) | +1.13 ±0.03 | (0.000 ±0.004) | 352k |
| Blind | +1.06 ±0.18 | (-0.005 ±0.022) | 11k |
| [Evolve](../cards/evolve.md) | +1.00 ±0.03 | +0.005 ±0.004 | 370k |
| [Defend](../cards/defend.md) | +0.99 ±0.04 | -0.005 ±0.005 | 1.7M |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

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

**Less HP lost with it**

![Less HP lost with it](charts/spheric-guardian-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Bite | -2.77 ±0.25 | (+0.028 ±0.044) | 5,518 |
| [Fiend Fire](../cards/fiend-fire.md) | -2.18 ±0.03 | -0.007 ±0.004 | 352k |
| [Battle Trance](../cards/battle-trance.md) | -1.72 ±0.03 | -0.004 ±0.003 | 587k |
| [Feed](../cards/feed.md) | -1.58 ±0.03 | (+0.001 ±0.004) | 490k |
| Bandage Up | -1.50 ±0.11 | (-0.008 ±0.014) | 30k |
| Apotheosis | -1.47 ±0.07 | (-0.002 ±0.007) | 77k |
| [Bludgeon](../cards/bludgeon.md) | -1.11 ±0.06 | (-0.002 ±0.007) | 113k |
| [Pommel Strike](../cards/pommel-strike.md) | -1.09 ±0.03 | -0.007 ±0.003 | 1.0M |

</details>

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
