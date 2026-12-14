# The Guardian (event fight)

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/the-guardian-event.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 event fight. Ranked 58 of 68 overall, 2 of 4 among Act 3 event fights.

**Starts from:** [Mind Bloom](../events/mind-bloom.md).

## The short answer

- **It kills 0.01 per 100 fights** at equal HP (<0.01 as actually fought, 6 deaths in 432k fights).
- **It takes 5.1% of max HP** on average, over 6.5 turns. The AI drinks 0.19 potions per fight (18% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.01 per 100; at 85%+ it kills 0.
- **Goes with less HP lost (cards):** [Feed](../cards/feed.md), Secret Technique, Violence.
- **Goes with less HP lost (relics):** [Sozu](../relics/sozu.md), [Velvet Choker](../relics/velvet-choker.md), [Runic Pyramid](../relics/runic-pyramid.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Corruption](../cards/corruption.md) +0.5, [Offering](../cards/offering.md) +0.3, [Impervious](../cards/impervious.md) +0.3.

## HP going in

![HP going in](charts/the-guardian-event-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 1.01 | 3.1% | 0.11 | 595 |
| 35-59% | 0 | 3.1% | 0.14 | 4,110 |
| 60-84% | 0 | 2.8% | 0.21 | 33k |
| 85%+ | 0 | 5.4% | 0.19 | 395k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/the-guardian-event-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 36 | 0 | 5.9% | 6.7 | 69k |
| 37 | <0.01 | 5.6% | 6.7 | 63k |
| 38 | <0.01 | 5.4% | 6.6 | 57k |
| 39 | <0.01 | 5.2% | 6.6 | 53k |
| 41 | 0.01 | 4.9% | 6.4 | 25k |
| 42 | 0 | 4.7% | 6.3 | 21k |
| 44 | 0 | 4.7% | 6.3 | 26k |
| 45 | 0 | 4.6% | 6.2 | 32k |
| 46 | 0 | 4.6% | 6.2 | 30k |
| 47 | 0 | 4.5% | 6.1 | 29k |
| 48 | 0 | 4.6% | 6.0 | 25k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/the-guardian-event-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Attack Potion](../potions/attack-potion.md) | 5,692 | 1.3% |
| [Colorless Potion](../potions/colorless-potion.md) | 5,424 | 1.3% |
| [Swift Potion](../potions/swift-potion.md) | 4,401 | 1.0% |
| [Skill Potion](../potions/skill-potion.md) | 4,263 | 1.0% |
| [Flex Potion](../potions/flex-potion.md) | 3,899 | 0.9% |
| [Power Potion](../potions/power-potion.md) | 3,888 | 0.9% |
| [Fear Potion](../potions/fear-potion.md) | 3,742 | 0.9% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 3,737 | 0.9% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/the-guardian-event-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Corruption](../cards/corruption.md) | +0.53 ±0.03 | (0.000 ±0.002) | 156k |
| [Offering](../cards/offering.md) | +0.34 ±0.03 | (-0.002 ±0.002) | 212k |
| [Impervious](../cards/impervious.md) | +0.31 ±0.03 | +0.002 ±0.002 | 152k |
| [Entrench](../cards/entrench.md) | +0.30 ±0.05 | (-0.002 ±0.005) | 32k |
| [Barricade](../cards/barricade.md) | +0.25 ±0.03 | (+0.001 ±0.003) | 88k |
| [Sentinel](../cards/sentinel.md) | +0.20 ±0.04 | (+0.003 ±0.003) | 54k |
| [Exhume](../cards/exhume.md) | +0.18 ±0.03 | (-0.001 ±0.002) | 119k |
| [Fiend Fire](../cards/fiend-fire.md) | +0.18 ±0.03 | (-0.002 ±0.003) | 102k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Curse of the Bell | +0.47 ±0.07 | (+0.003 ±0.007) | 19k |
| Necronomicurse | +0.21 ±0.09 | (-0.002 ±0.009) | 8,939 |
| Parasite | (0.00 ±0.11) | (-0.001 ±0.006) | 6,953 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/the-guardian-event-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feed](../cards/feed.md) | -3.13 ±0.03 | (0.000 ±0.002) | 180k |
| Secret Technique | -1.43 ±0.10 | (+0.010 ±0.010) | 8,129 |
| Violence | -1.35 ±0.13 | (-0.002 ±0.012) | 5,845 |
| Thinking Ahead | -1.13 ±0.13 | (-0.004 ±0.016) | 5,812 |
| Bandage Up | -1.08 ±0.07 | (+0.004 ±0.005) | 20k |
| Apparition | -1.05 ±0.11 | (-0.001 ±0.006) | 7,311 |
| Madness | -1.03 ±0.08 | (-0.001 ±0.004) | 20k |
| Master of Strategy | -0.81 ±0.07 | (-0.001 ±0.005) | 19k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/the-guardian-event-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sozu](../relics/sozu.md) | -0.45 ±0.05 | (-0.001 ±0.004) | 34k |
| [Velvet Choker](../relics/velvet-choker.md) | -0.29 ±0.09 | (-0.002 ±0.008) | 12k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.26 ±0.03 | (0.000 ±0.002) | 110k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.24 ±0.06 | (-0.001 ±0.004) | 21k |
| [Ectoplasm](../relics/ectoplasm.md) | -0.16 ±0.13 | (-0.004 ±0.017) | 5,863 |
| [Toy Ornithopter](../relics/toy-ornithopter.md) | -0.16 ±0.04 | (+0.001 ±0.003) | 48k |
| [Busted Crown](../relics/busted-crown.md) | -0.13 ±0.10 | (-0.001 ±0.008) | 9,056 |
| [Peace Pipe](../relics/peace-pipe.md) | -0.12 ±0.06 | (+0.004 ±0.005) | 20k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-guardian-event-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Pantograph](../relics/pantograph.md) | +1.22 ±0.04 | (0.000 ±0.000) | 39k |
| [Calling Bell](../relics/calling-bell.md) | +0.45 ±0.06 | (+0.002 ±0.007) | 21k |
| [Tiny House](../relics/tiny-house.md) | +0.40 ±0.07 | (-0.001 ±0.005) | 17k |
| [Blood Vial](../relics/blood-vial.md) | +0.28 ±0.04 | (+0.001 ±0.003) | 47k |
| [Mango](../relics/mango.md) | +0.28 ±0.06 | (-0.001 ±0.004) | 22k |
| [Medical Kit](../relics/medical-kit.md) | +0.27 ±0.08 | (-0.002 ±0.008) | 12k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.24 ±0.05 | (-0.002 ±0.004) | 41k |
| [Pear](../relics/pear.md) | +0.23 ±0.05 | (+0.001 ±0.004) | 42k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/the-guardian-event-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -0.40 ±0.08 | (-0.001 ±0.005) | 11k |
| [Blood Potion](../potions/blood-potion.md) | -0.11 ±0.06 | (0.000 ±0.003) | 16k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-guardian-event-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Heart of Iron](../potions/heart-of-iron.md) | +0.43 ±0.07 | (-0.001 ±0.005) | 13k |
| [Skill Potion](../potions/skill-potion.md) | +0.38 ±0.05 | (-0.001 ±0.003) | 33k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.37 ±0.05 | (-0.001 ±0.003) | 26k |
| [Swift Potion](../potions/swift-potion.md) | +0.31 ±0.05 | (-0.001 ±0.003) | 37k |
| [Colorless Potion](../potions/colorless-potion.md) | +0.31 ±0.06 | (-0.001 ±0.004) | 21k |
| [Liquid Memories](../potions/liquid-memories.md) | +0.31 ±0.05 | (-0.001 ±0.003) | 35k |
| [Block Potion](../potions/block-potion.md) | +0.29 ±0.05 | (-0.001 ±0.003) | 26k |
| [Elixir](../potions/elixir.md) | +0.27 ±0.05 | (-0.001 ±0.004) | 29k |

</details>
