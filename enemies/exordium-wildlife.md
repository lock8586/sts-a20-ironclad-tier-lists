# Exordium Wildlife

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/exordium-wildlife.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 51 of 68 overall, 3 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (0.08 as actually fought, 1,137 deaths in 1.4M fights).
- **It takes 9.3% of max HP** on average, over 4.3 turns. The AI drinks 0.14 potions per fight (14% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.23 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Apotheosis, Bandage Up.
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Anchor](../relics/anchor.md), [Meat on the Bone](../relics/meat-on-the-bone.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Dual Wield](../cards/dual-wield.md) +1.6, [Dark Embrace](../cards/dark-embrace.md) +1.3, [Entrench](../cards/entrench.md) +1.2.

## HP going in

![HP going in](charts/exordium-wildlife-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.23 | 6.8% | 0.16 | 42k |
| 35-59% | 0.07 | 7.7% | 0.11 | 244k |
| 60-84% | 0.01 | 8.8% | 0.14 | 559k |
| 85%+ | <0.01 | 10.8% | 0.15 | 572k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/exordium-wildlife-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0.03 | 15.9% | 5.0 | 77k |
| 5 | 0.03 | 14.7% | 4.9 | 200k |
| 6 | 0.13 | 13.8% | 4.9 | 8,337 |
| 7 | 0.08 | 11.7% | 4.6 | 117k |
| 8 | 0.14 | 10.3% | 4.4 | 112k |
| 10 | 0.13 | 8.6% | 4.2 | 132k |
| 11 | 0.10 | 7.6% | 4.1 | 179k |
| 12 | 0.09 | 7.1% | 4.1 | 174k |
| 13 | 0.06 | 6.6% | 4.0 | 176k |
| 14 | 0.07 | 6.3% | 4.0 | 242k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/exordium-wildlife-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Speed Potion](../potions/speed-potion.md) | 18k | 1.3% |
| [Regen Potion](../potions/regen-potion.md) | 16k | 1.1% |
| [Block Potion](../potions/block-potion.md) | 15k | 1.1% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 15k | 1.0% |
| [Explosive Potion](../potions/explosive-potion.md) | 14k | 1.0% |
| [Fire Potion](../potions/fire-potion.md) | 12k | 0.8% |
| [Skill Potion](../potions/skill-potion.md) | 9,973 | 0.7% |
| [Blood Potion](../potions/blood-potion.md) | 9,469 | 0.7% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Exordium Wildlife twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/exordium-wildlife-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Dual Wield](../cards/dual-wield.md) | +1.56 ±0.53 | (+0.100 ±0.347) | (+0.49 ±0.52) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +1.30 ±0.52 | 0.000 ±0.000 | (+0.28 ±0.50) | 1,000 |
| [Entrench](../cards/entrench.md) | +1.15 ±0.53 | 0.000 ±0.000 | (-0.30 ±0.51) | 1,000 |
| [Rupture](../cards/rupture.md) | +0.98 ±0.58 | (+0.200 ±0.283) | (-0.06 ±0.55) | 1,000 |
| [Limit Break](../cards/limit-break.md) | +0.98 ±0.56 | +0.400 ±0.399 | (-0.12 ±0.53) | 1,000 |
| [Double Tap](../cards/double-tap.md) | +0.84 ±0.53 | (+0.100 ±0.200) | (+0.38 ±0.51) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.74 ±0.51 | (+0.100 ±0.200) | (+0.03 ±0.50) | 1,000 |
| [Berserk](../cards/berserk.md) | +0.61 ±0.52 | (+0.200 ±0.400) | (-0.15 ±0.49) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/exordium-wildlife-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -5.63 ±0.61 | (+0.200 ±0.283) | (+0.04 ±0.53) | 1,000 |
| Apotheosis | -4.37 ±0.63 | (-0.100 ±0.200) | -0.76 ±0.56 | 1,000 |
| Bandage Up | -3.73 ±0.55 | (+0.300 ±0.346) | (+0.01 ±0.52) | 1,000 |
| [Feed](../cards/feed.md) | -3.40 ±0.50 | -0.400 ±0.399 | (+0.07 ±0.48) | 1,000 |
| [Immolate](../cards/immolate.md) | -3.38 ±0.57 | (-0.200 ±0.400) | (+0.08 ±0.51) | 1,000 |
| Dramatic Entrance | -2.88 ±0.53 | (0.000 ±0.283) | +0.62 ±0.50 | 1,000 |
| Panic Button | -2.70 ±0.58 | 0.000 ±0.000 | -0.97 ±0.55 | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -2.55 ±0.51 | 0.000 ±0.000 | -0.70 ±0.47 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.61 ±0.48 | 0.000 ±0.000 | (-0.01 ±0.46) | 1,000 |
| [Bash](../cards/bash.md) | (+0.27 ±0.50) | (+0.100 ±0.200) | (-0.12 ±0.47) | 1,000 |
| [Defend](../cards/defend.md) | (+0.05 ±0.50) | (+0.200 ±0.283) | (+0.23 ±0.47) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Doubt | +3.18 ±0.28 | +0.299 ±0.079 | 5,035 |
| Pain | +1.84 ±0.17 | +0.070 ±0.040 | 13k |
| Clumsy | (0.00 ±0.23) | (+0.045 ±0.056) | 7,590 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/exordium-wildlife-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -3.13 ±0.16 | -0.046 ±0.041 | 15k |
| [Anchor](../relics/anchor.md) | -3.12 ±0.10 | -0.050 ±0.028 | 42k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -3.11 ±0.12 | (-0.005 ±0.024) | 28k |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.86 ±0.16 | -0.050 ±0.042 | 15k |
| [Magic Flower](../relics/magic-flower.md) | -2.59 ±0.16 | (+0.009 ±0.043) | 15k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.31 ±0.15 | (-0.029 ±0.034) | 17k |
| [Akabeko](../relics/akabeko.md) | -2.30 ±0.10 | -0.045 ±0.027 | 44k |
| [Brimstone](../relics/brimstone.md) | -2.02 ±0.17 | (-0.014 ±0.041) | 14k |

</details>

**More HP lost with it**

![More HP lost with it](charts/exordium-wildlife-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +1.69 ±0.16 | +0.112 ±0.057 | 16k |
| [Bottled Flame](../relics/bottled-flame.md) | +1.12 ±0.19 | (+0.073 ±0.074) | 11k |
| [Bottled Tornado](../relics/bottled-tornado.md) | +1.07 ±0.16 | +0.075 ±0.049 | 15k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +1.06 ±0.12 | (+0.015 ±0.043) | 25k |
| [Blood Vial](../relics/blood-vial.md) | +0.99 ±0.10 | (+0.003 ±0.027) | 39k |
| [Tiny Chest](../relics/tiny-chest.md) | +0.97 ±0.12 | +0.074 ±0.042 | 27k |
| [Regal Pillow](../relics/regal-pillow.md) | +0.96 ±0.11 | (+0.021 ±0.032) | 37k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.95 ±0.15 | +0.082 ±0.055 | 16k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/exordium-wildlife-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -7.55 ±0.22 | -0.086 ±0.064 | 8,183 |
| [Regen Potion](../potions/regen-potion.md) | -7.40 ±0.11 | -0.065 ±0.031 | 31k |
| [Blood Potion](../potions/blood-potion.md) | -5.56 ±0.13 | (-0.010 ±0.013) | 24k |
| [Block Potion](../potions/block-potion.md) | -2.49 ±0.09 | -0.061 ±0.024 | 55k |
| [Speed Potion](../potions/speed-potion.md) | -1.73 ±0.09 | (-0.020 ±0.027) | 46k |
| [Fire Potion](../potions/fire-potion.md) | -1.60 ±0.08 | -0.061 ±0.020 | 73k |
| [Explosive Potion](../potions/explosive-potion.md) | -1.54 ±0.08 | -0.057 ±0.022 | 66k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -1.16 ±0.09 | (-0.011 ±0.025) | 47k |

</details>

**More HP lost with it**

![More HP lost with it](charts/exordium-wildlife-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.69 ±0.08 | -0.039 ±0.022 | 67k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.60 ±0.09 | +0.027 ±0.025 | 49k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.57 ±0.11 | (+0.027 ±0.031) | 36k |
| [Elixir](../potions/elixir.md) | +0.51 ±0.09 | +0.037 ±0.025 | 54k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.49 ±0.08 | (+0.001 ±0.021) | 61k |
| [Strength Potion](../potions/strength-potion.md) | +0.42 ±0.08 | (-0.014 ±0.020) | 67k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.19 ±0.07 | -0.189 ±0.029 | 80k |
| [Weak Potion](../potions/weak-potion.md) | +0.17 ±0.08 | (-0.017 ±0.023) | 61k |

</details>
