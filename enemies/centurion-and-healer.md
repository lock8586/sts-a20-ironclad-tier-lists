# Centurion and Healer

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/centurion-and-healer.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 2 hallway fight. Ranked 50 of 68 overall, 12 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.03 per 100 fights** at equal HP (0.05 as actually fought, 1,664 deaths in 3.2M fights).
- **It takes 8.0% of max HP** on average, over 6.2 turns. The AI drinks 0.14 potions per fight (13% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.89 per 100; at 85%+ it kills <0.01.
- **Goes with less HP lost (cards):** Bite, [Reaper](../cards/reaper.md), [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Bird-Faced Urn](../relics/bird-faced-urn.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Necronomicon](../relics/necronomicon.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Offering](../cards/offering.md) +1.2, [Barricade](../cards/barricade.md) +0.9, [Immolate](../cards/immolate.md) +0.8.

## HP going in

![HP going in](charts/centurion-and-healer-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.89 | 7.0% | 0.20 | 48k |
| 35-59% | 0.07 | 8.2% | 0.14 | 286k |
| 60-84% | <0.01 | 8.0% | 0.17 | 955k |
| 85%+ | <0.01 | 8.1% | 0.12 | 1.9M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/centurion-and-healer-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.06 | 10.4% | 6.2 | 133k |
| 21 | 0.06 | 10.1% | 6.2 | 326k |
| 22 | 0.08 | 9.7% | 6.2 | 447k |
| 23 | 0.09 | 9.4% | 6.5 | 28k |
| 24 | 0.04 | 8.9% | 6.3 | 303k |
| 25 | 0.09 | 8.4% | 6.3 | 254k |
| 27 | 0.06 | 7.5% | 6.2 | 280k |
| 28 | 0.04 | 7.1% | 6.2 | 343k |
| 29 | 0.03 | 6.8% | 6.1 | 330k |
| 30 | 0.03 | 6.5% | 6.2 | 328k |
| 31 | 0.04 | 6.4% | 6.1 | 421k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/centurion-and-healer-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 29k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 29k | 0.9% |
| [Speed Potion](../potions/speed-potion.md) | 28k | 0.9% |
| [Skill Potion](../potions/skill-potion.md) | 27k | 0.8% |
| [Swift Potion](../potions/swift-potion.md) | 23k | 0.7% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 22k | 0.7% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 21k | 0.7% |
| [Colorless Potion](../potions/colorless-potion.md) | 21k | 0.7% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/centurion-and-healer-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Offering](../cards/offering.md) | +1.16 ±0.02 | -0.018 ±0.005 | 952k |
| [Barricade](../cards/barricade.md) | +0.93 ±0.03 | (+0.001 ±0.008) | 330k |
| [Immolate](../cards/immolate.md) | +0.83 ±0.03 | +0.010 ±0.008 | 343k |
| [Fiend Fire](../cards/fiend-fire.md) | +0.78 ±0.03 | (+0.001 ±0.006) | 605k |
| [Corruption](../cards/corruption.md) | +0.76 ±0.02 | (+0.004 ±0.005) | 824k |
| [Entrench](../cards/entrench.md) | +0.76 ±0.06 | +0.022 ±0.014 | 102k |
| [Clash](../cards/clash.md) | +0.75 ±0.10 | +0.056 ±0.029 | 37k |
| [Juggernaut](../cards/juggernaut.md) | +0.73 ±0.04 | +0.011 ±0.009 | 224k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +4.63 ±0.23 | +0.144 ±0.061 | 6,373 |
| Decay | +3.20 ±0.13 | +0.207 ±0.046 | 27k |
| Writhe | +2.00 ±0.19 | +0.081 ±0.053 | 10k |
| Pain | +1.74 ±0.17 | +0.072 ±0.044 | 13k |
| Curse of the Bell | +1.60 ±0.08 | +0.053 ±0.022 | 64k |
| Shame | +1.49 ±0.24 | (+0.027 ±0.064) | 6,343 |
| Doubt | +1.18 ±0.27 | (+0.003 ±0.076) | 5,025 |
| Parasite | +0.96 ±0.24 | (+0.031 ±0.063) | 6,249 |
| Clumsy | +0.25 ±0.13 | (+0.009 ±0.031) | 20k |
| Necronomicurse | -1.89 ±0.10 | -0.051 ±0.029 | 45k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/centurion-and-healer-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Bite | -9.53 ±0.10 | +0.034 ±0.024 | 28k |
| [Reaper](../cards/reaper.md) | -6.04 ±0.02 | (-0.002 ±0.005) | 862k |
| [Feed](../cards/feed.md) | -2.94 ±0.02 | -0.014 ±0.005 | 1.0M |
| Bandage Up | -1.15 ±0.07 | (-0.007 ±0.016) | 71k |
| Apparition | -0.94 ±0.08 | +0.124 ±0.017 | 42k |
| [Inflame](../cards/inflame.md) | -0.78 ±0.03 | (+0.002 ±0.006) | 631k |
| [Demon Form](../cards/demon-form.md) | -0.67 ±0.03 | (+0.006 ±0.008) | 304k |
| [Limit Break](../cards/limit-break.md) | -0.63 ±0.05 | +0.014 ±0.014 | 119k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/centurion-and-healer-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.82 ±0.06 | (+0.001 ±0.014) | 93k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -1.69 ±0.07 | (-0.019 ±0.020) | 74k |
| [Necronomicon](../relics/necronomicon.md) | -1.43 ±0.10 | -0.039 ±0.027 | 46k |
| [Magic Flower](../relics/magic-flower.md) | -1.42 ±0.06 | (-0.011 ±0.012) | 93k |
| [Brimstone](../relics/brimstone.md) | -1.31 ±0.09 | (+0.006 ±0.024) | 46k |
| [Enchiridion](../relics/enchiridion.md) | -1.26 ±0.07 | -0.023 ±0.019 | 77k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.17 ±0.06 | -0.023 ±0.012 | 94k |
| [Velvet Choker](../relics/velvet-choker.md) | -1.14 ±0.07 | (-0.019 ±0.019) | 75k |

</details>

**More HP lost with it**

![More HP lost with it](charts/centurion-and-healer-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Tiny House](../relics/tiny-house.md) | +2.08 ±0.09 | +0.035 ±0.027 | 44k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +1.93 ±0.06 | +0.050 ±0.016 | 105k |
| [Sacred Bark](../relics/sacred-bark.md) | +1.66 ±0.23 | (+0.014 ±0.070) | 6,914 |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.55 ±0.10 | (+0.014 ±0.024) | 37k |
| [Calling Bell](../relics/calling-bell.md) | +1.54 ±0.07 | +0.049 ±0.021 | 71k |
| [Black Star](../relics/black-star.md) | +1.33 ±0.22 | (+0.011 ±0.054) | 7,496 |
| [Runic Cube](../relics/runic-cube.md) | +1.19 ±0.04 | (+0.008 ±0.010) | 241k |
| [Empty Cage](../relics/empty-cage.md) | +1.05 ±0.07 | (+0.010 ±0.020) | 70k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/centurion-and-healer-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.57 ±0.07 | -0.048 ±0.019 | 63k |
| [Blood Potion](../potions/blood-potion.md) | -3.45 ±0.06 | -0.012 ±0.009 | 61k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -1.30 ±0.15 | -0.061 ±0.039 | 15k |
| [Block Potion](../potions/block-potion.md) | -1.04 ±0.05 | -0.032 ±0.012 | 129k |
| [Speed Potion](../potions/speed-potion.md) | -0.70 ±0.06 | -0.024 ±0.016 | 81k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.23 ±0.07 | (-0.009 ±0.017) | 61k |
| [Skill Potion](../potions/skill-potion.md) | -0.22 ±0.04 | -0.042 ±0.011 | 167k |
| [Duplication Potion](../potions/duplication-potion.md) | -0.22 ±0.05 | -0.023 ±0.013 | 110k |

</details>

**More HP lost with it**

![More HP lost with it](charts/centurion-and-healer-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.75 ±0.05 | -0.027 ±0.012 | 167k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.50 ±0.07 | (-0.004 ±0.015) | 78k |
| [Strength Potion](../potions/strength-potion.md) | +0.40 ±0.05 | (-0.006 ±0.011) | 138k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.40 ±0.11 | -0.051 ±0.033 | 29k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.36 ±0.06 | (+0.010 ±0.015) | 89k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.28 ±0.06 | (+0.011 ±0.012) | 105k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.26 ±0.06 | -0.034 ±0.015 | 75k |
| [Attack Potion](../potions/attack-potion.md) | +0.25 ±0.04 | -0.030 ±0.009 | 237k |

</details>
