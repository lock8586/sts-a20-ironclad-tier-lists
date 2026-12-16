# Large Slime

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/large-slime.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 54 of 68 overall, 5 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (0.06 as actually fought, 1,048 deaths in 1.7M fights).
- **It takes 9.4% of max HP** on average, over 5.5 turns. The AI drinks 0.14 potions per fight (13% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.78 per 100; at 85%+ it kills 0.
- **Cards that help most here (tested):** Apotheosis, [Reaper](../cards/reaper.md), [Immolate](../cards/immolate.md).
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Brimstone](../relics/brimstone.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Entrench](../cards/entrench.md) +2.1, [Rupture](../cards/rupture.md) +1.2, [Limit Break](../cards/limit-break.md) +0.9.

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

## Cards: tested in this fight

Real decks from the published games fought Large Slime twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/large-slime-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +2.10 ±0.58 | (+0.100 ±0.200) | +0.75 ±0.60 | 1,000 |
| [Rupture](../cards/rupture.md) | +1.17 ±0.60 | (-0.100 ±0.347) | (+0.14 ±0.60) | 1,000 |
| [Limit Break](../cards/limit-break.md) | +0.95 ±0.60 | (+0.100 ±0.200) | (-0.15 ±0.62) | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +0.92 ±0.62 | (-0.200 ±0.400) | (-0.22 ±0.62) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +0.86 ±0.56 | 0.000 ±0.000 | (-0.21 ±0.56) | 1,000 |
| [Barricade](../cards/barricade.md) | +0.83 ±0.52 | 0.000 ±0.000 | (-0.07 ±0.53) | 1,000 |
| [Brutality](../cards/brutality.md) | +0.80 ±0.56 | (-0.200 ±0.283) | (+0.32 ±0.56) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/large-slime-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -6.53 ±0.68 | 0.000 ±0.000 | -3.16 ±0.62 | 1,000 |
| [Reaper](../cards/reaper.md) | -5.20 ±0.64 | (+0.100 ±0.200) | (+0.52 ±0.59) | 1,000 |
| [Immolate](../cards/immolate.md) | -4.19 ±0.63 | 0.000 ±0.000 | -0.82 ±0.59 | 1,000 |
| [Bludgeon](../cards/bludgeon.md) | -3.90 ±0.64 | (-0.200 ±0.283) | -2.87 ±0.61 | 1,000 |
| [Carnage](../cards/carnage.md) | -3.81 ±0.65 | 0.000 ±0.000 | -2.30 ±0.64 | 1,000 |
| Bandage Up | -3.76 ±0.57 | (-0.100 ±0.347) | (-0.03 ±0.56) | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -3.40 ±0.58 | 0.000 ±0.000 | -1.64 ±0.55 | 1,000 |
| Metamorphosis | -3.33 ±0.73 | -0.500 ±0.446 | -3.11 ±0.70 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | (+0.21 ±0.56) | 0.000 ±0.000 | (-0.45 ±0.58) | 1,000 |
| [Defend](../cards/defend.md) | (-0.33 ±0.57) | 0.000 ±0.000 | (-0.20 ±0.58) | 1,000 |
| [Bash](../cards/bash.md) | -0.79 ±0.57 | 0.000 ±0.000 | -1.30 ±0.57 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Doubt | +3.89 ±0.26 | +0.162 ±0.067 | 5,727 |
| Pain | +1.83 ±0.16 | +0.035 ±0.032 | 15k |
| Clumsy | (-0.05 ±0.20) | (+0.014 ±0.043) | 9,038 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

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
