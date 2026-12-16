# Shell Parasite

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/shell-parasite.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 42 of 68 overall, 9 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.06 per 100 fights** at equal HP (0.02 as actually fought, 391 deaths in 2.0M fights).
- **It takes 14.0% of max HP** on average, over 5.2 turns. The AI drinks 0.30 potions per fight (28% of fights use one or more).
- **HP going in:** under 35% HP it kills 5.47 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** Apotheosis, [Reaper](../cards/reaper.md), [Armaments](../cards/armaments.md).
- **Goes with less HP lost (relics):** [Fossilized Helix](../relics/fossilized-helix.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Anchor](../relics/anchor.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +2.0, [Heavy Blade](../cards/heavy-blade.md) +1.7, [Perfected Strike](../cards/perfected-strike.md) +1.6.

## HP going in

![HP going in](charts/shell-parasite-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 5.47 | 10.9% | 0.39 | 4,551 |
| 35-59% | 0.21 | 13.8% | 0.24 | 47k |
| 60-84% | 0.01 | 15.4% | 0.28 | 431k |
| 85%+ | <0.01 | 13.6% | 0.31 | 1.5M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/shell-parasite-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 18 | <0.01 | 14.9% | 5.2 | 983k |
| 19 | 0.03 | 13.9% | 5.1 | 367k |
| 20 | 0.03 | 13.3% | 5.2 | 293k |
| 21 | 0.04 | 12.7% | 5.2 | 180k |
| 22 | 0.05 | 12.1% | 5.3 | 88k |
| 23 | 0.15 | 11.6% | 5.6 | 2,005 |
| 24 | 0.09 | 11.0% | 5.3 | 19k |
| 25 | 0.10 | 10.5% | 5.1 | 12k |
| 27 | 0.09 | 9.3% | 4.9 | 7,785 |
| 28 | 0.06 | 8.6% | 4.7 | 7,021 |
| 29 | 0.09 | 8.2% | 4.7 | 3,436 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/shell-parasite-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Weak Potion](../potions/weak-potion.md) | 44k | 2.2% |
| [Block Potion](../potions/block-potion.md) | 42k | 2.1% |
| [Skill Potion](../potions/skill-potion.md) | 38k | 1.9% |
| [Swift Potion](../potions/swift-potion.md) | 34k | 1.7% |
| [Speed Potion](../potions/speed-potion.md) | 30k | 1.5% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 30k | 1.5% |
| [Regen Potion](../potions/regen-potion.md) | 27k | 1.4% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 27k | 1.4% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Shell Parasite twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/shell-parasite-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +2.00 ±0.73 | (+0.100 ±0.200) | +0.73 ±0.70 | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +1.65 ±0.64 | (+0.100 ±0.200) | +0.71 ±0.62 | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.60 ±0.68 | (-0.200 ±0.283) | (+0.25 ±0.66) | 1,000 |
| [Combust](../cards/combust.md) | +1.53 ±0.63 | 0.000 ±0.000 | (+0.51 ±0.60) | 1,000 |
| [Cleave](../cards/cleave.md) | +1.45 ±0.65 | 0.000 ±0.000 | (+0.61 ±0.63) | 1,000 |
| Hand of Greed | +1.42 ±0.63 | 0.000 ±0.000 | +1.55 ±0.59 | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +1.35 ±0.65 | 0.000 ±0.000 | +0.68 ±0.64 | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | +1.30 ±0.64 | (-0.100 ±0.200) | +2.05 ±0.65 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/shell-parasite-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -5.99 ±0.72 | 0.000 ±0.000 | -1.53 ±0.66 | 1,000 |
| [Reaper](../cards/reaper.md) | -4.49 ±0.70 | 0.000 ±0.000 | -1.17 ±0.62 | 1,000 |
| [Armaments](../cards/armaments.md) | -4.20 ±0.66 | 0.000 ±0.000 | -2.32 ±0.63 | 1,000 |
| Bandage Up | -3.92 ±0.64 | 0.000 ±0.000 | -1.15 ±0.62 | 1,000 |
| Master of Strategy | -3.02 ±0.65 | 0.000 ±0.000 | (-0.54 ±0.62) | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -3.01 ±0.64 | 0.000 ±0.000 | (-0.22 ±0.60) | 1,000 |
| [Power Through](../cards/power-through.md) | -3.01 ±0.64 | 0.000 ±0.000 | -1.15 ±0.60 | 1,000 |
| [Flame Barrier](../cards/flame-barrier.md) | -3.00 ±0.63 | 0.000 ±0.000 | -0.99 ±0.58 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.74 ±0.57 | (+0.100 ±0.200) | (+0.40 ±0.56) | 1,000 |
| [Bash](../cards/bash.md) | +0.71 ±0.60 | 0.000 ±0.000 | (-0.13 ±0.56) | 1,000 |
| [Defend](../cards/defend.md) | (+0.07 ±0.60) | (+0.100 ±0.200) | -0.65 ±0.58 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +5.26 ±0.22 | +0.080 ±0.052 | 9,519 |
| Curse of the Bell | +3.68 ±0.10 | +0.024 ±0.017 | 43k |
| Pain | +3.09 ±0.18 | (0.000 ±0.025) | 13k |
| Doubt | +2.39 ±0.28 | (+0.034 ±0.040) | 5,350 |
| Clumsy | (+0.01 ±0.19) | (+0.006 ±0.026) | 11k |
| Necronomicurse | -3.39 ±0.27 | -0.153 ±0.096 | 8,913 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/shell-parasite-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fossilized Helix](../relics/fossilized-helix.md) | -5.03 ±0.10 | (-0.010 ±0.011) | 43k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -4.79 ±0.27 | (+0.064 ±0.077) | 8,821 |
| [Anchor](../relics/anchor.md) | -3.71 ±0.06 | -0.012 ±0.008 | 122k |
| [Thread and Needle](../relics/thread-and-needle.md) | -3.47 ±0.10 | (-0.008 ±0.011) | 43k |
| [Snecko Eye](../relics/snecko-eye.md) | -2.55 ±0.08 | (-0.004 ±0.013) | 69k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.53 ±0.09 | (-0.007 ±0.007) | 47k |
| [Dead Branch](../relics/dead-branch.md) | -2.23 ±0.09 | (-0.003 ±0.008) | 47k |
| [Gambling Chip](../relics/gambling-chip.md) | -2.22 ±0.10 | (-0.006 ±0.012) | 43k |

</details>

**More HP lost with it**

![More HP lost with it](charts/shell-parasite-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Calling Bell](../relics/calling-bell.md) | +2.35 ±0.14 | +0.047 ±0.032 | 24k |
| [Tiny House](../relics/tiny-house.md) | +2.19 ±0.17 | (-0.020 ±0.032) | 15k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.17 ±0.11 | +0.025 ±0.022 | 39k |
| [Golden Idol](../relics/golden-idol.md) | +1.99 ±0.14 | +0.068 ±0.024 | 24k |
| [Bottled Flame](../relics/bottled-flame.md) | +1.85 ±0.11 | (+0.007 ±0.018) | 37k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.67 ±0.19 | (-0.015 ±0.027) | 12k |
| [Blood Vial](../relics/blood-vial.md) | +1.56 ±0.06 | (+0.006 ±0.008) | 116k |
| [Meal Ticket](../relics/meal-ticket.md) | +1.44 ±0.06 | +0.016 ±0.008 | 116k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/shell-parasite-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -9.57 ±0.18 | -0.030 ±0.029 | 13k |
| [Blood Potion](../potions/blood-potion.md) | -6.69 ±0.09 | (-0.004 ±0.006) | 44k |
| [Regen Potion](../potions/regen-potion.md) | -6.68 ±0.10 | -0.018 ±0.014 | 41k |
| [Block Potion](../potions/block-potion.md) | -3.39 ±0.07 | -0.018 ±0.009 | 90k |
| [Heart of Iron](../potions/heart-of-iron.md) | -3.01 ±0.09 | -0.015 ±0.011 | 52k |
| [Essence of Steel](../potions/essence-of-steel.md) | -2.58 ±0.10 | -0.015 ±0.013 | 41k |
| [Weak Potion](../potions/weak-potion.md) | -2.52 ±0.07 | -0.013 ±0.008 | 84k |
| [Skill Potion](../potions/skill-potion.md) | -1.70 ±0.06 | -0.013 ±0.008 | 115k |

</details>

**More HP lost with it**

![More HP lost with it](charts/shell-parasite-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.95 ±0.07 | (-0.003 ±0.008) | 76k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.88 ±0.05 | -0.038 ±0.008 | 196k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.72 ±0.11 | (-0.004 ±0.014) | 37k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.69 ±0.08 | (+0.004 ±0.010) | 68k |
| [Power Potion](../potions/power-potion.md) | +0.63 ±0.07 | -0.016 ±0.009 | 93k |
| [Strength Potion](../potions/strength-potion.md) | +0.57 ±0.07 | (-0.001 ±0.009) | 80k |
| [Explosive Potion](../potions/explosive-potion.md) | +0.39 ±0.06 | (+0.006 ±0.007) | 117k |
| [Elixir](../potions/elixir.md) | +0.33 ±0.07 | (+0.002 ±0.009) | 88k |

</details>
