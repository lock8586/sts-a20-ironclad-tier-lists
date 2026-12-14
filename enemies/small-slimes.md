# Small Slimes

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/small-slimes.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 63 of 68 overall, 10 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (<0.01 as actually fought, 33 deaths in 3.7M fights).
- **It takes 7.5% of max HP** on average, over 4.1 turns. The AI drinks 0.03 potions per fight (3% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.31 per 100; at 85%+ it kills 0.
- **Goes with less HP lost (cards):** [Feed](../cards/feed.md), Dramatic Entrance, [Reaper](../cards/reaper.md).
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Thread and Needle](../relics/thread-and-needle.md), [Akabeko](../relics/akabeko.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Metamorphosis +2.5, Magnetism +2.5, [Demon Form](../cards/demon-form.md) +1.5.

## HP going in

![HP going in](charts/small-slimes-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.31 | 4.3% | 0.05 | 11k |
| 35-59% | 0 | 5.3% | 0.04 | 109k |
| 60-84% | 0 | 6.8% | 0.04 | 848k |
| 85%+ | 0 | 7.9% | 0.03 | 2.8M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/small-slimes-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 1 | 0 | 9.5% | 4.4 | 1.2M |
| 2 | <0.01 | 7.6% | 4.1 | 780k |
| 3 | <0.01 | 6.7% | 4.0 | 707k |
| 4 | <0.01 | 6.1% | 3.8 | 585k |
| 5 | <0.01 | 5.6% | 3.8 | 295k |
| 6 | 0.02 | 5.3% | 3.9 | 4,555 |
| 7 | 0.01 | 4.5% | 3.6 | 44k |
| 8 | 0.03 | 3.8% | 3.4 | 28k |
| 10 | <0.01 | 3.2% | 3.2 | 20k |
| 11 | 0.01 | 2.8% | 3.1 | 19k |
| 12 | 0.01 | 2.6% | 3.1 | 9,590 |
| 13 | 0.02 | 2.4% | 3.0 | 5,154 |
| 14 | 0 | 2.2% | 3.0 | 3,611 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/small-slimes-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 15k | 0.4% |
| [Speed Potion](../potions/speed-potion.md) | 15k | 0.4% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 13k | 0.3% |
| [Blood Potion](../potions/blood-potion.md) | 12k | 0.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 11k | 0.3% |
| [Block Potion](../potions/block-potion.md) | 9,947 | 0.3% |
| [Explosive Potion](../potions/explosive-potion.md) | 8,310 | 0.2% |
| [Skill Potion](../potions/skill-potion.md) | 4,483 | 0.1% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/small-slimes-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Metamorphosis | +2.48 ±0.14 | +0.012 ±0.007 | 7,491 |
| Magnetism | +2.45 ±0.14 | (-0.001 ±0.009) | 7,794 |
| [Demon Form](../cards/demon-form.md) | +1.51 ±0.07 | (+0.004 ±0.004) | 36k |
| [Berserk](../cards/berserk.md) | +1.42 ±0.08 | (-0.001 ±0.005) | 25k |
| [Rupture](../cards/rupture.md) | +1.41 ±0.08 | (+0.003 ±0.005) | 21k |
| [Corruption](../cards/corruption.md) | +1.38 ±0.06 | (+0.001 ±0.003) | 42k |
| [Brutality](../cards/brutality.md) | +1.36 ±0.08 | (-0.001 ±0.005) | 26k |
| [Limit Break](../cards/limit-break.md) | +1.35 ±0.08 | (-0.001 ±0.005) | 23k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +4.95 ±0.10 | (-0.001 ±0.004) | 16k |
| Pain | +3.44 ±0.07 | (+0.003 ±0.003) | 27k |
| Decay | +3.34 ±0.10 | (-0.001 ±0.004) | 14k |
| Doubt | +2.75 ±0.07 | +0.005 ±0.004 | 32k |
| Shame | +2.71 ±0.11 | (0.000 ±0.004) | 12k |
| Normality | +1.75 ±0.11 | (0.000 ±0.003) | 12k |
| Writhe | +1.41 ±0.11 | (0.000 ±0.004) | 12k |
| Injury | +1.18 ±0.10 | +0.006 ±0.004 | 16k |
| Parasite | +1.13 ±0.10 | (-0.001 ±0.004) | 16k |
| Clumsy | +0.43 ±0.08 | (-0.001 ±0.004) | 22k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/small-slimes-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feed](../cards/feed.md) | -3.62 ±0.04 | (-0.001 ±0.002) | 78k |
| Dramatic Entrance | -2.79 ±0.05 | (-0.001 ±0.002) | 70k |
| [Reaper](../cards/reaper.md) | -2.59 ±0.05 | (0.000 ±0.003) | 58k |
| Bandage Up | -2.38 ±0.08 | (+0.003 ±0.005) | 25k |
| Dark Shackles | -1.61 ±0.06 | (-0.001 ±0.003) | 37k |
| [Immolate](../cards/immolate.md) | -1.53 ±0.05 | (-0.001 ±0.003) | 60k |
| [Power Through](../cards/power-through.md) | -1.38 ±0.03 | (-0.001 ±0.002) | 130k |
| [Shrug It Off](../cards/shrug-it-off.md) | -1.35 ±0.02 | (-0.001 ±0.002) | 348k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/small-slimes-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -2.26 ±0.16 | (-0.002 ±0.011) | 6,200 |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.19 ±0.16 | (-0.002 ±0.011) | 6,384 |
| [Akabeko](../relics/akabeko.md) | -1.85 ±0.10 | (-0.003 ±0.010) | 14k |
| [Anchor](../relics/anchor.md) | -1.77 ±0.11 | (-0.003 ±0.010) | 13k |
| [Magic Flower](../relics/magic-flower.md) | -1.66 ±0.16 | (-0.002 ±0.012) | 6,306 |
| [Orichalcum](../relics/orichalcum.md) | -1.57 ±0.10 | (-0.003 ±0.009) | 16k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.41 ±0.14 | (-0.003 ±0.012) | 7,427 |
| [Toolbox](../relics/toolbox.md) | -1.37 ±0.12 | (+0.004 ±0.014) | 11k |

</details>

**More HP lost with it**

![More HP lost with it](charts/small-slimes-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Shovel](../relics/shovel.md) | +0.80 ±0.16 | (-0.004 ±0.016) | 6,440 |
| [Blood Vial](../relics/blood-vial.md) | +0.75 ±0.11 | (+0.006 ±0.009) | 12k |
| [Mango](../relics/mango.md) | +0.70 ±0.16 | (-0.001 ±0.009) | 6,248 |
| [Meal Ticket](../relics/meal-ticket.md) | +0.69 ±0.11 | +0.014 ±0.010 | 12k |
| [Unceasing Top](../relics/unceasing-top.md) | +0.69 ±0.16 | (-0.004 ±0.015) | 6,267 |
| [Wing Boots](../relics/wing-boots.md) | +0.67 ±0.16 | (+0.012 ±0.015) | 6,315 |
| [Calipers](../relics/calipers.md) | +0.66 ±0.16 | (-0.003 ±0.014) | 6,284 |
| [Peace Pipe](../relics/peace-pipe.md) | +0.64 ±0.16 | (-0.004 ±0.016) | 6,294 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/small-slimes-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -5.17 ±0.06 | (-0.002 ±0.004) | 45k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -5.09 ±0.11 | (-0.001 ±0.007) | 13k |
| [Blood Potion](../potions/blood-potion.md) | -3.42 ±0.05 | (0.000 ±0.001) | 52k |
| [Speed Potion](../potions/speed-potion.md) | -1.57 ±0.05 | (-0.001 ±0.003) | 52k |
| [Block Potion](../potions/block-potion.md) | -1.56 ±0.05 | (-0.001 ±0.003) | 66k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.16 ±0.05 | (0.000 ±0.003) | 67k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -0.99 ±0.05 | (-0.002 ±0.004) | 54k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.77 ±0.06 | (-0.001 ±0.004) | 43k |

</details>
