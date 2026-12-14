# Blue Slaver

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/blue-slaver.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 62 of 68 overall, 9 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (0.02 as actually fought, 285 deaths in 1.8M fights).
- **It takes 6.5% of max HP** on average, over 4.2 turns. The AI drinks 0.08 potions per fight (8% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.52 per 100; at 85%+ it kills 0.
- **Goes with less HP lost (cards):** Bandage Up, [Reaper](../cards/reaper.md), [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Thread and Needle](../relics/thread-and-needle.md), [Magic Flower](../relics/magic-flower.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Whirlwind](../cards/whirlwind.md) +1.2, [Rupture](../cards/rupture.md) +1.1, [Dark Embrace](../cards/dark-embrace.md) +1.1.

## HP going in

![HP going in](charts/blue-slaver-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.52 | 5.3% | 0.06 | 55k |
| 35-59% | 0 | 5.5% | 0.07 | 314k |
| 60-84% | 0 | 6.1% | 0.10 | 714k |
| 85%+ | 0 | 7.5% | 0.08 | 734k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/blue-slaver-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0 | 11.1% | 5.0 | 103k |
| 5 | <0.01 | 10.1% | 4.9 | 266k |
| 6 | 0.01 | 9.0% | 5.0 | 11k |
| 7 | 0.01 | 8.0% | 4.5 | 153k |
| 8 | 0.03 | 7.1% | 4.3 | 145k |
| 10 | 0.03 | 6.0% | 4.1 | 169k |
| 11 | 0.02 | 5.4% | 3.9 | 229k |
| 12 | 0.02 | 5.0% | 3.9 | 219k |
| 13 | 0.02 | 4.6% | 3.8 | 220k |
| 14 | 0.02 | 4.4% | 3.8 | 303k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/blue-slaver-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 18k | 1.0% |
| [Speed Potion](../potions/speed-potion.md) | 16k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 11k | 0.6% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 11k | 0.6% |
| [Weak Potion](../potions/weak-potion.md) | 10k | 0.6% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 9,720 | 0.5% |
| [Blood Potion](../potions/blood-potion.md) | 8,647 | 0.5% |
| [Skill Potion](../potions/skill-potion.md) | 6,679 | 0.4% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/blue-slaver-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Whirlwind](../cards/whirlwind.md) | +1.18 ±0.05 | +0.010 ±0.010 | 75k |
| [Rupture](../cards/rupture.md) | +1.13 ±0.11 | (+0.004 ±0.025) | 13k |
| [Dark Embrace](../cards/dark-embrace.md) | +1.13 ±0.03 | +0.010 ±0.006 | 231k |
| [Thunderclap](../cards/thunderclap.md) | +1.06 ±0.06 | (+0.002 ±0.016) | 37k |
| [Limit Break](../cards/limit-break.md) | +1.02 ±0.10 | (+0.014 ±0.023) | 15k |
| Hand of Greed | +1.01 ±0.13 | +0.031 ±0.025 | 8,883 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.99 ±0.07 | (+0.002 ±0.018) | 29k |
| [Dual Wield](../cards/dual-wield.md) | +0.96 ±0.11 | (+0.021 ±0.026) | 12k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.00 ±0.17 | (+0.036 ±0.041) | 5,199 |
| Doubt | +2.32 ±0.15 | (+0.014 ±0.033) | 6,472 |
| Pain | +2.27 ±0.10 | +0.033 ±0.015 | 17k |
| Clumsy | +0.14 ±0.12 | (-0.014 ±0.023) | 9,911 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/blue-slaver-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Bandage Up | -2.45 ±0.09 | (-0.005 ±0.017) | 20k |
| [Reaper](../cards/reaper.md) | -1.94 ±0.04 | (+0.003 ±0.008) | 107k |
| [Feed](../cards/feed.md) | -1.76 ±0.04 | (+0.002 ±0.007) | 134k |
| [Shrug It Off](../cards/shrug-it-off.md) | -1.66 ±0.02 | -0.010 ±0.004 | 635k |
| [Metallicize](../cards/metallicize.md) | -1.20 ±0.03 | -0.008 ±0.006 | 209k |
| [Battle Trance](../cards/battle-trance.md) | -1.20 ±0.02 | -0.009 ±0.005 | 328k |
| [Armaments](../cards/armaments.md) | -1.05 ±0.02 | -0.007 ±0.004 | 536k |
| [Power Through](../cards/power-through.md) | -1.05 ±0.03 | -0.008 ±0.005 | 243k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/blue-slaver-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -3.29 ±0.09 | (-0.014 ±0.017) | 19k |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.85 ±0.09 | (-0.014 ±0.017) | 19k |
| [Magic Flower](../relics/magic-flower.md) | -2.76 ±0.09 | (-0.015 ±0.018) | 19k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -2.68 ±0.07 | (-0.008 ±0.010) | 36k |
| [Anchor](../relics/anchor.md) | -2.21 ±0.05 | -0.019 ±0.012 | 54k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.06 ±0.09 | (-0.001 ±0.014) | 21k |
| [Horn Cleat](../relics/horn-cleat.md) | -1.61 ±0.06 | (0.000 ±0.013) | 38k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.16 ±0.09 | (+0.001 ±0.021) | 19k |

</details>

**More HP lost with it**

![More HP lost with it](charts/blue-slaver-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +1.43 ±0.09 | +0.053 ±0.023 | 20k |
| [Bottled Flame](../relics/bottled-flame.md) | +0.89 ±0.11 | (+0.019 ±0.032) | 13k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +0.83 ±0.07 | +0.020 ±0.018 | 32k |
| [Mango](../relics/mango.md) | +0.79 ±0.09 | (0.000 ±0.019) | 18k |
| [Blood Vial](../relics/blood-vial.md) | +0.79 ±0.06 | (+0.001 ±0.011) | 50k |
| [Tiny Chest](../relics/tiny-chest.md) | +0.74 ±0.07 | (+0.013 ±0.018) | 34k |
| [Strawberry](../relics/strawberry.md) | +0.74 ±0.06 | (+0.002 ±0.013) | 48k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.73 ±0.09 | (+0.014 ±0.024) | 21k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/blue-slaver-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -6.50 ±0.06 | -0.016 ±0.013 | 40k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -4.91 ±0.12 | (-0.018 ±0.026) | 11k |
| [Blood Potion](../potions/blood-potion.md) | -3.91 ±0.07 | (-0.001 ±0.004) | 31k |
| [Block Potion](../potions/block-potion.md) | -1.15 ±0.05 | -0.016 ±0.010 | 71k |
| [Speed Potion](../potions/speed-potion.md) | -0.87 ±0.05 | (+0.003 ±0.011) | 58k |
| [Weak Potion](../potions/weak-potion.md) | -0.38 ±0.04 | (-0.007 ±0.009) | 79k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.36 ±0.05 | -0.014 ±0.010 | 71k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -0.35 ±0.05 | (+0.008 ±0.010) | 60k |

</details>

**More HP lost with it**

![More HP lost with it](charts/blue-slaver-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +0.33 ±0.05 | (+0.003 ±0.009) | 62k |
| [Power Potion](../potions/power-potion.md) | +0.32 ±0.04 | (-0.006 ±0.009) | 86k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.30 ±0.06 | (-0.004 ±0.012) | 46k |
| [Strength Potion](../potions/strength-potion.md) | +0.28 ±0.04 | (-0.007 ±0.008) | 85k |
| [Elixir](../potions/elixir.md) | +0.24 ±0.05 | (0.000 ±0.010) | 69k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.23 ±0.04 | (-0.003 ±0.009) | 82k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.23 ±0.07 | -0.019 ±0.014 | 37k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.22 ±0.11 | (-0.023 ±0.027) | 12k |

</details>
