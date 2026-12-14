# 2 Louse

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/2-louse.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 66 of 68 overall, 13 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (<0.01 as actually fought, 16 deaths in 3.7M fights).
- **It takes 4.9% of max HP** on average, over 3.3 turns. The AI drinks 0.02 potions per fight (2% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.12 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), Bandage Up.
- **Goes with less HP lost (relics):** [Anchor](../relics/anchor.md), [Akabeko](../relics/akabeko.md), [Magic Flower](../relics/magic-flower.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Metamorphosis +1.9, Magnetism +1.8, Apotheosis +1.1.

## HP going in

![HP going in](charts/2-louse-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.12 | 3.0% | 0.03 | 12k |
| 35-59% | 0 | 3.7% | 0.03 | 128k |
| 60-84% | <0.01 | 4.4% | 0.03 | 923k |
| 85%+ | <0.01 | 5.2% | 0.02 | 2.7M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/2-louse-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 1 | 0 | 6.0% | 3.6 | 1.3M |
| 2 | <0.01 | 5.0% | 3.3 | 779k |
| 3 | <0.01 | 4.5% | 3.2 | 708k |
| 4 | <0.01 | 4.1% | 3.2 | 585k |
| 5 | <0.01 | 3.8% | 3.1 | 292k |
| 6 | 0.02 | 3.5% | 3.1 | 4,692 |
| 7 | <0.01 | 3.2% | 3.0 | 44k |
| 8 | 0 | 2.7% | 2.9 | 27k |
| 10 | 0 | 2.3% | 2.8 | 20k |
| 11 | 0.01 | 2.0% | 2.7 | 18k |
| 12 | 0 | 1.9% | 2.7 | 9,256 |
| 13 | 0 | 1.8% | 2.7 | 4,957 |
| 14 | 0 | 1.6% | 2.6 | 3,389 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/2-louse-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | 12k | 0.3% |
| [Speed Potion](../potions/speed-potion.md) | 11k | 0.3% |
| [Regen Potion](../potions/regen-potion.md) | 11k | 0.3% |
| [Explosive Potion](../potions/explosive-potion.md) | 9,426 | 0.3% |
| [Blood Potion](../potions/blood-potion.md) | 8,102 | 0.2% |
| [Block Potion](../potions/block-potion.md) | 6,242 | 0.2% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 4,958 | 0.1% |
| [Skill Potion](../potions/skill-potion.md) | 3,296 | 0.1% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/2-louse-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Metamorphosis | +1.94 ±0.11 | (-0.001 ±0.006) | 7,496 |
| Magnetism | +1.84 ±0.11 | (-0.001 ±0.007) | 7,763 |
| Apotheosis | +1.11 ±0.05 | (-0.001 ±0.002) | 39k |
| [Corruption](../cards/corruption.md) | +0.90 ±0.05 | (-0.001 ±0.002) | 42k |
| [Demon Form](../cards/demon-form.md) | +0.80 ±0.05 | (-0.001 ±0.003) | 36k |
| Purity | +0.77 ±0.11 | (0.000 ±0.004) | 6,878 |
| [Dark Embrace](../cards/dark-embrace.md) | +0.74 ±0.03 | (+0.001 ±0.002) | 103k |
| [Blood for Blood](../cards/blood-for-blood.md) | +0.69 ±0.03 | (0.000 ±0.001) | 124k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +3.32 ±0.07 | (0.000 ±0.003) | 16k |
| Pain | +2.57 ±0.06 | (0.000 ±0.002) | 27k |
| Decay | +1.98 ±0.08 | (0.000 ±0.003) | 14k |
| Shame | +1.14 ±0.08 | (0.000 ±0.003) | 12k |
| Doubt | +1.09 ±0.05 | (+0.003 ±0.003) | 32k |
| Writhe | +1.01 ±0.08 | +0.008 ±0.003 | 12k |
| Normality | +0.57 ±0.08 | (0.000 ±0.002) | 11k |
| Parasite | +0.41 ±0.07 | (0.000 ±0.003) | 16k |
| Injury | +0.39 ±0.07 | (0.000 ±0.003) | 16k |
| Clumsy | +0.08 ±0.06 | (0.000 ±0.002) | 22k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/2-louse-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -3.59 ±0.04 | (-0.001 ±0.002) | 58k |
| [Feed](../cards/feed.md) | -3.13 ±0.03 | (0.000 ±0.002) | 77k |
| Bandage Up | -2.55 ±0.06 | (-0.001 ±0.003) | 25k |
| [Power Through](../cards/power-through.md) | -1.09 ±0.03 | (-0.001 ±0.001) | 130k |
| [Immolate](../cards/immolate.md) | -1.05 ±0.04 | (0.000 ±0.002) | 60k |
| [Ghostly Armor](../cards/ghostly-armor.md) | -1.04 ±0.04 | (+0.001 ±0.002) | 59k |
| [Shrug It Off](../cards/shrug-it-off.md) | -1.01 ±0.02 | (-0.001 ±0.001) | 347k |
| [Impervious](../cards/impervious.md) | -0.99 ±0.04 | (+0.002 ±0.002) | 44k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/2-louse-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Anchor](../relics/anchor.md) | -1.99 ±0.08 | (-0.001 ±0.006) | 12k |
| [Akabeko](../relics/akabeko.md) | -1.94 ±0.08 | (-0.001 ±0.006) | 14k |
| [Magic Flower](../relics/magic-flower.md) | -1.48 ±0.12 | (-0.001 ±0.008) | 6,214 |
| [Toolbox](../relics/toolbox.md) | -1.16 ±0.09 | (-0.001 ±0.007) | 11k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -1.01 ±0.08 | (-0.001 ±0.006) | 15k |
| [Bag of Marbles](../relics/bag-of-marbles.md) | -0.90 ±0.08 | +0.007 ±0.006 | 13k |
| [Gambling Chip](../relics/gambling-chip.md) | -0.69 ±0.12 | (-0.001 ±0.007) | 6,191 |
| [Thread and Needle](../relics/thread-and-needle.md) | -0.68 ±0.12 | (-0.001 ±0.008) | 6,278 |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-louse-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Captain's Wheel](../relics/captain-s-wheel.md) | +1.05 ±0.12 | (-0.001 ±0.007) | 6,350 |
| [Mango](../relics/mango.md) | +0.97 ±0.12 | (-0.001 ±0.006) | 6,269 |
| [Blood Vial](../relics/blood-vial.md) | +0.89 ±0.09 | (-0.001 ±0.005) | 12k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.75 ±0.09 | +0.008 ±0.006 | 12k |
| [Peace Pipe](../relics/peace-pipe.md) | +0.69 ±0.12 | (-0.002 ±0.011) | 6,256 |
| [Unceasing Top](../relics/unceasing-top.md) | +0.66 ±0.12 | (-0.002 ±0.011) | 6,131 |
| [Calipers](../relics/calipers.md) | +0.66 ±0.12 | (-0.002 ±0.010) | 6,413 |
| [Girya](../relics/girya.md) | +0.65 ±0.12 | (-0.002 ±0.011) | 6,223 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/2-louse-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -3.75 ±0.04 | (+0.002 ±0.003) | 43k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.22 ±0.08 | (-0.001 ±0.005) | 13k |
| [Blood Potion](../potions/blood-potion.md) | -2.32 ±0.04 | (0.000 ±0.001) | 49k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.36 ±0.04 | (-0.001 ±0.002) | 68k |
| [Speed Potion](../potions/speed-potion.md) | -0.95 ±0.04 | (-0.001 ±0.002) | 51k |
| [Block Potion](../potions/block-potion.md) | -0.93 ±0.04 | (+0.001 ±0.002) | 67k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.50 ±0.04 | (-0.001 ±0.003) | 46k |
| [Snecko Oil](../potions/snecko-oil.md) | -0.39 ±0.06 | (-0.001 ±0.003) | 23k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-louse-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +0.11 ±0.05 | (+0.002 ±0.002) | 43k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.07 ±0.04 | (-0.001 ±0.003) | 59k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.07 ±0.05 | (-0.001 ±0.003) | 31k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.06 ±0.04 | (+0.002 ±0.002) | 46k |
| [Elixir](../potions/elixir.md) | +0.05 ±0.04 | (-0.001 ±0.002) | 43k |

</details>
