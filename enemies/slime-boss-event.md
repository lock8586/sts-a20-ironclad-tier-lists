# Slime Boss (event fight)

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/slime-boss-event.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 event fight. Ranked 60 of 68 overall, 3 of 4 among Act 3 event fights.

**Starts from:** [Mind Bloom](../events/mind-bloom.md).

## The short answer

- **It kills 0.01 per 100 fights** at equal HP (<0.01 as actually fought, 4 deaths in 431k fights).
- **It takes 4.3% of max HP** on average, over 5.8 turns. The AI drinks 0.14 potions per fight (13% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.70 per 100; at 85%+ it kills 0.
- **Goes with less HP lost (cards):** [Feed](../cards/feed.md), Apparition, [Dual Wield](../cards/dual-wield.md).
- **Goes with less HP lost (relics):** [Sozu](../relics/sozu.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Pandora's Box](../relics/pandora-s-box.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Liquid Bronze](../potions/liquid-bronze.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Defend](../cards/defend.md) +0.5, [Corruption](../cards/corruption.md) +0.5, [Impervious](../cards/impervious.md) +0.5.

## HP going in

![HP going in](charts/slime-boss-event-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.70 | 2.1% | 0.07 | 569 |
| 35-59% | 0 | 2.4% | 0.09 | 4,270 |
| 60-84% | 0 | 2.0% | 0.14 | 33k |
| 85%+ | 0 | 4.5% | 0.14 | 394k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/slime-boss-event-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 36 | 0 | 4.7% | 5.7 | 70k |
| 37 | <0.01 | 4.5% | 5.8 | 64k |
| 38 | <0.01 | 4.4% | 5.8 | 57k |
| 39 | 0 | 4.4% | 5.9 | 53k |
| 41 | <0.01 | 4.1% | 5.9 | 24k |
| 42 | 0 | 4.1% | 5.9 | 21k |
| 44 | 0 | 4.1% | 6.0 | 26k |
| 45 | <0.01 | 4.0% | 5.9 | 32k |
| 46 | 0 | 3.9% | 5.9 | 30k |
| 47 | 0 | 3.9% | 5.9 | 29k |
| 48 | 0 | 4.0% | 5.7 | 25k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/slime-boss-event-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Colorless Potion](../potions/colorless-potion.md) | 4,390 | 1.0% |
| [Fear Potion](../potions/fear-potion.md) | 3,589 | 0.8% |
| [Skill Potion](../potions/skill-potion.md) | 3,417 | 0.8% |
| [Swift Potion](../potions/swift-potion.md) | 3,414 | 0.8% |
| [Attack Potion](../potions/attack-potion.md) | 3,390 | 0.8% |
| [Regen Potion](../potions/regen-potion.md) | 3,200 | 0.7% |
| [Power Potion](../potions/power-potion.md) | 3,191 | 0.7% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 2,926 | 0.7% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/slime-boss-event-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Defend](../cards/defend.md) | +0.54 ±0.04 | (-0.002 ±0.002) | 348k |
| [Corruption](../cards/corruption.md) | +0.51 ±0.03 | (+0.001 ±0.002) | 155k |
| [Impervious](../cards/impervious.md) | +0.49 ±0.03 | (-0.001 ±0.002) | 151k |
| [Offering](../cards/offering.md) | +0.46 ±0.03 | (0.000 ±0.002) | 212k |
| [Barricade](../cards/barricade.md) | +0.36 ±0.04 | (+0.001 ±0.002) | 88k |
| [Entrench](../cards/entrench.md) | +0.34 ±0.06 | (+0.002 ±0.004) | 32k |
| [Strike](../cards/strike.md) | +0.28 ±0.03 | (0.000 ±0.002) | 218k |
| [Shrug It Off](../cards/shrug-it-off.md) | +0.26 ±0.03 | -0.002 ±0.002 | 328k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Curse of the Bell | +0.61 ±0.07 | (-0.001 ±0.005) | 18k |
| Necronomicurse | +0.27 ±0.10 | (-0.001 ±0.006) | 8,865 |
| Parasite | -0.19 ±0.12 | (0.000 ±0.000) | 6,976 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/slime-boss-event-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feed](../cards/feed.md) | -4.53 ±0.03 | (0.000 ±0.002) | 179k |
| Apparition | -1.52 ±0.12 | (-0.002 ±0.009) | 7,267 |
| [Dual Wield](../cards/dual-wield.md) | -1.48 ±0.06 | (-0.001 ±0.003) | 24k |
| Secret Technique | -1.26 ±0.11 | (-0.001 ±0.007) | 8,339 |
| Thinking Ahead | -1.10 ±0.13 | (-0.002 ±0.011) | 5,866 |
| Violence | -1.01 ±0.14 | (-0.001 ±0.007) | 5,727 |
| Bandage Up | -0.89 ±0.07 | (-0.001 ±0.005) | 20k |
| [Exhume](../cards/exhume.md) | -0.78 ±0.03 | +0.003 ±0.002 | 119k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/slime-boss-event-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sozu](../relics/sozu.md) | -0.71 ±0.05 | +0.006 ±0.003 | 34k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -0.63 ±0.07 | (-0.001 ±0.004) | 20k |
| [Pandora's Box](../relics/pandora-s-box.md) | -0.54 ±0.04 | (+0.002 ±0.002) | 82k |
| [Dead Branch](../relics/dead-branch.md) | -0.40 ±0.06 | (0.000 ±0.003) | 24k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.24 ±0.07 | (0.000 ±0.003) | 21k |
| [Ectoplasm](../relics/ectoplasm.md) | -0.21 ±0.13 | (-0.001 ±0.009) | 6,089 |
| [Velvet Choker](../relics/velvet-choker.md) | -0.21 ±0.09 | (-0.003 ±0.010) | 12k |
| [Busted Crown](../relics/busted-crown.md) | -0.19 ±0.11 | (-0.001 ±0.006) | 8,885 |

</details>

**More HP lost with it**

![More HP lost with it](charts/slime-boss-event-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Pantograph](../relics/pantograph.md) | +1.25 ±0.05 | (0.000 ±0.000) | 39k |
| [Calling Bell](../relics/calling-bell.md) | +0.57 ±0.07 | (-0.002 ±0.005) | 21k |
| [Tiny House](../relics/tiny-house.md) | +0.48 ±0.08 | (-0.001 ±0.005) | 16k |
| [Medical Kit](../relics/medical-kit.md) | +0.47 ±0.09 | (-0.001 ±0.007) | 12k |
| [Mango](../relics/mango.md) | +0.42 ±0.07 | (-0.001 ±0.004) | 22k |
| [Pear](../relics/pear.md) | +0.32 ±0.05 | (-0.001 ±0.003) | 41k |
| [Blood Vial](../relics/blood-vial.md) | +0.31 ±0.05 | (-0.001 ±0.002) | 47k |
| [Snecko Eye](../relics/snecko-eye.md) | +0.30 ±0.05 | (-0.001 ±0.003) | 44k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/slime-boss-event-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -0.18 ±0.09 | (0.000 ±0.004) | 11k |
| [Liquid Bronze](../potions/liquid-bronze.md) | -0.13 ±0.09 | (0.000 ±0.002) | 12k |

</details>

**More HP lost with it**

![More HP lost with it](charts/slime-boss-event-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.69 ±0.06 | (-0.001 ±0.003) | 26k |
| [Skill Potion](../potions/skill-potion.md) | +0.59 ±0.05 | +0.003 ±0.002 | 33k |
| [Block Potion](../potions/block-potion.md) | +0.59 ±0.06 | (-0.001 ±0.004) | 25k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.58 ±0.08 | (0.000 ±0.004) | 13k |
| [Swift Potion](../potions/swift-potion.md) | +0.55 ±0.05 | (-0.001 ±0.003) | 37k |
| [Colorless Potion](../potions/colorless-potion.md) | +0.53 ±0.06 | (0.000 ±0.002) | 22k |
| [Liquid Memories](../potions/liquid-memories.md) | +0.49 ±0.05 | (0.000 ±0.002) | 35k |
| [Distilled Chaos](../potions/distilled-chaos.md) | +0.46 ±0.05 | (-0.001 ±0.003) | 36k |

</details>
