# 3 Sentries (event fight)

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-sentries-event.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 1 event fight. Ranked 29 of 68 overall, 3 of 4 among Act 1 event fights.

**Starts from:** [Dead Adventurer](../events/dead-adventurer.md).

## The short answer

- **It kills 0.12 per 100 fights** at equal HP (0.27 as actually fought, 218 deaths in 79k fights).
- **It takes 16.6% of max HP** on average, over 7.4 turns. The AI drinks 0.52 potions per fight (46% of fights use one or more).
- **HP going in:** under 35% HP it kills 3.26 per 100; at 85%+ it kills 0.04.
- **Goes with less HP lost (cards):** [Feel No Pain](../cards/feel-no-pain.md), [Fire Breathing](../cards/fire-breathing.md), [Evolve](../cards/evolve.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Disarm](../cards/disarm.md) +2.4, [Clothesline](../cards/clothesline.md) +1.9, [Blood for Blood](../cards/blood-for-blood.md) +1.6.

## HP going in

![HP going in](charts/3-sentries-event-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 3.26 | 11.7% | 0.57 | 1,809 |
| 35-59% | 0.71 | 15.4% | 0.48 | 15k |
| 60-84% | 0.13 | 16.9% | 0.51 | 35k |
| 85%+ | 0.04 | 17.1% | 0.53 | 28k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-sentries-event-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 7 | 0.53 | 25.4% | 8.5 | 9,211 |
| 8 | 0.42 | 21.7% | 8.0 | 8,431 |
| 10 | 0.30 | 18.2% | 7.6 | 9,696 |
| 11 | 0.24 | 15.9% | 7.3 | 14k |
| 12 | 0.21 | 14.1% | 7.1 | 13k |
| 13 | 0.16 | 12.9% | 6.9 | 13k |
| 14 | 0.19 | 12.1% | 6.7 | 12k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-sentries-event-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Skill Potion](../potions/skill-potion.md) | 2,505 | 3.2% |
| [Attack Potion](../potions/attack-potion.md) | 2,384 | 3.0% |
| [Fire Potion](../potions/fire-potion.md) | 2,306 | 2.9% |
| [Explosive Potion](../potions/explosive-potion.md) | 2,084 | 2.6% |
| [Colorless Potion](../potions/colorless-potion.md) | 1,969 | 2.5% |
| [Block Potion](../potions/block-potion.md) | 1,963 | 2.5% |
| [Energy Potion](../potions/energy-potion.md) | 1,858 | 2.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 1,816 | 2.3% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/3-sentries-event-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Disarm](../cards/disarm.md) | +2.44 ±0.32 | (+0.049 ±0.113) | 8,250 |
| [Clothesline](../cards/clothesline.md) | +1.92 ±0.28 | (+0.086 ±0.109) | 11k |
| [Blood for Blood](../cards/blood-for-blood.md) | +1.57 ±0.28 | (-0.008 ±0.108) | 11k |
| [Burning Pact](../cards/burning-pact.md) | +1.24 ±0.30 | (+0.034 ±0.103) | 9,641 |
| [Twin Strike](../cards/twin-strike.md) | +1.08 ±0.32 | (+0.050 ±0.124) | 8,127 |
| [Inflame](../cards/inflame.md) | +1.01 ±0.30 | (+0.021 ±0.111) | 9,653 |
| [Offering](../cards/offering.md) | +0.92 ±0.37 | (-0.034 ±0.132) | 5,880 |
| [Shockwave](../cards/shockwave.md) | +0.86 ±0.25 | (-0.002 ±0.084) | 16k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/3-sentries-event-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feel No Pain](../cards/feel-no-pain.md) | -6.44 ±0.24 | -0.206 ±0.086 | 16k |
| [Fire Breathing](../cards/fire-breathing.md) | -4.80 ±0.32 | -0.181 ±0.124 | 8,332 |
| [Evolve](../cards/evolve.md) | -3.03 ±0.31 | -0.179 ±0.110 | 9,207 |
| [Battle Trance](../cards/battle-trance.md) | -1.72 ±0.24 | (-0.078 ±0.083) | 16k |
| [Metallicize](../cards/metallicize.md) | -1.65 ±0.29 | (-0.103 ±0.110) | 10k |
| [Power Through](../cards/power-through.md) | -1.46 ±0.28 | +0.100 ±0.098 | 11k |
| [Shrug It Off](../cards/shrug-it-off.md) | -1.21 ±0.20 | -0.079 ±0.075 | 29k |
| [Carnage](../cards/carnage.md) | -1.13 ±0.29 | (-0.036 ±0.111) | 10k |

</details>
