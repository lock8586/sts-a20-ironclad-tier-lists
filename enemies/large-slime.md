# Large Slime

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/large-slime.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 54 of 68 overall, 5 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (0.06 as actually fought, 1,048 deaths in 1.7M fights).
- **It takes 9.4% of max HP** on average, over 5.5 turns. The AI drinks 0.14 potions per fight (13% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.78 per 100; at 85%+ it kills 0.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), Bandage Up.
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Brimstone](../relics/brimstone.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Rupture](../cards/rupture.md) +1.9, [Entrench](../cards/entrench.md) +1.9, [Dark Embrace](../cards/dark-embrace.md) +1.7.

## HP going in

![HP going in](charts/large-slime-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 1.78 | 6.7% | 0.15 | 52k |
| 35-59% | 0.04 | 7.6% | 0.10 | 296k |
| 60-84% | <0.01 | 8.7% | 0.14 | 667k |
| 85%+ | 0 | 11.1% | 0.15 | 650k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/large-slime-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0.01 | 18.5% | 6.6 | 72k |
| 5 | 0.03 | 16.5% | 6.4 | 203k |
| 6 | 0.16 | 15.5% | 6.4 | 9,342 |
| 7 | 0.07 | 12.5% | 6.0 | 133k |
| 8 | 0.13 | 10.6% | 5.7 | 130k |
| 10 | 0.10 | 8.7% | 5.5 | 158k |
| 11 | 0.07 | 7.6% | 5.3 | 219k |
| 12 | 0.05 | 6.9% | 5.2 | 216k |
| 13 | 0.05 | 6.3% | 5.1 | 219k |
| 14 | 0.05 | 6.0% | 5.1 | 304k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/large-slime-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Speed Potion](../potions/speed-potion.md) | 22k | 1.3% |
| [Regen Potion](../potions/regen-potion.md) | 21k | 1.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 18k | 1.1% |
| [Block Potion](../potions/block-potion.md) | 17k | 1.0% |
| [Blood Potion](../potions/blood-potion.md) | 12k | 0.7% |
| [Fire Potion](../potions/fire-potion.md) | 12k | 0.7% |
| [Explosive Potion](../potions/explosive-potion.md) | 11k | 0.7% |
| [Skill Potion](../potions/skill-potion.md) | 10k | 0.6% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/large-slime-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Rupture](../cards/rupture.md) | +1.91 ±0.18 | +0.129 ±0.050 | 12k |
| [Entrench](../cards/entrench.md) | +1.87 ±0.21 | +0.087 ±0.060 | 8,498 |
| [Dark Embrace](../cards/dark-embrace.md) | +1.68 ±0.04 | +0.023 ±0.011 | 220k |
| [Dual Wield](../cards/dual-wield.md) | +1.49 ±0.18 | (0.000 ±0.052) | 11k |
| [Combust](../cards/combust.md) | +1.37 ±0.11 | (+0.005 ±0.029) | 33k |
| [Brutality](../cards/brutality.md) | +1.31 ±0.10 | (+0.001 ±0.025) | 35k |
| [Searing Blow](../cards/searing-blow.md) | +1.16 ±0.22 | (+0.036 ±0.059) | 7,667 |
| [Disarm](../cards/disarm.md) | +1.11 ±0.05 | +0.016 ±0.013 | 158k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Doubt | +3.89 ±0.26 | +0.162 ±0.067 | 5,727 |
| Pain | +1.83 ±0.16 | +0.035 ±0.032 | 15k |
| Clumsy | (-0.05 ±0.20) | (+0.014 ±0.043) | 9,038 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/large-slime-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.10 ±0.06 | (-0.001 ±0.015) | 103k |
| [Feed](../cards/feed.md) | -2.18 ±0.06 | -0.024 ±0.014 | 129k |
| Bandage Up | -1.91 ±0.14 | (-0.011 ±0.034) | 19k |
| [Fiend Fire](../cards/fiend-fire.md) | -1.65 ±0.07 | -0.034 ±0.016 | 92k |
| [Battle Trance](../cards/battle-trance.md) | -1.62 ±0.04 | -0.030 ±0.009 | 308k |
| [Bludgeon](../cards/bludgeon.md) | -1.44 ±0.09 | -0.032 ±0.024 | 48k |
| Apotheosis | -1.37 ±0.10 | (+0.001 ±0.020) | 39k |
| [Immolate](../cards/immolate.md) | -1.36 ±0.07 | -0.025 ±0.017 | 76k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/large-slime-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -4.37 ±0.14 | -0.046 ±0.033 | 19k |
| [Brimstone](../relics/brimstone.md) | -4.04 ±0.15 | -0.043 ±0.034 | 16k |
| [Pocketwatch](../relics/pocketwatch.md) | -3.27 ±0.14 | (-0.025 ±0.026) | 20k |
| [Thread and Needle](../relics/thread-and-needle.md) | -3.07 ±0.14 | -0.050 ±0.034 | 19k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -3.06 ±0.11 | (-0.018 ±0.018) | 35k |
| [Magic Flower](../relics/magic-flower.md) | -2.68 ±0.14 | (-0.009 ±0.034) | 19k |
| [Dead Branch](../relics/dead-branch.md) | -2.09 ±0.14 | (+0.015 ±0.023) | 21k |
| [Horn Cleat](../relics/horn-cleat.md) | -1.99 ±0.10 | (-0.019 ±0.024) | 37k |

</details>

**More HP lost with it**

![More HP lost with it](charts/large-slime-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +2.06 ±0.14 | +0.083 ±0.045 | 19k |
| [Tiny Chest](../relics/tiny-chest.md) | +1.02 ±0.11 | +0.042 ±0.033 | 33k |
| [Regal Pillow](../relics/regal-pillow.md) | +1.02 ±0.09 | +0.032 ±0.025 | 45k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +1.01 ±0.11 | (+0.005 ±0.034) | 31k |
| [Blood Vial](../relics/blood-vial.md) | +0.92 ±0.09 | (+0.001 ±0.021) | 48k |
| [Bottled Flame](../relics/bottled-flame.md) | +0.89 ±0.17 | (+0.038 ±0.058) | 13k |
| [Potion Belt](../relics/potion-belt.md) | +0.88 ±0.09 | (-0.011 ±0.025) | 48k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.88 ±0.09 | (+0.015 ±0.023) | 47k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/large-slime-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -8.42 ±0.10 | -0.053 ±0.026 | 36k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -7.51 ±0.20 | -0.072 ±0.053 | 9,855 |
| [Blood Potion](../potions/blood-potion.md) | -6.41 ±0.12 | (-0.007 ±0.010) | 27k |
| [Block Potion](../potions/block-potion.md) | -2.29 ±0.08 | -0.059 ±0.020 | 65k |
| [Speed Potion](../potions/speed-potion.md) | -1.85 ±0.09 | (-0.019 ±0.023) | 53k |
| [Fire Potion](../potions/fire-potion.md) | -1.29 ±0.07 | -0.055 ±0.016 | 86k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -1.24 ±0.08 | (-0.015 ±0.020) | 55k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.95 ±0.07 | -0.032 ±0.018 | 77k |

</details>

**More HP lost with it**

![More HP lost with it](charts/large-slime-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.65 ±0.07 | -0.024 ±0.018 | 80k |
| [Strength Potion](../potions/strength-potion.md) | +0.55 ±0.07 | -0.021 ±0.016 | 79k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.55 ±0.09 | (+0.018 ±0.025) | 43k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.45 ±0.07 | (+0.017 ±0.017) | 73k |
| [Elixir](../potions/elixir.md) | +0.43 ±0.08 | (+0.016 ±0.020) | 64k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.33 ±0.08 | (+0.016 ±0.020) | 57k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.24 ±0.07 | -0.037 ±0.018 | 75k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.14 ±0.06 | -0.151 ±0.024 | 95k |

</details>
