# 3 Louse

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-louse.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 1 hallway fight. Ranked 59 of 68 overall, 7 of 14 among Act 1 hallway fights.

## The short answer

- **It kills 0.01 per 100 fights** at equal HP (0.03 as actually fought, 519 deaths in 1.7M fights).
- **It takes 7.2% of max HP** on average, over 3.8 turns. The AI drinks 0.11 potions per fight (11% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.96 per 100; at 85%+ it kills 0.
- **Cards that help most here (tested):** [Reaper](../cards/reaper.md), [Feed](../cards/feed.md), Bandage Up.
- **Goes with less HP lost (relics):** [Anchor](../relics/anchor.md), [Akabeko](../relics/akabeko.md), [Meat on the Bone](../relics/meat-on-the-bone.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Dual Wield](../cards/dual-wield.md) +1.2, [Rupture](../cards/rupture.md) +1.0, [Double Tap](../cards/double-tap.md) +0.9.

## HP going in

![HP going in](charts/3-louse-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.96 | 5.7% | 0.11 | 54k |
| 35-59% | <0.01 | 6.2% | 0.09 | 302k |
| 60-84% | 0 | 6.8% | 0.13 | 672k |
| 85%+ | 0 | 8.2% | 0.11 | 647k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-louse-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 4 | 0 | 11.8% | 4.4 | 74k |
| 5 | 0.01 | 11.0% | 4.3 | 208k |
| 6 | 0 | 10.4% | 4.3 | 9,469 |
| 7 | 0.02 | 9.2% | 4.1 | 134k |
| 8 | 0.05 | 8.2% | 4.0 | 132k |
| 10 | 0.04 | 6.9% | 3.8 | 159k |
| 11 | 0.05 | 6.2% | 3.7 | 220k |
| 12 | 0.03 | 5.8% | 3.6 | 215k |
| 13 | 0.02 | 5.4% | 3.6 | 220k |
| 14 | 0.04 | 5.2% | 3.5 | 304k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-louse-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Explosive Potion](../potions/explosive-potion.md) | 27k | 1.6% |
| [Speed Potion](../potions/speed-potion.md) | 21k | 1.2% |
| [Regen Potion](../potions/regen-potion.md) | 16k | 1.0% |
| [Block Potion](../potions/block-potion.md) | 15k | 0.9% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 13k | 0.8% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 9,626 | 0.6% |
| [Skill Potion](../potions/skill-potion.md) | 9,564 | 0.6% |
| [Blood Potion](../potions/blood-potion.md) | 9,226 | 0.6% |

</details>

## Cards: tested in this fight

Real decks from the published games fought 3 Louse twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/3-louse-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Dual Wield](../cards/dual-wield.md) | +1.16 ±0.47 | 0.000 ±0.000 | (+0.05 ±0.43) | 1,000 |
| [Rupture](../cards/rupture.md) | +0.96 ±0.46 | 0.000 ±0.000 | (-0.09 ±0.43) | 1,000 |
| [Double Tap](../cards/double-tap.md) | +0.93 ±0.44 | (+0.100 ±0.200) | +0.48 ±0.40 | 1,000 |
| The Bomb | +0.88 ±0.45 | (+0.100 ±0.200) | +0.60 ±0.43 | 1,000 |
| [Evolve](../cards/evolve.md) | +0.83 ±0.44 | 0.000 ±0.000 | (+0.40 ±0.42) | 1,000 |
| [Limit Break](../cards/limit-break.md) | +0.82 ±0.45 | 0.000 ±0.000 | (-0.29 ±0.43) | 1,000 |
| [Berserk](../cards/berserk.md) | +0.81 ±0.43 | 0.000 ±0.000 | (+0.07 ±0.40) | 1,000 |
| Metamorphosis | +0.80 ±0.47 | (+0.200 ±0.283) | +1.48 ±0.45 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/3-louse-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -7.48 ±0.59 | 0.000 ±0.000 | -2.02 ±0.45 | 1,000 |
| [Feed](../cards/feed.md) | -3.92 ±0.42 | (-0.100 ±0.200) | -0.51 ±0.39 | 1,000 |
| Bandage Up | -3.78 ±0.44 | (-0.100 ±0.200) | (-0.05 ±0.40) | 1,000 |
| [Immolate](../cards/immolate.md) | -3.14 ±0.46 | (-0.100 ±0.200) | (+0.35 ±0.42) | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | -2.81 ±0.49 | 0.000 ±0.000 | -0.57 ±0.43 | 1,000 |
| Dramatic Entrance | -2.28 ±0.38 | (+0.100 ±0.200) | +1.28 ±0.37 | 1,000 |
| [Power Through](../cards/power-through.md) | -2.17 ±0.44 | 0.000 ±0.000 | (-0.08 ±0.40) | 1,000 |
| Dark Shackles | -2.13 ±0.45 | 0.000 ±0.000 | (+0.11 ±0.40) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.49 ±0.40 | 0.000 ±0.000 | (-0.14 ±0.37) | 1,000 |
| [Bash](../cards/bash.md) | (+0.33 ±0.40) | 0.000 ±0.000 | (-0.04 ±0.36) | 1,000 |
| [Defend](../cards/defend.md) | (-0.36 ±0.41) | 0.000 ±0.000 | (-0.24 ±0.37) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Doubt | +2.30 ±0.20 | +0.074 ±0.047 | 5,722 |
| Pain | +1.71 ±0.12 | +0.035 ±0.022 | 15k |
| Clumsy | +0.20 ±0.16 | (-0.003 ±0.033) | 9,202 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/3-louse-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Anchor](../relics/anchor.md) | -3.25 ±0.07 | -0.027 ±0.016 | 53k |
| [Akabeko](../relics/akabeko.md) | -2.98 ±0.07 | -0.029 ±0.016 | 54k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -2.78 ±0.08 | (-0.010 ±0.013) | 35k |
| [Magic Flower](../relics/magic-flower.md) | -2.68 ±0.11 | (-0.002 ±0.025) | 18k |
| [Thread and Needle](../relics/thread-and-needle.md) | -2.39 ±0.11 | -0.028 ±0.024 | 19k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.84 ±0.11 | -0.028 ±0.025 | 18k |
| [Mercury Hourglass](../relics/mercury-hourglass.md) | -1.80 ±0.08 | -0.029 ±0.019 | 36k |
| [Bag of Marbles](../relics/bag-of-marbles.md) | -1.68 ±0.07 | -0.022 ±0.017 | 51k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-louse-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +1.26 ±0.11 | +0.043 ±0.033 | 19k |
| [Bottled Tornado](../relics/bottled-tornado.md) | +1.18 ±0.11 | +0.035 ±0.029 | 19k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.89 ±0.11 | (+0.031 ±0.032) | 20k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +0.89 ±0.09 | (+0.013 ±0.026) | 31k |
| [Mango](../relics/mango.md) | +0.85 ±0.12 | (-0.025 ±0.027) | 17k |
| [Unceasing Top](../relics/unceasing-top.md) | +0.82 ±0.12 | (+0.004 ±0.033) | 17k |
| [Meal Ticket](../relics/meal-ticket.md) | +0.81 ±0.07 | +0.019 ±0.018 | 47k |
| [Bottled Flame](../relics/bottled-flame.md) | +0.81 ±0.14 | (-0.007 ±0.046) | 13k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/3-louse-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -6.78 ±0.08 | -0.026 ±0.019 | 36k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -5.50 ±0.15 | (-0.032 ±0.035) | 9,894 |
| [Blood Potion](../potions/blood-potion.md) | -4.87 ±0.09 | (-0.003 ±0.007) | 27k |
| [Explosive Potion](../potions/explosive-potion.md) | -3.51 ±0.05 | -0.033 ±0.013 | 80k |
| [Block Potion](../potions/block-potion.md) | -2.00 ±0.06 | -0.033 ±0.014 | 65k |
| [Speed Potion](../potions/speed-potion.md) | -1.86 ±0.07 | (-0.013 ±0.016) | 54k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -0.66 ±0.06 | (-0.011 ±0.015) | 55k |
| [Skill Potion](../potions/skill-potion.md) | -0.62 ±0.06 | -0.028 ±0.014 | 78k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-louse-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.55 ±0.05 | (-0.007 ±0.013) | 80k |
| [Strength Potion](../potions/strength-potion.md) | +0.47 ±0.05 | (-0.009 ±0.011) | 79k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.45 ±0.06 | +0.022 ±0.014 | 58k |
| [Weak Potion](../potions/weak-potion.md) | +0.43 ±0.06 | (-0.012 ±0.013) | 72k |
| [Elixir](../potions/elixir.md) | +0.43 ±0.06 | (+0.007 ±0.014) | 64k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.40 ±0.06 | (+0.011 ±0.012) | 73k |
| [Duplication Potion](../potions/duplication-potion.md) | +0.37 ±0.06 | (-0.005 ±0.015) | 56k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.37 ±0.07 | (-0.002 ±0.018) | 43k |

</details>
