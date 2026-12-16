# Looter

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/looter.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 65 of 68 overall, 12 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (0.01 as actually fought, 124 deaths in 1.8M fights).
- **It takes 4.9% of max HP** on average, over 3.4 turns. The AI drinks 0.07 potions per fight (7% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.22 per 100; at 85%+ it kills 0.
- **Cards that help most here (tested):** Bandage Up, [Reaper](../cards/reaper.md), [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Fossilized Helix](../relics/fossilized-helix.md), [Meat on the Bone](../relics/meat-on-the-bone.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Thunderclap](../cards/thunderclap.md) +0.9, [Searing Blow](../cards/searing-blow.md) +0.8, [Dark Embrace](../cards/dark-embrace.md) +0.8.

## HP going in

![HP going in](charts/looter-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.22 | 4.1% | 0.04 | 56k |
| 35-59% | 0 | 4.2% | 0.06 | 318k |
| 60-84% | 0 | 4.5% | 0.09 | 715k |
| 85%+ | 0 | 5.6% | 0.06 | 724k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/looter-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0 | 8.0% | 3.8 | 102k |
| 5 | 0 | 7.4% | 3.7 | 265k |
| 6 | 0 | 6.7% | 3.8 | 11k |
| 7 | <0.01 | 5.9% | 3.6 | 152k |
| 8 | 0.02 | 5.3% | 3.5 | 145k |
| 10 | 0.01 | 4.5% | 3.3 | 169k |
| 11 | 0.01 | 4.1% | 3.2 | 227k |
| 12 | 0.01 | 3.8% | 3.2 | 219k |
| 13 | 0.01 | 3.5% | 3.2 | 221k |
| 14 | 0.01 | 3.4% | 3.1 | 303k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/looter-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 15k | 0.8% |
| [Speed Potion](../potions/speed-potion.md) | 12k | 0.7% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 10k | 0.6% |
| [Block Potion](../potions/block-potion.md) | 8,693 | 0.5% |
| [Explosive Potion](../potions/explosive-potion.md) | 6,891 | 0.4% |
| [Blood Potion](../potions/blood-potion.md) | 6,146 | 0.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 6,063 | 0.3% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 5,638 | 0.3% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Looter twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/looter-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Thunderclap](../cards/thunderclap.md) | +0.89 ±0.35 | (0.000 ±0.283) | +0.85 ±0.34 | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.80 ±0.34 | 0.000 ±0.000 | (+0.10 ±0.32) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +0.78 ±0.35 | 0.000 ±0.000 | (-0.30 ±0.33) | 1,000 |
| The Bomb | +0.77 ±0.36 | 0.000 ±0.000 | +0.47 ±0.35 | 1,000 |
| [Combust](../cards/combust.md) | +0.75 ±0.33 | 0.000 ±0.000 | +0.62 ±0.32 | 1,000 |
| [Rupture](../cards/rupture.md) | +0.74 ±0.35 | 0.000 ±0.000 | (-0.33 ±0.34) | 1,000 |
| [Berserk](../cards/berserk.md) | +0.74 ±0.31 | 0.000 ±0.000 | (0.00 ±0.32) | 1,000 |
| [Evolve](../cards/evolve.md) | +0.70 ±0.35 | 0.000 ±0.000 | (+0.26 ±0.32) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/looter-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Bandage Up | -3.68 ±0.35 | (-0.100 ±0.200) | (+0.07 ±0.32) | 1,000 |
| [Reaper](../cards/reaper.md) | -2.82 ±0.38 | (+0.100 ±0.200) | +3.16 ±0.40 | 1,000 |
| [Feed](../cards/feed.md) | -2.58 ±0.33 | (-0.100 ±0.200) | +0.97 ±0.32 | 1,000 |
| Dark Shackles | -1.54 ±0.36 | 0.000 ±0.000 | +0.76 ±0.32 | 1,000 |
| [Power Through](../cards/power-through.md) | -1.40 ±0.33 | 0.000 ±0.000 | +0.77 ±0.32 | 1,000 |
| [Ghostly Armor](../cards/ghostly-armor.md) | -1.29 ±0.34 | 0.000 ±0.000 | (+0.27 ±0.32) | 1,000 |
| [Armaments](../cards/armaments.md) | -1.22 ±0.32 | 0.000 ±0.000 | +1.08 ±0.32 | 1,000 |
| Good Instincts | -1.19 ±0.34 | 0.000 ±0.000 | +0.70 ±0.31 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.90 ±0.31 | 0.000 ±0.000 | +0.31 ±0.30 | 1,000 |
| [Bash](../cards/bash.md) | +0.76 ±0.30 | 0.000 ±0.000 | +0.43 ±0.30 | 1,000 |
| [Defend](../cards/defend.md) | (-0.31 ±0.33) | 0.000 ±0.000 | (-0.18 ±0.32) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +2.48 ±0.14 | +0.085 ±0.027 | 5,304 |
| Pain | +1.93 ±0.08 | +0.013 ±0.012 | 16k |
| Doubt | +1.78 ±0.13 | (+0.008 ±0.021) | 6,392 |
| Clumsy | +0.12 ±0.10 | (+0.004 ±0.015) | 9,889 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/looter-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Magic Flower](../relics/magic-flower.md) | -2.71 ±0.07 | (+0.004 ±0.011) | 19k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -2.52 ±0.07 | (-0.007 ±0.012) | 19k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -2.17 ±0.06 | (-0.004 ±0.006) | 35k |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.06 ±0.07 | (-0.007 ±0.012) | 19k |
| [Anchor](../relics/anchor.md) | -2.00 ±0.05 | (-0.004 ±0.008) | 54k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.34 ±0.07 | (0.000 ±0.010) | 21k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.23 ±0.08 | (-0.004 ±0.014) | 19k |
| [Gambling Chip](../relics/gambling-chip.md) | -1.20 ±0.08 | (+0.003 ±0.013) | 19k |

</details>

**More HP lost with it**

![More HP lost with it](charts/looter-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Mango](../relics/mango.md) | +0.92 ±0.08 | (-0.007 ±0.013) | 18k |
| [Pear](../relics/pear.md) | +0.74 ±0.06 | (-0.001 ±0.009) | 34k |
| [Bottled Flame](../relics/bottled-flame.md) | +0.74 ±0.09 | (0.000 ±0.021) | 13k |
| [Golden Idol](../relics/golden-idol.md) | +0.73 ±0.07 | (-0.002 ±0.015) | 20k |
| [Warped Tongs](../relics/warped-tongs.md) | +0.69 ±0.06 | +0.011 ±0.008 | 31k |
| [Strawberry](../relics/strawberry.md) | +0.67 ±0.05 | (+0.002 ±0.008) | 48k |
| [Blood Vial](../relics/blood-vial.md) | +0.63 ±0.05 | (-0.005 ±0.007) | 50k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.61 ±0.05 | +0.013 ±0.009 | 48k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/looter-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.96 ±0.05 | (-0.007 ±0.008) | 39k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.47 ±0.10 | (-0.008 ±0.017) | 11k |
| [Blood Potion](../potions/blood-potion.md) | -2.78 ±0.05 | (-0.001 ±0.003) | 31k |
| [Block Potion](../potions/block-potion.md) | -0.81 ±0.04 | -0.007 ±0.006 | 70k |
| [Speed Potion](../potions/speed-potion.md) | -0.67 ±0.04 | (-0.006 ±0.007) | 58k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.29 ±0.04 | (-0.007 ±0.007) | 70k |
| [Fire Potion](../potions/fire-potion.md) | -0.28 ±0.03 | (-0.002 ±0.005) | 93k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.26 ±0.04 | (0.000 ±0.006) | 84k |

</details>

**More HP lost with it**

![More HP lost with it](charts/looter-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.26 ±0.04 | (-0.005 ±0.006) | 87k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.23 ±0.04 | (+0.002 ±0.006) | 62k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.21 ±0.05 | (-0.005 ±0.009) | 36k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.19 ±0.05 | +0.008 ±0.008 | 46k |
| [Strength Potion](../potions/strength-potion.md) | +0.18 ±0.04 | (-0.005 ±0.005) | 86k |
| [Elixir](../potions/elixir.md) | +0.17 ±0.04 | (0.000 ±0.007) | 69k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.17 ±0.04 | (-0.004 ±0.006) | 77k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.12 ±0.04 | (+0.004 ±0.006) | 81k |

</details>
