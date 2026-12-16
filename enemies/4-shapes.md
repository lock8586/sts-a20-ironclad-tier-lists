# 4 Shapes

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/4-shapes.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 hallway fight. Ranked 44 of 68 overall, 5 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.05 per 100 fights** at equal HP (0.02 as actually fought, 351 deaths in 2.0M fights).
- **It takes 7.6% of max HP** on average, over 6.9 turns. The AI drinks 0.16 potions per fight (15% of fights use one or more).
- **HP going in:** under 35% HP it kills 3.61 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), [Reaper](../cards/reaper.md), [Dual Wield](../cards/dual-wield.md).
- **Goes with less HP lost (relics):** [Dead Branch](../relics/dead-branch.md), [Sozu](../relics/sozu.md), [Nilry's Codex](../relics/nilry-s-codex.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Explosive Potion](../potions/explosive-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): Mayhem +0.8, Dramatic Entrance +0.6, [Thunderclap](../cards/thunderclap.md) +0.5.

## HP going in

![HP going in](charts/4-shapes-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 3.61 | 5.6% | 0.19 | 5,644 |
| 35-59% | 0.28 | 6.6% | 0.14 | 28k |
| 60-84% | 0.02 | 5.9% | 0.19 | 160k |
| 85%+ | <0.01 | 7.8% | 0.16 | 1.8M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/4-shapes-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 37 | 0.02 | 9.7% | 7.1 | 59k |
| 38 | 0.02 | 9.5% | 7.0 | 150k |
| 39 | 0.03 | 9.1% | 6.9 | 237k |
| 40 | 0.01 | 8.5% | 7.1 | 16k |
| 41 | 0.03 | 8.1% | 6.9 | 177k |
| 42 | 0.03 | 7.8% | 6.9 | 156k |
| 44 | 0.02 | 7.4% | 6.9 | 191k |
| 45 | 0.01 | 7.2% | 6.9 | 241k |
| 46 | 0.01 | 7.0% | 6.9 | 234k |
| 47 | 0.01 | 6.7% | 6.9 | 238k |
| 48 | 0.01 | 6.5% | 6.8 | 318k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/4-shapes-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Skill Potion](../potions/skill-potion.md) | 21k | 1.0% |
| [Fire Potion](../potions/fire-potion.md) | 19k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 18k | 0.9% |
| [Explosive Potion](../potions/explosive-potion.md) | 18k | 0.9% |
| [Colorless Potion](../potions/colorless-potion.md) | 17k | 0.9% |
| [Speed Potion](../potions/speed-potion.md) | 17k | 0.8% |
| [Regen Potion](../potions/regen-potion.md) | 17k | 0.8% |
| [Swift Potion](../potions/swift-potion.md) | 15k | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought 4 Shapes twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/4-shapes-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Mayhem | +0.81 ±0.38 | 0.000 ±0.000 | +0.50 ±0.44 | 1,000 |
| Dramatic Entrance | +0.63 ±0.35 | 0.000 ±0.000 | +0.38 ±0.36 | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +0.53 ±0.34 | 0.000 ±0.000 | (+0.22 ±0.36) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.50 ±0.39 | (+0.100 ±0.200) | (-0.01 ±0.38) | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | +0.49 ±0.36 | (+0.100 ±0.200) | (+0.06 ±0.39) | 1,000 |
| [Uppercut](../cards/uppercut.md) | +0.42 ±0.32 | 0.000 ±0.000 | +0.35 ±0.35 | 1,000 |
| [Clothesline](../cards/clothesline.md) | +0.40 ±0.30 | (+0.100 ±0.200) | (+0.24 ±0.31) | 1,000 |
| [Anger](../cards/anger.md) | +0.39 ±0.32 | 0.000 ±0.000 | (+0.26 ±0.32) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/4-shapes-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -4.53 ±0.28 | (+0.100 ±0.200) | -1.82 ±0.30 | 1,000 |
| [Reaper](../cards/reaper.md) | -2.13 ±0.46 | (-0.100 ±0.200) | (-0.34 ±0.39) | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | -1.47 ±0.35 | 0.000 ±0.000 | -1.02 ±0.33 | 1,000 |
| Bandage Up | -1.30 ±0.47 | (-0.100 ±0.200) | (-0.11 ±0.46) | 1,000 |
| [Exhume](../cards/exhume.md) | -1.22 ±0.42 | (0.000 ±0.283) | -0.70 ±0.42 | 1,000 |
| Apotheosis | -0.87 ±0.34 | 0.000 ±0.000 | +0.41 ±0.39 | 1,000 |
| Apparition | -0.82 ±0.59 | (+0.100 ±0.200) | (+0.15 ±0.60) | 1,000 |
| [Second Wind](../cards/second-wind.md) | -0.65 ±0.33 | 0.000 ±0.000 | (-0.09 ±0.33) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | (+0.09 ±0.29) | 0.000 ±0.000 | (-0.21 ±0.31) | 1,000 |
| [Bash](../cards/bash.md) | (+0.01 ±0.30) | 0.000 ±0.000 | (-0.12 ±0.32) | 1,000 |
| [Defend](../cards/defend.md) | (-0.15 ±0.31) | 0.000 ±0.000 | (-0.32 ±0.32) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +1.35 ±0.13 | +0.034 ±0.028 | 11k |
| Writhe | +1.14 ±0.11 | (+0.013 ±0.029) | 17k |
| Normality | +1.00 ±0.17 | +0.130 ±0.043 | 7,299 |
| Decay | +0.58 ±0.08 | +0.031 ±0.020 | 27k |
| Necronomicurse | +0.49 ±0.06 | (+0.002 ±0.014) | 42k |
| Curse of the Bell | +0.47 ±0.05 | (+0.010 ±0.011) | 84k |
| Pain | +0.44 ±0.12 | (+0.021 ±0.028) | 13k |
| Shame | +0.41 ±0.12 | (+0.007 ±0.025) | 12k |
| Injury | +0.19 ±0.11 | (-0.008 ±0.022) | 13k |
| Doubt | +0.16 ±0.12 | (-0.012 ±0.027) | 11k |
| Clumsy | +0.11 ±0.08 | (-0.007 ±0.016) | 24k |
| Parasite | (+0.03 ±0.05) | (-0.002 ±0.012) | 58k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/4-shapes-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Dead Branch](../relics/dead-branch.md) | -0.95 ±0.03 | (-0.003 ±0.005) | 119k |
| [Sozu](../relics/sozu.md) | -0.77 ±0.03 | (-0.002 ±0.006) | 165k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -0.62 ±0.04 | (-0.004 ±0.008) | 82k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.53 ±0.03 | (+0.001 ±0.006) | 121k |
| [Velvet Choker](../relics/velvet-choker.md) | -0.53 ±0.05 | (-0.008 ±0.014) | 63k |
| [Anchor](../relics/anchor.md) | -0.44 ±0.02 | -0.007 ±0.005 | 279k |
| [Pandora's Box](../relics/pandora-s-box.md) | -0.44 ±0.02 | (+0.002 ±0.004) | 369k |
| [Magic Flower](../relics/magic-flower.md) | -0.36 ±0.03 | (0.000 ±0.006) | 121k |

</details>

**More HP lost with it**

![More HP lost with it](charts/4-shapes-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.60 ±0.07 | +0.019 ±0.018 | 35k |
| [Tiny House](../relics/tiny-house.md) | +0.58 ±0.05 | +0.019 ±0.011 | 73k |
| [Black Star](../relics/black-star.md) | +0.57 ±0.10 | (+0.007 ±0.025) | 19k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.51 ±0.03 | (+0.004 ±0.006) | 229k |
| [Sacred Bark](../relics/sacred-bark.md) | +0.51 ±0.11 | (-0.005 ±0.027) | 14k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +0.50 ±0.04 | (0.000 ±0.010) | 104k |
| [Necronomicon](../relics/necronomicon.md) | +0.47 ±0.06 | (+0.001 ±0.013) | 46k |
| [Mango](../relics/mango.md) | +0.47 ±0.04 | (-0.007 ±0.008) | 118k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/4-shapes-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -0.42 ±0.05 | (-0.006 ±0.010) | 54k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.27 ±0.04 | (-0.006 ±0.008) | 99k |
| [Blood Potion](../potions/blood-potion.md) | -0.24 ±0.04 | (0.000 ±0.006) | 82k |
| [Fire Potion](../potions/fire-potion.md) | -0.06 ±0.03 | (-0.006 ±0.007) | 126k |

</details>

**More HP lost with it**

![More HP lost with it](charts/4-shapes-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +1.23 ±0.15 | (-0.024 ±0.035) | 7,272 |
| [Entropic Brew](../potions/entropic-brew.md) | +0.97 ±0.13 | (-0.004 ±0.035) | 10k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.53 ±0.03 | (-0.006 ±0.006) | 122k |
| [Power Potion](../potions/power-potion.md) | +0.47 ±0.04 | (-0.003 ±0.008) | 96k |
| [Elixir](../potions/elixir.md) | +0.45 ±0.03 | (-0.001 ±0.007) | 137k |
| [Liquid Memories](../potions/liquid-memories.md) | +0.41 ±0.03 | (0.000 ±0.005) | 168k |
| [Skill Potion](../potions/skill-potion.md) | +0.40 ±0.03 | (-0.005 ±0.006) | 156k |
| [Swift Potion](../potions/swift-potion.md) | +0.40 ±0.03 | -0.009 ±0.005 | 176k |

</details>
