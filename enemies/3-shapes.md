# 3 Shapes

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/3-shapes.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 hallway fight. Ranked 55 of 68 overall, 9 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.02 per 100 fights** at equal HP (<0.01 as actually fought, 89 deaths in 3.2M fights).
- **It takes 6.4% of max HP** on average, over 6.2 turns. The AI drinks 0.12 potions per fight (12% of fights use one or more).
- **HP going in:** under 35% HP it kills 0.92 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), Bandage Up, [Reaper](../cards/reaper.md).
- **Goes with less HP lost (relics):** [Sozu](../relics/sozu.md), [Ectoplasm](../relics/ectoplasm.md), [Velvet Choker](../relics/velvet-choker.md).
- **Goes with less HP lost (potions):** [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md), [Fairy in a Bottle](../potions/fairy-in-a-bottle.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Sword Boomerang](../cards/sword-boomerang.md) +0.7, Metamorphosis +0.7, The Bomb +0.6.

## HP going in

![HP going in](charts/3-shapes-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 0.92 | 4.0% | 0.11 | 1,627 |
| 35-59% | 0.09 | 5.1% | 0.09 | 13k |
| 60-84% | 0.01 | 5.1% | 0.13 | 210k |
| 85%+ | <0.01 | 6.5% | 0.12 | 3.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/3-shapes-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 35 | <0.01 | 6.5% | 6.1 | 1.6M |
| 36 | <0.01 | 6.5% | 6.4 | 615k |
| 37 | <0.01 | 6.3% | 6.2 | 468k |
| 38 | <0.01 | 6.0% | 6.1 | 288k |
| 39 | 0.01 | 5.7% | 6.0 | 142k |
| 40 | 0 | 5.2% | 6.0 | 3,736 |
| 41 | <0.01 | 5.3% | 5.8 | 33k |
| 42 | 0 | 5.3% | 5.6 | 18k |
| 44 | 0 | 5.1% | 5.6 | 13k |
| 45 | 0 | 4.9% | 5.4 | 11k |
| 46 | 0 | 4.8% | 5.4 | 5,357 |
| 47 | 0 | 5.0% | 5.3 | 2,973 |
| 48 | 0 | 4.7% | 5.1 | 2,058 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/3-shapes-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Fire Potion](../potions/fire-potion.md) | 23k | 0.7% |
| [Speed Potion](../potions/speed-potion.md) | 23k | 0.7% |
| [Skill Potion](../potions/skill-potion.md) | 22k | 0.7% |
| [Explosive Potion](../potions/explosive-potion.md) | 21k | 0.6% |
| [Regen Potion](../potions/regen-potion.md) | 20k | 0.6% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 20k | 0.6% |
| [Block Potion](../potions/block-potion.md) | 20k | 0.6% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 20k | 0.6% |

</details>

## Cards: tested in this fight

Real decks from the published games fought 3 Shapes twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/3-shapes-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Sword Boomerang](../cards/sword-boomerang.md) | +0.75 ±0.42 | (+0.100 ±0.200) | (+0.22 ±0.45) | 1,000 |
| Metamorphosis | +0.73 ±0.39 | (+0.100 ±0.200) | (+0.23 ±0.44) | 1,000 |
| The Bomb | +0.60 ±0.30 | 0.000 ±0.000 | +0.40 ±0.36 | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.46 ±0.32 | 0.000 ±0.000 | (0.00 ±0.40) | 1,000 |
| Bite | +0.41 ±0.29 | 0.000 ±0.000 | (+0.33 ±0.38) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.39 ±0.36 | 0.000 ±0.000 | (-0.36 ±0.46) | 1,000 |
| [Berserk](../cards/berserk.md) | +0.38 ±0.28 | 0.000 ±0.000 | (-0.06 ±0.36) | 1,000 |
| [Rampage](../cards/rampage.md) | +0.36 ±0.33 | 0.000 ±0.000 | (-0.25 ±0.41) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/3-shapes-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -4.25 ±0.28 | 0.000 ±0.000 | -1.30 ±0.36 | 1,000 |
| Bandage Up | -1.69 ±0.35 | 0.000 ±0.000 | (+0.30 ±0.41) | 1,000 |
| [Reaper](../cards/reaper.md) | -1.43 ±0.32 | 0.000 ±0.000 | +1.01 ±0.37 | 1,000 |
| [Exhume](../cards/exhume.md) | -1.26 ±0.30 | 0.000 ±0.000 | -1.18 ±0.38 | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | -0.95 ±0.36 | 0.000 ±0.000 | -0.83 ±0.42 | 1,000 |
| Apotheosis | -0.83 ±0.29 | 0.000 ±0.000 | (+0.14 ±0.37) | 1,000 |
| Apparition | -0.66 ±0.54 | (0.000 ±0.283) | (+0.37 ±0.70) | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -0.54 ±0.27 | 0.000 ±0.000 | (+0.23 ±0.39) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bash](../cards/bash.md) | +0.33 ±0.31 | 0.000 ±0.000 | (+0.19 ±0.41) | 1,000 |
| [Defend](../cards/defend.md) | (+0.26 ±0.31) | 0.000 ±0.000 | (+0.06 ±0.39) | 1,000 |
| [Strike](../cards/strike.md) | (+0.25 ±0.27) | 0.000 ±0.000 | (+0.05 ±0.36) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +2.40 ±0.17 | (-0.004 ±0.017) | 5,160 |
| Writhe | +1.18 ±0.11 | +0.024 ±0.011 | 14k |
| Shame | +0.75 ±0.14 | (-0.004 ±0.013) | 8,210 |
| Curse of the Bell | +0.71 ±0.03 | (+0.002 ±0.003) | 138k |
| Necronomicurse | +0.56 ±0.05 | (+0.002 ±0.004) | 68k |
| Pain | +0.56 ±0.12 | (-0.003 ±0.011) | 9,980 |
| Decay | +0.52 ±0.07 | (+0.003 ±0.007) | 29k |
| Parasite | +0.45 ±0.14 | (-0.003 ±0.014) | 7,339 |
| Injury | +0.34 ±0.15 | (-0.003 ±0.014) | 5,928 |
| Clumsy | +0.28 ±0.08 | (-0.003 ±0.007) | 22k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/3-shapes-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sozu](../relics/sozu.md) | -0.85 ±0.03 | (-0.001 ±0.003) | 183k |
| [Ectoplasm](../relics/ectoplasm.md) | -0.64 ±0.06 | (+0.001 ±0.006) | 43k |
| [Velvet Choker](../relics/velvet-choker.md) | -0.61 ±0.04 | (-0.002 ±0.004) | 87k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -0.52 ±0.03 | (0.000 ±0.003) | 136k |
| [Anchor](../relics/anchor.md) | -0.43 ±0.02 | (0.000 ±0.002) | 376k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.42 ±0.03 | (+0.001 ±0.003) | 138k |
| [Black Blood](../relics/black-blood.md) | -0.42 ±0.08 | (-0.003 ±0.007) | 24k |
| [Dead Branch](../relics/dead-branch.md) | -0.39 ±0.03 | (-0.002 ±0.002) | 152k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-shapes-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Black Star](../relics/black-star.md) | +0.79 ±0.09 | (-0.004 ±0.009) | 20k |
| [Blood Vial](../relics/blood-vial.md) | +0.68 ±0.02 | (-0.001 ±0.002) | 317k |
| [Sacred Bark](../relics/sacred-bark.md) | +0.66 ±0.10 | (+0.002 ±0.011) | 16k |
| [Pantograph](../relics/pantograph.md) | +0.56 ±0.02 | (-0.001 ±0.002) | 263k |
| [Tiny House](../relics/tiny-house.md) | +0.56 ±0.04 | (-0.003 ±0.004) | 85k |
| [Necronomicon](../relics/necronomicon.md) | +0.53 ±0.04 | (+0.003 ±0.004) | 75k |
| [Calling Bell](../relics/calling-bell.md) | +0.52 ±0.04 | +0.004 ±0.004 | 116k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.50 ±0.02 | (-0.001 ±0.002) | 257k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/3-shapes-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Blood Potion](../potions/blood-potion.md) | -0.50 ±0.04 | (0.000 ±0.003) | 83k |
| [Regen Potion](../potions/regen-potion.md) | -0.42 ±0.04 | (+0.002 ±0.004) | 73k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | -0.13 ±0.02 | -0.004 ±0.002 | 604k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.04 ±0.03 | (-0.001 ±0.002) | 193k |

</details>

**More HP lost with it**

![More HP lost with it](charts/3-shapes-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.60 ±0.10 | (+0.003 ±0.009) | 15k |
| [Smoke Bomb](../potions/smoke-bomb.md) | +0.59 ±0.08 | (-0.003 ±0.007) | 20k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.55 ±0.04 | (-0.002 ±0.004) | 77k |
| [Power Potion](../potions/power-potion.md) | +0.52 ±0.03 | (-0.001 ±0.003) | 116k |
| [Elixir](../potions/elixir.md) | +0.41 ±0.03 | (-0.002 ±0.003) | 172k |
| [Distilled Chaos](../potions/distilled-chaos.md) | +0.41 ±0.03 | +0.003 ±0.002 | 213k |
| [Liquid Memories](../potions/liquid-memories.md) | +0.39 ±0.03 | (-0.001 ±0.002) | 210k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.38 ±0.06 | (0.000 ±0.005) | 39k |

</details>
