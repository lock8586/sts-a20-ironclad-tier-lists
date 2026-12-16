# 2 Fungi Beasts

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/2-fungi-beasts.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 64 of 68 overall, 11 of 14 among Act 1 hallway fights.

## The short answer

- **It kills <0.01 per 100 fights** at equal HP (0.01 as actually fought, 120 deaths in 1.8M fights).
- **It takes 4.0% of max HP** on average, over 3.6 turns. The AI drinks 0.06 potions per fight (6% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.20 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Bandage Up, [Feed](../cards/feed.md).
- **Goes with less HP lost (relics):** [Magic Flower](../relics/magic-flower.md), [Meat on the Bone](../relics/meat-on-the-bone.md), [Fossilized Helix](../relics/fossilized-helix.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Entrench](../cards/entrench.md) +1.1, [Rupture](../cards/rupture.md) +0.7, [Dark Embrace](../cards/dark-embrace.md) +0.7.

## HP going in

![HP going in](charts/2-fungi-beasts-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.20 | 3.0% | 0.04 | 57k |
| 35-59% | <0.01 | 3.2% | 0.05 | 320k |
| 60-84% | <0.01 | 3.6% | 0.07 | 715k |
| 85%+ | <0.01 | 4.7% | 0.05 | 722k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/2-fungi-beasts-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0 | 6.9% | 4.0 | 102k |
| 5 | <0.01 | 6.4% | 3.9 | 264k |
| 6 | 0.01 | 6.0% | 4.0 | 11k |
| 7 | 0.01 | 5.0% | 3.8 | 152k |
| 8 | 0.01 | 4.3% | 3.7 | 144k |
| 10 | 0.01 | 3.6% | 3.5 | 169k |
| 11 | 0.01 | 3.2% | 3.5 | 228k |
| 12 | 0.01 | 2.9% | 3.4 | 219k |
| 13 | 0.01 | 2.7% | 3.4 | 220k |
| 14 | 0.01 | 2.6% | 3.4 | 303k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/2-fungi-beasts-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | 13k | 0.7% |
| [Speed Potion](../potions/speed-potion.md) | 12k | 0.6% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 10k | 0.6% |
| [Explosive Potion](../potions/explosive-potion.md) | 7,559 | 0.4% |
| [Block Potion](../potions/block-potion.md) | 6,404 | 0.4% |
| [Blood Potion](../potions/blood-potion.md) | 5,738 | 0.3% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 5,620 | 0.3% |
| [Skill Potion](../potions/skill-potion.md) | 4,384 | 0.2% |

</details>

## Cards: tested in this fight

Real decks from the published games fought 2 Fungi Beasts twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/2-fungi-beasts-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +1.06 ±0.36 | (-0.100 ±0.200) | -0.40 ±0.38 | 1,000 |
| [Rupture](../cards/rupture.md) | +0.69 ±0.38 | 0.000 ±0.000 | (-0.39 ±0.40) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +0.67 ±0.34 | 0.000 ±0.000 | -0.42 ±0.36 | 1,000 |
| The Bomb | +0.66 ±0.41 | 0.000 ±0.000 | (+0.34 ±0.42) | 1,000 |
| [Corruption](../cards/corruption.md) | +0.62 ±0.36 | (+0.100 ±0.200) | (+0.20 ±0.35) | 1,000 |
| [Barricade](../cards/barricade.md) | +0.60 ±0.33 | 0.000 ±0.000 | -0.32 ±0.32 | 1,000 |
| [Demon Form](../cards/demon-form.md) | +0.59 ±0.35 | 0.000 ±0.000 | (+0.15 ±0.35) | 1,000 |
| Metamorphosis | +0.57 ±0.40 | (-0.100 ±0.347) | +1.23 ±0.43 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/2-fungi-beasts-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -6.27 ±0.54 | 0.000 ±0.000 | -0.67 ±0.42 | 1,000 |
| Bandage Up | -3.48 ±0.40 | 0.000 ±0.000 | (+0.29 ±0.37) | 1,000 |
| [Feed](../cards/feed.md) | -3.34 ±0.35 | 0.000 ±0.000 | (+0.13 ±0.36) | 1,000 |
| [Immolate](../cards/immolate.md) | -2.09 ±0.35 | 0.000 ±0.000 | +1.51 ±0.37 | 1,000 |
| Apotheosis | -1.63 ±0.40 | 0.000 ±0.000 | +2.29 ±0.40 | 1,000 |
| Dramatic Entrance | -1.58 ±0.34 | 0.000 ±0.000 | +2.06 ±0.36 | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | -1.23 ±0.36 | 0.000 ±0.000 | +1.18 ±0.39 | 1,000 |
| Dark Shackles | -1.19 ±0.33 | 0.000 ±0.000 | +1.15 ±0.35 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.43 ±0.35 | 0.000 ±0.000 | (-0.22 ±0.34) | 1,000 |
| [Bash](../cards/bash.md) | (+0.31 ±0.33) | 0.000 ±0.000 | (-0.07 ±0.34) | 1,000 |
| [Defend](../cards/defend.md) | (-0.12 ±0.36) | 0.000 ±0.000 | (+0.03 ±0.35) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +2.11 ±0.16 | (-0.007 ±0.023) | 5,395 |
| Doubt | +2.03 ±0.14 | +0.039 ±0.020 | 6,645 |
| Pain | +1.69 ±0.09 | (+0.008 ±0.010) | 17k |
| Clumsy | +0.24 ±0.11 | (+0.006 ±0.013) | 9,927 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/2-fungi-beasts-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Magic Flower](../relics/magic-flower.md) | -2.82 ±0.08 | (+0.004 ±0.011) | 19k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -2.23 ±0.06 | (-0.003 ±0.006) | 36k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.59 ±0.08 | (-0.006 ±0.011) | 19k |
| [Thread and Needle](../relics/thread-and-needle.md) | -1.51 ±0.08 | (-0.007 ±0.012) | 19k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.45 ±0.09 | (+0.003 ±0.013) | 19k |
| [Horn Cleat](../relics/horn-cleat.md) | -1.16 ±0.06 | (-0.004 ±0.008) | 38k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.14 ±0.08 | (-0.004 ±0.009) | 21k |
| [Akabeko](../relics/akabeko.md) | -1.02 ±0.05 | (-0.005 ±0.007) | 55k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-fungi-beasts-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Mango](../relics/mango.md) | +0.91 ±0.09 | (+0.004 ±0.012) | 18k |
| [Pear](../relics/pear.md) | +0.77 ±0.06 | (-0.001 ±0.009) | 35k |
| [Strawberry](../relics/strawberry.md) | +0.69 ±0.05 | (+0.005 ±0.008) | 48k |
| [Blood Vial](../relics/blood-vial.md) | +0.59 ±0.05 | (-0.002 ±0.007) | 50k |
| [Warped Tongs](../relics/warped-tongs.md) | +0.59 ±0.07 | (-0.001 ±0.007) | 31k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.55 ±0.05 | (+0.005 ±0.008) | 48k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +0.55 ±0.07 | (+0.008 ±0.012) | 32k |
| [Golden Idol](../relics/golden-idol.md) | +0.49 ±0.08 | (+0.009 ±0.015) | 20k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/2-fungi-beasts-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.92 ±0.06 | (-0.007 ±0.008) | 39k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.69 ±0.11 | (-0.007 ±0.017) | 10k |
| [Blood Potion](../potions/blood-potion.md) | -2.59 ±0.06 | (-0.001 ±0.003) | 30k |
| [Speed Potion](../potions/speed-potion.md) | -0.75 ±0.05 | (0.000 ±0.007) | 58k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.60 ±0.04 | -0.007 ±0.006 | 84k |
| [Block Potion](../potions/block-potion.md) | -0.53 ±0.04 | -0.007 ±0.006 | 70k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.23 ±0.04 | (-0.005 ±0.007) | 70k |
| [Fire Potion](../potions/fire-potion.md) | -0.17 ±0.04 | -0.006 ±0.005 | 92k |

</details>

**More HP lost with it**

![More HP lost with it](charts/2-fungi-beasts-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.30 ±0.04 | -0.006 ±0.006 | 86k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.26 ±0.06 | (-0.008 ±0.009) | 37k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.23 ±0.05 | (+0.006 ±0.008) | 45k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.20 ±0.05 | (+0.004 ±0.006) | 62k |
| [Strength Potion](../potions/strength-potion.md) | +0.19 ±0.04 | (0.000 ±0.005) | 85k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.18 ±0.10 | (-0.010 ±0.018) | 12k |
| [Elixir](../potions/elixir.md) | +0.15 ±0.04 | (-0.004 ±0.006) | 69k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.14 ±0.04 | (-0.003 ±0.006) | 82k |

</details>
