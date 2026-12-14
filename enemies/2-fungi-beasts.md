# 2 Fungi Beasts

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/2-fungi-beasts.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 64 of 68 overall, 11 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (0.01 as actually fought, 120 deaths in 1.8M fights).
- **It takes 4.0% of max HP** on average, over 3.6 turns. The AI drinks 0.06 potions per fight (6% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.20 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), Bandage Up.
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Meat on the Bone](../relics/meat-on-the-bone.md), [Fossilized Helix](../relics/fossilized-helix.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Entrench](../cards/entrench.md) +1.0, [Dark Embrace](../cards/dark-embrace.md) +0.9, [Rupture](../cards/rupture.md) +0.8.

## HP going in

![HP going in](charts/2-fungi-beasts-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.20 | 3.0% | 0.04 | 57k |
| 35-59% | <0.01 | 3.2% | 0.05 | 320k |
| 60-84% | <0.01 | 3.6% | 0.07 | 715k |
| 85%+ | <0.01 | 4.7% | 0.05 | 722k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/2-fungi-beasts-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0 | 6.9% | 4.0 | 102k |
| 5 | <0.01 | 6.4% | 3.9 | 264k |
| 6 | 0.01 | 6.0% | 4.0 | 11k |
| 7 | 0.01 | 5.0% | 3.8 | 152k |
| 8 | 0.01 | 4.3% | 3.7 | 144k |
| 10 | 0.01 | 3.6% | 3.5 | 169k |
| 11 | 0.01 | 3.2% | 3.5 | 228k |
| 12 | 0.01 | 2.9% | 3.4 | 219k |
| 13 | 0.01 | 2.7% | 3.4 | 220k |
| 14 | 0.01 | 2.6% | 3.4 | 303k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/2-fungi-beasts-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 13k | 0.7% |
| [Speed Potion](../potions/speed-potion.md) | 12k | 0.6% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 10k | 0.6% |
| [Explosive Potion](../potions/explosive-potion.md) | 7,559 | 0.4% |
| [Block Potion](../potions/block-potion.md) | 6,404 | 0.4% |
| [Blood Potion](../potions/blood-potion.md) | 5,738 | 0.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 5,620 | 0.3% |
| [Skill Potion](../potions/skill-potion.md) | 4,384 | 0.2% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/2-fungi-beasts-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +1.02 ±0.12 | (+0.002 ±0.020) | 9,162 |
| [Dark Embrace](../cards/dark-embrace.md) | +0.91 ±0.03 | (+0.002 ±0.004) | 229k |
| [Rupture](../cards/rupture.md) | +0.79 ±0.10 | (-0.009 ±0.017) | 13k |
| [Corruption](../cards/corruption.md) | +0.76 ±0.04 | (+0.005 ±0.005) | 85k |
| [Barricade](../cards/barricade.md) | +0.75 ±0.06 | (-0.002 ±0.009) | 34k |
| [Offering](../cards/offering.md) | +0.74 ±0.04 | (-0.003 ±0.005) | 114k |
| [Dual Wield](../cards/dual-wield.md) | +0.70 ±0.10 | (-0.001 ±0.018) | 12k |
| [Blood for Blood](../cards/blood-for-blood.md) | +0.70 ±0.03 | (+0.003 ±0.004) | 208k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +2.11 ±0.16 | (-0.007 ±0.023) | 5,395 |
| Doubt | +2.03 ±0.14 | +0.039 ±0.020 | 6,645 |
| Pain | +1.69 ±0.09 | (+0.008 ±0.010) | 17k |
| Clumsy | +0.24 ±0.11 | (+0.006 ±0.013) | 9,927 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/2-fungi-beasts-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -5.79 ±0.04 | (+0.003 ±0.005) | 107k |
| [Feed](../cards/feed.md) | -2.76 ±0.03 | (-0.002 ±0.004) | 134k |
| Bandage Up | -2.54 ±0.08 | (-0.005 ±0.010) | 20k |
| [Immolate](../cards/immolate.md) | -1.00 ±0.04 | (-0.002 ±0.006) | 80k |
| Dramatic Entrance | -0.82 ±0.05 | (-0.005 ±0.006) | 52k |
| [Battle Trance](../cards/battle-trance.md) | -0.66 ±0.02 | (-0.002 ±0.003) | 326k |
| [Shrug It Off](../cards/shrug-it-off.md) | -0.50 ±0.02 | (-0.002 ±0.003) | 635k |
| [Power Through](../cards/power-through.md) | -0.37 ±0.03 | (-0.001 ±0.004) | 243k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/2-fungi-beasts-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Magic Flower](../relics/magic-flower.md) | -2.82 ±0.08 | (+0.004 ±0.011) | 19k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -2.23 ±0.06 | (-0.003 ±0.006) | 36k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.59 ±0.08 | (-0.006 ±0.011) | 19k |
| [Thread and Needle](../relics/thread-and-needle.md) | -1.51 ±0.08 | (-0.007 ±0.012) | 19k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.45 ±0.09 | (+0.003 ±0.013) | 19k |
| [Horn Cleat](../relics/horn-cleat.md) | -1.16 ±0.06 | (-0.004 ±0.008) | 38k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.14 ±0.08 | (-0.004 ±0.009) | 21k |
| [Akabeko](../relics/akabeko.md) | -1.02 ±0.05 | (-0.005 ±0.007) | 55k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-fungi-beasts-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Mango](../relics/mango.md) | +0.91 ±0.09 | (+0.004 ±0.012) | 18k |
| [Pear](../relics/pear.md) | +0.77 ±0.06 | (-0.001 ±0.009) | 35k |
| [Strawberry](../relics/strawberry.md) | +0.69 ±0.05 | (+0.005 ±0.008) | 48k |
| [Blood Vial](../relics/blood-vial.md) | +0.59 ±0.05 | (-0.002 ±0.007) | 50k |
| [Warped Tongs](../relics/warped-tongs.md) | +0.59 ±0.07 | (-0.001 ±0.007) | 31k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.55 ±0.05 | (+0.005 ±0.008) | 48k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +0.55 ±0.07 | (+0.008 ±0.012) | 32k |
| [Golden Idol](../relics/golden-idol.md) | +0.49 ±0.08 | (+0.009 ±0.015) | 20k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/2-fungi-beasts-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.92 ±0.06 | (-0.007 ±0.008) | 39k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.69 ±0.11 | (-0.007 ±0.017) | 10k |
| [Blood Potion](../potions/blood-potion.md) | -2.59 ±0.06 | (-0.001 ±0.003) | 30k |
| [Speed Potion](../potions/speed-potion.md) | -0.75 ±0.05 | (0.000 ±0.007) | 58k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.60 ±0.04 | -0.007 ±0.006 | 84k |
| [Block Potion](../potions/block-potion.md) | -0.53 ±0.04 | -0.007 ±0.006 | 70k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.23 ±0.04 | (-0.005 ±0.007) | 70k |
| [Fire Potion](../potions/fire-potion.md) | -0.17 ±0.04 | -0.006 ±0.005 | 92k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-fungi-beasts-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.30 ±0.04 | -0.006 ±0.006 | 86k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.26 ±0.06 | (-0.008 ±0.009) | 37k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.23 ±0.05 | (+0.006 ±0.008) | 45k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.20 ±0.05 | (+0.004 ±0.006) | 62k |
| [Strength Potion](../potions/strength-potion.md) | +0.19 ±0.04 | (0.000 ±0.005) | 85k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.18 ±0.10 | (-0.010 ±0.018) | 12k |
| [Elixir](../potions/elixir.md) | +0.15 ±0.04 | (-0.004 ±0.006) | 69k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.14 ±0.04 | (-0.003 ±0.006) | 82k |

</details>
