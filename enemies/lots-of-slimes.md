# Lots of Slimes

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/lots-of-slimes.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 53 of 68 overall, 4 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (0.07 as actually fought, 633 deaths in 898k fights).
- **It takes 10.9% of max HP** on average, over 5.0 turns. The AI drinks 0.19 potions per fight (19% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.14 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), Dramatic Entrance, [Immolate](../cards/immolate.md).
- **Goes with less HP lost (relics):** [Gremlin Horn](../relics/gremlin-horn.md), [Horn Cleat](../relics/horn-cleat.md), [Mercury Hourglass](../relics/mercury-hourglass.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Explosive Potion](../potions/explosive-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Entrench](../cards/entrench.md) +1.6, [Berserk](../cards/berserk.md) +1.6, [Limit Break](../cards/limit-break.md) +1.5.

## HP going in

![HP going in](charts/lots-of-slimes-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.14 | 8.0% | 0.23 | 28k |
| 35-59% | 0.02 | 9.3% | 0.15 | 162k |
| 60-84% | 0 | 10.4% | 0.19 | 362k |
| 85%+ | <0.01 | 12.5% | 0.20 | 346k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/lots-of-slimes-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0.01 | 18.4% | 5.9 | 36k |
| 5 | 0.02 | 17.2% | 5.7 | 103k |
| 6 | 0.04 | 16.1% | 5.8 | 4,783 |
| 7 | 0.05 | 14.3% | 5.5 | 69k |
| 8 | 0.12 | 12.7% | 5.3 | 69k |
| 10 | 0.08 | 10.6% | 5.0 | 85k |
| 11 | 0.09 | 9.5% | 4.8 | 118k |
| 12 | 0.09 | 8.8% | 4.7 | 119k |
| 13 | 0.07 | 8.2% | 4.6 | 123k |
| 14 | 0.07 | 7.8% | 4.5 | 171k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/lots-of-slimes-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Explosive Potion](../potions/explosive-potion.md) | 28k | 3.1% |
| [Speed Potion](../potions/speed-potion.md) | 13k | 1.4% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 12k | 1.3% |
| [Regen Potion](../potions/regen-potion.md) | 12k | 1.3% |
| [Block Potion](../potions/block-potion.md) | 11k | 1.2% |
| [Fire Potion](../potions/fire-potion.md) | 9,047 | 1.0% |
| [Skill Potion](../potions/skill-potion.md) | 8,600 | 1.0% |
| [Energy Potion](../potions/energy-potion.md) | 8,425 | 0.9% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Lots of Slimes twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/lots-of-slimes-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Entrench](../cards/entrench.md) | +1.62 ±0.56 | (-0.100 ±0.200) | (+0.22 ±0.50) | 1,000 |
| [Berserk](../cards/berserk.md) | +1.59 ±0.55 | (+0.100 ±0.200) | +0.94 ±0.50 | 1,000 |
| [Limit Break](../cards/limit-break.md) | +1.50 ±0.58 | (+0.200 ±0.283) | (+0.47 ±0.52) | 1,000 |
| [Barricade](../cards/barricade.md) | +1.39 ±0.51 | 0.000 ±0.000 | +0.56 ±0.45 | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | +1.26 ±0.52 | (+0.100 ±0.200) | (+0.24 ±0.47) | 1,000 |
| [Rupture](../cards/rupture.md) | +1.18 ±0.54 | (-0.100 ±0.347) | (+0.16 ±0.51) | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +1.15 ±0.57 | 0.000 ±0.000 | (+0.03 ±0.52) | 1,000 |
| The Bomb | +1.06 ±0.57 | (+0.300 ±0.346) | +0.79 ±0.55 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/lots-of-slimes-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -11.73 ±0.78 | 0.000 ±0.000 | -6.73 ±0.61 | 1,000 |
| Dramatic Entrance | -9.24 ±0.58 | (-0.100 ±0.200) | -6.45 ±0.54 | 1,000 |
| [Immolate](../cards/immolate.md) | -6.42 ±0.58 | (-0.100 ±0.200) | -3.29 ±0.50 | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | -6.04 ±0.64 | 0.000 ±0.000 | -4.15 ±0.57 | 1,000 |
| [Feed](../cards/feed.md) | -5.03 ±0.49 | (-0.100 ±0.200) | -1.75 ±0.46 | 1,000 |
| Bandage Up | -3.72 ±0.58 | (-0.100 ±0.200) | (+0.02 ±0.53) | 1,000 |
| Apotheosis | -3.63 ±0.62 | (-0.100 ±0.200) | (+0.06 ±0.54) | 1,000 |
| [Cleave](../cards/cleave.md) | -3.09 ±0.60 | (-0.100 ±0.200) | -2.49 ±0.54 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bash](../cards/bash.md) | +0.85 ±0.51 | (+0.100 ±0.200) | +0.53 ±0.47 | 1,000 |
| [Strike](../cards/strike.md) | +0.61 ±0.52 | (+0.100 ±0.200) | (-0.02 ±0.48) | 1,000 |
| [Defend](../cards/defend.md) | (-0.13 ±0.53) | (+0.100 ±0.200) | (+0.02 ±0.48) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Pain | +2.41 ±0.21 | +0.119 ±0.049 | 8,327 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/lots-of-slimes-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Gremlin Horn](../relics/gremlin-horn.md) | -5.09 ±0.14 | -0.074 ±0.041 | 19k |
| [Horn Cleat](../relics/horn-cleat.md) | -3.73 ±0.14 | -0.049 ±0.037 | 20k |
| [Mercury Hourglass](../relics/mercury-hourglass.md) | -3.55 ±0.14 | -0.063 ±0.037 | 20k |
| [Thread and Needle](../relics/thread-and-needle.md) | -3.47 ±0.19 | -0.054 ±0.049 | 10k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -3.14 ±0.19 | (-0.017 ±0.046) | 10k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -3.13 ±0.14 | (-0.021 ±0.026) | 19k |
| [Anchor](../relics/anchor.md) | -3.03 ±0.12 | -0.048 ±0.033 | 29k |
| [Akabeko](../relics/akabeko.md) | -2.89 ±0.11 | -0.044 ±0.031 | 30k |

</details>

**More HP lost with it**

![More HP lost with it](charts/lots-of-slimes-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +2.18 ±0.19 | +0.150 ±0.065 | 10k |
| [Bottled Tornado](../relics/bottled-tornado.md) | +1.65 ±0.19 | (+0.053 ±0.057) | 10k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +1.46 ±0.15 | (+0.009 ±0.051) | 17k |
| [Tiny Chest](../relics/tiny-chest.md) | +1.38 ±0.15 | (+0.021 ±0.049) | 18k |
| [Unceasing Top](../relics/unceasing-top.md) | +1.36 ±0.20 | +0.111 ±0.064 | 9,600 |
| [Regal Pillow](../relics/regal-pillow.md) | +1.29 ±0.13 | (+0.032 ±0.038) | 24k |
| [Blood Vial](../relics/blood-vial.md) | +1.24 ±0.12 | (-0.010 ±0.030) | 26k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +1.22 ±0.19 | (+0.049 ±0.063) | 11k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/lots-of-slimes-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -8.80 ±0.14 | -0.064 ±0.037 | 20k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -8.79 ±0.27 | (-0.067 ±0.071) | 5,259 |
| [Explosive Potion](../potions/explosive-potion.md) | -7.46 ±0.10 | -0.074 ±0.026 | 43k |
| [Blood Potion](../potions/blood-potion.md) | -7.20 ±0.16 | (-0.008 ±0.015) | 14k |
| [Block Potion](../potions/block-potion.md) | -2.55 ±0.10 | -0.068 ±0.029 | 35k |
| [Speed Potion](../potions/speed-potion.md) | -1.89 ±0.12 | (+0.003 ±0.032) | 29k |
| [Fire Potion](../potions/fire-potion.md) | -1.69 ±0.09 | -0.063 ±0.024 | 46k |
| [Essence of Steel](../potions/essence-of-steel.md) | -1.33 ±0.13 | (-0.028 ±0.034) | 22k |

</details>

**More HP lost with it**

![More HP lost with it](charts/lots-of-slimes-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | +0.92 ±0.11 | +0.031 ±0.029 | 31k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.86 ±0.13 | (+0.002 ±0.036) | 23k |
| [Power Potion](../potions/power-potion.md) | +0.86 ±0.10 | -0.030 ±0.027 | 43k |
| [Weak Potion](../potions/weak-potion.md) | +0.84 ±0.10 | (-0.006 ±0.026) | 38k |
| [Elixir](../potions/elixir.md) | +0.73 ±0.11 | (+0.016 ±0.029) | 35k |
| [Strength Potion](../potions/strength-potion.md) | +0.73 ±0.10 | (-0.019 ±0.024) | 43k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.56 ±0.10 | -0.044 ±0.027 | 41k |
| [Fear Potion](../potions/fear-potion.md) | +0.48 ±0.10 | (-0.010 ±0.026) | 37k |

</details>
