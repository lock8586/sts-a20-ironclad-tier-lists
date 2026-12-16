# Writhing Mass

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/writhing-mass.html)** · hover for exact numbers, sortable tables

**Tier F** · Act 3 hallway fight. Ranked 49 of 68 overall, 8 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.03 per 100 fights** at equal HP (0.01 as actually fought, 226 deaths in 2.2M fights).
- **It takes 7.1% of max HP** on average, over 5.7 turns. The AI drinks 0.12 potions per fight (11% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.64 per 100; at 85%+ it kills <0.01.
- **Cards that help most here (tested):** [Feed](../cards/feed.md), [Reaper](../cards/reaper.md), Apotheosis.
- **Goes with less HP lost (relics):** [Darkstone Periapt](../relics/darkstone-periapt.md), [Sozu](../relics/sozu.md), [Bird-Faced Urn](../relics/bird-faced-urn.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Liquid Bronze](../potions/liquid-bronze.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +0.7, [Searing Blow](../cards/searing-blow.md) +0.6, [Perfected Strike](../cards/perfected-strike.md) +0.5.

## HP going in

![HP going in](charts/writhing-mass-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.64 | 6.7% | 0.18 | 5,801 |
| 35-59% | 0.16 | 7.6% | 0.12 | 29k |
| 60-84% | 0.01 | 6.4% | 0.17 | 172k |
| 85%+ | <0.01 | 7.2% | 0.11 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/writhing-mass-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 37 | 0.01 | 9.9% | 6.2 | 90k |
| 38 | 0.01 | 9.3% | 6.1 | 207k |
| 39 | 0.01 | 8.7% | 6.0 | 288k |
| 40 | 0.02 | 7.8% | 5.8 | 18k |
| 41 | 0.02 | 7.4% | 5.7 | 193k |
| 42 | 0.01 | 7.1% | 5.7 | 165k |
| 44 | 0.01 | 6.7% | 5.6 | 196k |
| 45 | 0.01 | 6.5% | 5.5 | 245k |
| 46 | 0.01 | 6.1% | 5.5 | 234k |
| 47 | <0.01 | 5.9% | 5.4 | 238k |
| 48 | 0.01 | 5.7% | 5.4 | 316k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/writhing-mass-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Block Potion](../potions/block-potion.md) | 16k | 0.7% |
| [Speed Potion](../potions/speed-potion.md) | 15k | 0.7% |
| [Regen Potion](../potions/regen-potion.md) | 15k | 0.7% |
| [Colorless Potion](../potions/colorless-potion.md) | 14k | 0.6% |
| [Skill Potion](../potions/skill-potion.md) | 14k | 0.6% |
| [Attack Potion](../potions/attack-potion.md) | 14k | 0.6% |
| [Swift Potion](../potions/swift-potion.md) | 14k | 0.6% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 13k | 0.6% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Writhing Mass twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/writhing-mass-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +0.72 ±0.44 | (-0.100 ±0.200) | (-0.03 ±0.45) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.59 ±0.40 | (+0.100 ±0.200) | (+0.18 ±0.38) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.54 ±0.36 | (0.000 ±0.283) | (+0.02 ±0.38) | 1,000 |
| [Sword Boomerang](../cards/sword-boomerang.md) | +0.47 ±0.25 | (+0.100 ±0.200) | (+0.13 ±0.28) | 1,000 |
| [Cleave](../cards/cleave.md) | +0.46 ±0.38 | (+0.100 ±0.200) | (-0.06 ±0.40) | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | +0.46 ±0.33 | (+0.200 ±0.283) | (+0.02 ±0.32) | 1,000 |
| [Blood for Blood](../cards/blood-for-blood.md) | +0.45 ±0.32 | 0.000 ±0.000 | (+0.27 ±0.32) | 1,000 |
| [Anger](../cards/anger.md) | +0.40 ±0.32 | 0.000 ±0.000 | (+0.28 ±0.34) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/writhing-mass-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | -2.83 ±0.28 | (+0.100 ±0.200) | (+0.17 ±0.31) | 1,000 |
| [Reaper](../cards/reaper.md) | -1.70 ±0.34 | 0.000 ±0.000 | (+0.16 ±0.30) | 1,000 |
| Apotheosis | -1.22 ±0.39 | 0.000 ±0.000 | (0.00 ±0.41) | 1,000 |
| Bandage Up | -1.21 ±0.40 | 0.000 ±0.000 | (-0.01 ±0.39) | 1,000 |
| [Corruption](../cards/corruption.md) | -1.00 ±0.38 | 0.000 ±0.000 | (+0.25 ±0.38) | 1,000 |
| Apparition | -0.95 ±0.56 | (-0.100 ±0.200) | (-0.01 ±0.54) | 1,000 |
| [Second Wind](../cards/second-wind.md) | -0.69 ±0.31 | 0.000 ±0.000 | (-0.12 ±0.33) | 1,000 |
| [Feel No Pain](../cards/feel-no-pain.md) | -0.68 ±0.35 | (-0.100 ±0.200) | (-0.13 ±0.37) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Bash](../cards/bash.md) | (+0.17 ±0.27) | (+0.100 ±0.200) | (+0.06 ±0.29) | 1,000 |
| [Defend](../cards/defend.md) | (+0.13 ±0.28) | 0.000 ±0.000 | (+0.01 ±0.29) | 1,000 |
| [Strike](../cards/strike.md) | (+0.10 ±0.28) | 0.000 ±0.000 | (-0.19 ±0.30) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +1.49 ±0.15 | +0.101 ±0.036 | 7,242 |
| Regret | +1.17 ±0.11 | (+0.006 ±0.021) | 11k |
| Decay | +0.72 ±0.07 | +0.019 ±0.015 | 29k |
| Pain | +0.64 ±0.10 | +0.057 ±0.022 | 14k |
| Necronomicurse | +0.63 ±0.05 | (+0.001 ±0.010) | 46k |
| Curse of the Bell | +0.50 ±0.04 | (+0.004 ±0.009) | 91k |
| Doubt | +0.29 ±0.11 | (+0.008 ±0.020) | 11k |
| Writhe | +0.21 ±0.09 | (+0.002 ±0.022) | 17k |
| Injury | +0.19 ±0.10 | (-0.002 ±0.017) | 13k |
| Clumsy | (+0.05 ±0.07) | (-0.008 ±0.011) | 25k |
| Shame | (+0.01 ±0.10) | (-0.004 ±0.020) | 12k |
| Parasite | -2.53 ±0.02 | -0.014 ±0.005 | 239k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/writhing-mass-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Darkstone Periapt](../relics/darkstone-periapt.md) | -3.79 ±0.03 | (-0.001 ±0.007) | 113k |
| [Sozu](../relics/sozu.md) | -0.62 ±0.03 | (+0.004 ±0.005) | 180k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.56 ±0.03 | (-0.003 ±0.005) | 130k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.48 ±0.02 | -0.004 ±0.002 | 525k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -0.38 ±0.03 | (+0.001 ±0.005) | 128k |
| [Magic Flower](../relics/magic-flower.md) | -0.35 ±0.03 | (-0.002 ±0.004) | 129k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -0.34 ±0.04 | (+0.004 ±0.006) | 90k |
| [Black Blood](../relics/black-blood.md) | -0.33 ±0.07 | (+0.006 ±0.014) | 22k |

</details>

**More HP lost with it**

![More HP lost with it](charts/writhing-mass-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sacred Bark](../relics/sacred-bark.md) | +0.68 ±0.09 | (-0.012 ±0.021) | 15k |
| [Black Star](../relics/black-star.md) | +0.66 ±0.08 | (+0.015 ±0.017) | 20k |
| [Tiny House](../relics/tiny-house.md) | +0.64 ±0.04 | (+0.005 ±0.008) | 80k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +0.62 ±0.02 | +0.007 ±0.004 | 251k |
| [Necronomicon](../relics/necronomicon.md) | +0.61 ±0.05 | (0.000 ±0.010) | 50k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.60 ±0.06 | (+0.009 ±0.014) | 38k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +0.56 ±0.13 | (-0.007 ±0.034) | 9,248 |
| [Calling Bell](../relics/calling-bell.md) | +0.49 ±0.04 | (+0.001 ±0.008) | 103k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/writhing-mass-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -0.55 ±0.04 | (+0.001 ±0.007) | 58k |
| [Blood Potion](../potions/blood-potion.md) | -0.40 ±0.03 | (-0.001 ±0.004) | 88k |
| [Liquid Bronze](../potions/liquid-bronze.md) | -0.07 ±0.04 | (-0.003 ±0.007) | 64k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.06 ±0.05 | (-0.004 ±0.009) | 44k |
| [Weak Potion](../potions/weak-potion.md) | -0.04 ±0.03 | (-0.003 ±0.006) | 103k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | -0.03 ±0.02 | -0.016 ±0.003 | 501k |

</details>

**More HP lost with it**

![More HP lost with it](charts/writhing-mass-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.93 ±0.11 | (-0.012 ±0.027) | 11k |
| [Smoke Bomb](../potions/smoke-bomb.md) | +0.58 ±0.13 | (-0.019 ±0.030) | 7,804 |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.40 ±0.03 | (-0.002 ±0.005) | 133k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.39 ±0.05 | (-0.004 ±0.012) | 45k |
| [Skill Potion](../potions/skill-potion.md) | +0.37 ±0.03 | (-0.002 ±0.004) | 167k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.35 ±0.05 | (0.000 ±0.009) | 58k |
| [Power Potion](../potions/power-potion.md) | +0.33 ±0.03 | (-0.002 ±0.006) | 104k |
| [Swift Potion](../potions/swift-potion.md) | +0.33 ±0.02 | -0.006 ±0.004 | 190k |

</details>
