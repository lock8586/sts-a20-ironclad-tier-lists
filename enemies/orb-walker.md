# Orb Walker

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/orb-walker.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 hallway fight. Ranked 56 of 68 overall, 10 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.01 per 100 fights** at equal HP (<0.01 as actually fought, 40 deaths in 3.2M fights).
- **It takes 5.2% of max HP** on average, over 3.4 turns. The AI drinks 0.13 potions per fight (12% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.43 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), Bandage Up, [Reaper](../cards/reaper.md).
- **Goes with less HP lost (relics):** [Black Blood](../relics/black-blood.md), [Runic Pyramid](../relics/runic-pyramid.md), [Sozu](../relics/sozu.md).
- **Goes with less HP lost (potions):** [Blood Potion](../potions/blood-potion.md), [Regen Potion](../potions/regen-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +0.6, Metamorphosis +0.6, [Rampage](../cards/rampage.md) +0.5.

## HP going in

![HP going in](charts/orb-walker-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 1.43 | 4.5% | 0.13 | 1,745 |
| 35-59% | 0.02 | 5.4% | 0.10 | 13k |
| 60-84% | <0.01 | 4.9% | 0.15 | 210k |
| 85%+ | <0.01 | 5.2% | 0.13 | 3.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/orb-walker-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 35 | <0.01 | 5.4% | 3.4 | 1.6M |
| 36 | <0.01 | 5.4% | 3.5 | 613k |
| 37 | <0.01 | 5.0% | 3.5 | 467k |
| 38 | <0.01 | 4.7% | 3.5 | 287k |
| 39 | <0.01 | 4.4% | 3.5 | 142k |
| 40 | 0 | 3.7% | 3.5 | 3,715 |
| 41 | 0 | 3.9% | 3.4 | 33k |
| 42 | 0 | 3.8% | 3.3 | 18k |
| 44 | 0.02 | 3.6% | 3.3 | 13k |
| 45 | 0.01 | 3.5% | 3.3 | 11k |
| 46 | 0 | 3.4% | 3.2 | 5,459 |
| 47 | 0 | 3.4% | 3.2 | 2,938 |

</details>

## What the AI drinks here

![What the AI drinks here](charts/orb-walker-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Swift Potion](../potions/swift-potion.md) | 22k | 0.7% |
| [Weak Potion](../potions/weak-potion.md) | 22k | 0.7% |
| [Speed Potion](../potions/speed-potion.md) | 22k | 0.7% |
| [Block Potion](../potions/block-potion.md) | 21k | 0.7% |
| [Skill Potion](../potions/skill-potion.md) | 20k | 0.6% |
| [Smoke Bomb](../potions/smoke-bomb.md) | 20k | 0.6% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 20k | 0.6% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 20k | 0.6% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Orb Walker twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/orb-walker-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +0.64 ±0.34 | 0.000 ±0.000 | (+0.15 ±0.43) | 1,000 |
| Metamorphosis | +0.59 ±0.38 | 0.000 ±0.000 | (+0.02 ±0.45) | 1,000 |
| [Rampage](../cards/rampage.md) | +0.50 ±0.31 | 0.000 ±0.000 | (-0.04 ±0.34) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.50 ±0.34 | 0.000 ±0.000 | (+0.18 ±0.42) | 1,000 |
| [Combust](../cards/combust.md) | +0.50 ±0.33 | 0.000 ±0.000 | (+0.08 ±0.38) | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +0.47 ±0.34 | 0.000 ±0.000 | (+0.21 ±0.37) | 1,000 |
| [Juggernaut](../cards/juggernaut.md) | +0.47 ±0.28 | 0.000 ±0.000 | (+0.18 ±0.36) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.47 ±0.34 | 0.000 ±0.000 | (-0.24 ±0.40) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/orb-walker-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -2.81 ±0.29 | 0.000 ±0.000 | +0.86 ±0.35 | 1,000 |
| Bandage Up | -1.75 ±0.33 | 0.000 ±0.000 | (+0.22 ±0.36) | 1,000 |
| [Reaper](../cards/reaper.md) | -1.03 ±0.31 | 0.000 ±0.000 | +1.61 ±0.39 | 1,000 |
| Apparition | -0.78 ±0.49 | 0.000 ±0.000 | (+0.19 ±0.61) | 1,000 |
| [Corruption](../cards/corruption.md) | -0.67 ±0.29 | 0.000 ±0.000 | (+0.30 ±0.34) | 1,000 |
| Apotheosis | -0.67 ±0.33 | 0.000 ±0.000 | +0.39 ±0.38 | 1,000 |
| [Second Wind](../cards/second-wind.md) | -0.58 ±0.31 | 0.000 ±0.000 | (-0.20 ±0.33) | 1,000 |
| [Flame Barrier](../cards/flame-barrier.md) | -0.53 ±0.30 | 0.000 ±0.000 | (-0.06 ±0.32) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.29 ±0.26 | 0.000 ±0.000 | (+0.12 ±0.30) | 1,000 |
| [Defend](../cards/defend.md) | (+0.14 ±0.25) | 0.000 ±0.000 | (-0.12 ±0.32) | 1,000 |
| [Bash](../cards/bash.md) | (-0.04 ±0.27) | 0.000 ±0.000 | -0.37 ±0.36 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Regret | +1.61 ±0.14 | (-0.001 ±0.009) | 5,220 |
| Writhe | +1.08 ±0.09 | (+0.004 ±0.009) | 14k |
| Pain | +1.06 ±0.10 | +0.009 ±0.006 | 9,984 |
| Curse of the Bell | +0.79 ±0.03 | (+0.002 ±0.002) | 139k |
| Shame | +0.74 ±0.11 | (-0.003 ±0.012) | 8,178 |
| Decay | +0.70 ±0.06 | (+0.001 ±0.006) | 29k |
| Injury | +0.38 ±0.13 | (-0.001 ±0.008) | 5,973 |
| Parasite | +0.34 ±0.12 | +0.011 ±0.011 | 7,440 |
| Clumsy | +0.22 ±0.07 | (-0.001 ±0.005) | 22k |
| Necronomicurse | -0.11 ±0.04 | (0.000 ±0.003) | 68k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/orb-walker-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Black Blood](../relics/black-blood.md) | -0.66 ±0.06 | +0.006 ±0.006 | 24k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.59 ±0.01 | (-0.001 ±0.001) | 584k |
| [Sozu](../relics/sozu.md) | -0.55 ±0.02 | (-0.001 ±0.002) | 183k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -0.48 ±0.03 | (-0.001 ±0.002) | 138k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.41 ±0.03 | (-0.001 ±0.002) | 138k |
| [Magic Flower](../relics/magic-flower.md) | -0.34 ±0.03 | (0.000 ±0.002) | 137k |
| [Anchor](../relics/anchor.md) | -0.33 ±0.02 | (-0.001 ±0.001) | 375k |
| [Enchiridion](../relics/enchiridion.md) | -0.33 ±0.03 | (0.000 ±0.002) | 136k |

</details>

**More HP lost with it**

![More HP lost with it](charts/orb-walker-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sacred Bark](../relics/sacred-bark.md) | +0.73 ±0.08 | (+0.003 ±0.009) | 15k |
| [Blood Vial](../relics/blood-vial.md) | +0.65 ±0.02 | (0.000 ±0.001) | 317k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.65 ±0.02 | +0.002 ±0.002 | 257k |
| [Black Star](../relics/black-star.md) | +0.64 ±0.07 | (+0.007 ±0.008) | 20k |
| [Calling Bell](../relics/calling-bell.md) | +0.58 ±0.03 | (+0.002 ±0.003) | 116k |
| [Tiny House](../relics/tiny-house.md) | +0.56 ±0.04 | (-0.002 ±0.003) | 85k |
| [Pantograph](../relics/pantograph.md) | +0.52 ±0.02 | (0.000 ±0.001) | 263k |
| [Eternal Feather](../relics/eternal-feather.md) | +0.44 ±0.02 | (-0.001 ±0.002) | 247k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/orb-walker-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Blood Potion](../potions/blood-potion.md) | -0.52 ±0.03 | (-0.001 ±0.002) | 83k |
| [Regen Potion](../potions/regen-potion.md) | -0.39 ±0.04 | (-0.001 ±0.002) | 72k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -0.12 ±0.07 | (-0.001 ±0.005) | 20k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | -0.12 ±0.01 | -0.002 ±0.001 | 605k |
| [Block Potion](../potions/block-potion.md) | -0.07 ±0.02 | (0.000 ±0.001) | 161k |
| [Flex Potion](../potions/flex-potion.md) | -0.05 ±0.03 | (-0.001 ±0.001) | 148k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.05 ±0.04 | (+0.001 ±0.002) | 62k |

</details>

**More HP lost with it**

![More HP lost with it](charts/orb-walker-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.41 ±0.03 | (0.000 ±0.002) | 117k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.38 ±0.08 | (-0.002 ±0.007) | 15k |
| [Heart of Iron](../potions/heart-of-iron.md) | +0.33 ±0.03 | (-0.001 ±0.002) | 77k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.32 ±0.05 | (-0.001 ±0.003) | 38k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.26 ±0.03 | (0.000 ±0.002) | 92k |
| [Attack Potion](../potions/attack-potion.md) | +0.22 ±0.02 | (-0.001 ±0.001) | 240k |
| [Elixir](../potions/elixir.md) | +0.22 ±0.02 | (-0.001 ±0.002) | 173k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.20 ±0.03 | (+0.001 ±0.003) | 83k |

</details>
