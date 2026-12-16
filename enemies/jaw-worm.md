# Jaw Worm

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/jaw-worm.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 61 of 68 overall, 8 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (<0.01 as actually fought, 75 deaths in 3.7M fights).
- **It takes 9.6% of max HP** on average, over 4.4 turns. The AI drinks 0.04 potions per fight (4% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.55 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** Dark Shackles, [Feed](../cards/feed.md), [Flame Barrier](../cards/flame-barrier.md).
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Anchor](../relics/anchor.md), [Thread and Needle](../relics/thread-and-needle.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Barricade](../cards/barricade.md) +2.6, [Entrench](../cards/entrench.md) +2.2, [Brutality](../cards/brutality.md) +2.0.

## HP going in

![HP going in](charts/jaw-worm-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.55 | 5.1% | 0.06 | 9,274 |
| 35-59% | <0.01 | 6.3% | 0.04 | 93k |
| 60-84% | <0.01 | 8.5% | 0.05 | 796k |
| 85%+ | <0.01 | 10.1% | 0.04 | 2.8M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/jaw-worm-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 1 | <0.01 | 12.7% | 4.8 | 1.3M |
| 2 | <0.01 | 9.6% | 4.4 | 778k |
| 3 | <0.01 | 8.3% | 4.2 | 704k |
| 4 | <0.01 | 7.4% | 4.1 | 585k |
| 5 | <0.01 | 6.8% | 4.0 | 296k |
| 6 | 0.02 | 6.3% | 4.0 | 4,738 |
| 7 | 0.01 | 5.4% | 3.7 | 45k |
| 8 | 0.02 | 4.7% | 3.5 | 28k |
| 10 | 0.03 | 4.0% | 3.3 | 20k |
| 11 | 0.02 | 3.6% | 3.2 | 19k |
| 12 | 0 | 3.3% | 3.1 | 9,254 |
| 13 | 0 | 3.1% | 3.1 | 5,080 |
| 14 | 0 | 2.9% | 3.0 | 3,383 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/jaw-worm-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Speed Potion](../potions/speed-potion.md) | 19k | 0.5% |
| [Regen Potion](../potions/regen-potion.md) | 16k | 0.4% |
| [Block Potion](../potions/block-potion.md) | 15k | 0.4% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 14k | 0.4% |
| [Blood Potion](../potions/blood-potion.md) | 13k | 0.4% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 13k | 0.3% |
| [Fire Potion](../potions/fire-potion.md) | 6,329 | 0.2% |
| [Explosive Potion](../potions/explosive-potion.md) | 6,264 | 0.2% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Jaw Worm twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/jaw-worm-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Barricade](../cards/barricade.md) | +2.55 ±0.51 | 0.000 ±0.000 | +1.22 ±0.54 | 1,000 |
| [Entrench](../cards/entrench.md) | +2.24 ±0.58 | 0.000 ±0.000 | +1.11 ±0.60 | 1,000 |
| [Brutality](../cards/brutality.md) | +2.05 ±0.56 | 0.000 ±0.000 | +0.83 ±0.57 | 1,000 |
| [Limit Break](../cards/limit-break.md) | +2.03 ±0.57 | 0.000 ±0.000 | +0.64 ±0.59 | 1,000 |
| [Rupture](../cards/rupture.md) | +1.96 ±0.58 | 0.000 ±0.000 | +0.66 ±0.61 | 1,000 |
| [Exhume](../cards/exhume.md) | +1.88 ±0.52 | 0.000 ±0.000 | +0.91 ±0.53 | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +1.80 ±0.49 | 0.000 ±0.000 | +1.07 ±0.51 | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +1.67 ±0.58 | 0.000 ±0.000 | +0.67 ±0.60 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/jaw-worm-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Dark Shackles | -3.33 ±0.52 | 0.000 ±0.000 | -1.52 ±0.52 | 1,000 |
| [Feed](../cards/feed.md) | -3.15 ±0.48 | 0.000 ±0.000 | +0.69 ±0.51 | 1,000 |
| [Flame Barrier](../cards/flame-barrier.md) | -2.94 ±0.50 | 0.000 ±0.000 | -1.92 ±0.50 | 1,000 |
| [Bludgeon](../cards/bludgeon.md) | -2.91 ±0.51 | 0.000 ±0.000 | -1.50 ±0.52 | 1,000 |
| Bandage Up | -2.82 ±0.47 | 0.000 ±0.000 | (-0.16 ±0.48) | 1,000 |
| [Immolate](../cards/immolate.md) | -2.82 ±0.50 | 0.000 ±0.000 | -0.64 ±0.51 | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -2.67 ±0.44 | 0.000 ±0.000 | -1.35 ±0.45 | 1,000 |
| [Armaments](../cards/armaments.md) | -2.59 ±0.52 | (-0.100 ±0.200) | -1.49 ±0.53 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | (+0.26 ±0.54) | 0.000 ±0.000 | (+0.08 ±0.55) | 1,000 |
| [Defend](../cards/defend.md) | (-0.44 ±0.49) | 0.000 ±0.000 | (-0.18 ±0.49) | 1,000 |
| [Bash](../cards/bash.md) | -1.06 ±0.56 | 0.000 ±0.000 | (-0.22 ±0.56) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +6.61 ±0.11 | +0.011 ±0.005 | 16k |
| Doubt | +5.92 ±0.08 | (+0.004 ±0.005) | 32k |
| Decay | +5.13 ±0.12 | (+0.006 ±0.007) | 14k |
| Pain | +4.51 ±0.08 | (+0.002 ±0.004) | 27k |
| Shame | +4.38 ±0.12 | (-0.001 ±0.006) | 12k |
| Normality | +2.88 ±0.13 | (-0.001 ±0.005) | 11k |
| Writhe | +2.53 ±0.12 | (-0.001 ±0.006) | 12k |
| Injury | +2.22 ±0.11 | (+0.005 ±0.006) | 16k |
| Parasite | +2.11 ±0.11 | (-0.001 ±0.005) | 16k |
| Clumsy | +0.56 ±0.09 | (+0.003 ±0.005) | 22k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/jaw-worm-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -4.08 ±0.17 | (-0.006 ±0.019) | 6,140 |
| [Anchor](../relics/anchor.md) | -3.94 ±0.12 | (-0.007 ±0.014) | 12k |
| [Thread and Needle](../relics/thread-and-needle.md) | -3.10 ±0.17 | (-0.004 ±0.016) | 6,376 |
| [Pocketwatch](../relics/pocketwatch.md) | -2.37 ±0.16 | (-0.004 ±0.014) | 7,447 |
| [Magic Flower](../relics/magic-flower.md) | -2.01 ±0.17 | (+0.011 ±0.017) | 6,384 |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -1.93 ±0.17 | (-0.005 ±0.018) | 6,357 |
| [War Paint](../relics/war-paint.md) | -1.73 ±0.12 | (+0.002 ±0.015) | 12k |
| [Oddly Smooth Stone](../relics/oddly-smooth-stone.md) | -1.69 ±0.12 | (-0.006 ±0.014) | 12k |

</details>

**More HP lost with it**

![More HP lost with it](charts/jaw-worm-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +0.93 ±0.13 | +0.020 ±0.017 | 11k |
| [Ginger](../relics/ginger.md) | +0.87 ±0.17 | (-0.006 ±0.019) | 6,251 |
| [Turnip](../relics/turnip.md) | +0.80 ±0.17 | (+0.009 ±0.022) | 6,147 |
| [Shovel](../relics/shovel.md) | +0.76 ±0.17 | (-0.009 ±0.023) | 6,327 |
| [Unceasing Top](../relics/unceasing-top.md) | +0.72 ±0.17 | (-0.007 ±0.020) | 6,251 |
| [Blood Vial](../relics/blood-vial.md) | +0.65 ±0.13 | (-0.005 ±0.013) | 11k |
| [Girya](../relics/girya.md) | +0.63 ±0.17 | (-0.008 ±0.022) | 6,342 |
| [Meal Ticket](../relics/meal-ticket.md) | +0.62 ±0.13 | (+0.003 ±0.014) | 12k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/jaw-worm-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -6.43 ±0.12 | (-0.003 ±0.009) | 13k |
| [Regen Potion](../potions/regen-potion.md) | -5.16 ±0.06 | (-0.003 ±0.005) | 46k |
| [Blood Potion](../potions/blood-potion.md) | -3.90 ±0.06 | (0.000 ±0.002) | 53k |
| [Block Potion](../potions/block-potion.md) | -2.55 ±0.05 | (-0.003 ±0.004) | 68k |
| [Speed Potion](../potions/speed-potion.md) | -2.07 ±0.06 | (-0.003 ±0.005) | 53k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -1.32 ±0.06 | (+0.001 ±0.005) | 56k |
| [Fire Potion](../potions/fire-potion.md) | -1.22 ±0.05 | (-0.003 ±0.004) | 84k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.15 ±0.05 | (-0.003 ±0.004) | 67k |

</details>
