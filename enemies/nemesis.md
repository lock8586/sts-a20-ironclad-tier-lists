# Nemesis

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/nemesis.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 3 elite. Ranked 20 of 68 overall, 2 of 3 among Act 3 elites.

## The short answer

- **It kills 0.28 per 100 fights** at equal HP (0.11 as actually fought, 3,787 deaths in 3.5M fights).
- **It takes 9.5% of max HP** on average, over 5.6 turns. The AI drinks 0.24 potions per fight (22% of fights use one or more).
- **HP going in:** under 35% HP it kills 10.71 per 100; at 85%+ it kills 0.04.
- **Cards that help most here (tested):** [Corruption](../cards/corruption.md), Apotheosis, [Evolve](../cards/evolve.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Dead Branch](../relics/dead-branch.md), [Medical Kit](../relics/medical-kit.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +1.2, [Wild Strike](../cards/wild-strike.md) +1.1, [Whirlwind](../cards/whirlwind.md) +1.1.

## HP going in

![HP going in](charts/nemesis-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 10.71 | 9.2% | 0.41 | 7,702 |
| 35-59% | 1.84 | 11.6% | 0.30 | 45k |
| 60-84% | 0.28 | 10.0% | 0.31 | 299k |
| 85%+ | 0.04 | 9.5% | 0.23 | 3.1M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/nemesis-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 40 | 0.19 | 11.4% | 5.7 | 801k |
| 41 | 0.12 | 10.7% | 5.6 | 376k |
| 42 | 0.13 | 9.8% | 5.5 | 534k |
| 44 | 0.11 | 9.3% | 5.5 | 423k |
| 45 | 0.07 | 8.8% | 5.5 | 286k |
| 46 | 0.06 | 8.3% | 5.5 | 327k |
| 47 | 0.04 | 7.8% | 5.5 | 337k |
| 48 | 0.03 | 7.4% | 5.4 | 390k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/nemesis-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Swift Potion](../potions/swift-potion.md) | 55k | 1.6% |
| [Skill Potion](../potions/skill-potion.md) | 47k | 1.4% |
| [Block Potion](../potions/block-potion.md) | 44k | 1.3% |
| [Power Potion](../potions/power-potion.md) | 44k | 1.3% |
| [Gambler's Brew](../potions/gambler-s-brew.md) | 42k | 1.2% |
| [Colorless Potion](../potions/colorless-potion.md) | 38k | 1.1% |
| [Energy Potion](../potions/energy-potion.md) | 38k | 1.1% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 37k | 1.1% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Nemesis twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/nemesis-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.21 ±0.70 | +0.400 ±0.399 | (+0.69 ±0.85) | 1,000 |
| [Wild Strike](../cards/wild-strike.md) | +1.13 ±0.57 | (0.000 ±0.283) | +0.88 ±0.74 | 1,000 |
| [Whirlwind](../cards/whirlwind.md) | +1.06 ±0.65 | (-0.100 ±0.347) | +1.13 ±0.76 | 1,000 |
| [Cleave](../cards/cleave.md) | +0.96 ±0.66 | (+0.100 ±0.447) | (+0.57 ±0.80) | 1,000 |
| [Combust](../cards/combust.md) | +0.91 ±0.64 | (0.000 ±0.283) | (+0.51 ±0.73) | 1,000 |
| [Rampage](../cards/rampage.md) | +0.81 ±0.58 | (0.000 ±0.283) | (+0.34 ±0.74) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +0.80 ±0.70 | (0.000 ±0.400) | (+0.01 ±0.77) | 1,000 |
| [Clothesline](../cards/clothesline.md) | +0.69 ±0.65 | (0.000 ±0.283) | (+0.70 ±0.79) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/nemesis-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Corruption](../cards/corruption.md) | -2.74 ±0.70 | (-0.300 ±0.346) | (+0.70 ±0.86) | 1,000 |
| Apotheosis | -2.43 ±0.62 | 0.000 ±0.000 | (-0.29 ±0.76) | 1,000 |
| [Evolve](../cards/evolve.md) | -2.20 ±0.70 | (-0.300 ±0.447) | -1.96 ±0.82 | 1,000 |
| [Reaper](../cards/reaper.md) | -2.19 ±0.65 | (-0.100 ±0.200) | +1.24 ±0.76 | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | -2.17 ±0.59 | (-0.200 ±0.283) | (-0.19 ±0.69) | 1,000 |
| [Feed](../cards/feed.md) | -2.10 ±0.50 | 0.000 ±0.000 | (-0.21 ±0.61) | 1,000 |
| [Second Wind](../cards/second-wind.md) | -1.93 ±0.61 | (-0.100 ±0.200) | (-0.56 ±0.72) | 1,000 |
| Transmutation | -1.70 ±0.83 | (-0.300 ±0.447) | (-0.91 ±1.00) | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.98 ±0.53 | 0.000 ±0.000 | (+0.16 ±0.67) | 1,000 |
| [Bash](../cards/bash.md) | (+0.42 ±0.54) | (0.000 ±0.283) | (-0.34 ±0.65) | 1,000 |
| [Defend](../cards/defend.md) | (+0.40 ±0.55) | (0.000 ±0.283) | (-0.43 ±0.67) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +3.90 ±0.17 | +0.314 ±0.055 | 12k |
| Writhe | +2.17 ±0.11 | +0.098 ±0.042 | 32k |
| Pain | +2.13 ±0.12 | +0.105 ±0.040 | 22k |
| Regret | +2.10 ±0.14 | (+0.043 ±0.044) | 18k |
| Shame | +1.35 ±0.13 | +0.054 ±0.041 | 21k |
| Curse of the Bell | +1.26 ±0.05 | +0.083 ±0.017 | 160k |
| Decay | +1.21 ±0.08 | +0.045 ±0.031 | 48k |
| Parasite | +0.91 ±0.06 | +0.028 ±0.019 | 96k |
| Doubt | +0.90 ±0.13 | (-0.030 ±0.040) | 18k |
| Injury | +0.72 ±0.12 | (+0.005 ±0.036) | 21k |
| Necronomicurse | +0.61 ±0.06 | (0.000 ±0.022) | 84k |
| Clumsy | +0.30 ±0.09 | (-0.009 ±0.029) | 38k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/nemesis-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.61 ±0.02 | -0.098 ±0.008 | 750k |
| [Dead Branch](../relics/dead-branch.md) | -1.50 ±0.04 | -0.064 ±0.011 | 211k |
| [Medical Kit](../relics/medical-kit.md) | -1.17 ±0.05 | -0.071 ±0.017 | 139k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -1.05 ±0.05 | -0.067 ±0.017 | 142k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.00 ±0.04 | -0.057 ±0.012 | 219k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -0.95 ±0.04 | -0.027 ±0.013 | 202k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -0.80 ±0.04 | (-0.007 ±0.012) | 209k |
| [Calipers](../relics/calipers.md) | -0.77 ±0.04 | -0.016 ±0.014 | 199k |

</details>

**More HP lost with it**

![More HP lost with it](charts/nemesis-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sacred Bark](../relics/sacred-bark.md) | +1.53 ±0.11 | +0.091 ±0.044 | 28k |
| [Black Star](../relics/black-star.md) | +1.48 ±0.10 | +0.109 ±0.037 | 37k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +1.41 ±0.14 | +0.096 ±0.062 | 17k |
| [Runic Cube](../relics/runic-cube.md) | +1.25 ±0.03 | +0.030 ±0.009 | 600k |
| [Calling Bell](../relics/calling-bell.md) | +1.24 ±0.04 | +0.080 ±0.016 | 181k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +1.24 ±0.07 | +0.056 ±0.029 | 67k |
| [Cauldron](../relics/cauldron.md) | +1.15 ±0.26 | (+0.065 ±0.109) | 5,287 |
| [Tiny House](../relics/tiny-house.md) | +1.10 ±0.05 | +0.057 ±0.019 | 139k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/nemesis-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.05 ±0.18 | -0.156 ±0.077 | 9,852 |
| [Regen Potion](../potions/regen-potion.md) | -1.04 ±0.06 | (-0.011 ±0.019) | 102k |
| [Blood Potion](../potions/blood-potion.md) | -1.01 ±0.04 | (-0.006 ±0.013) | 154k |
| [Block Potion](../potions/block-potion.md) | -0.66 ±0.04 | -0.013 ±0.013 | 223k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | -0.42 ±0.04 | -0.040 ±0.013 | 235k |
| [Skill Potion](../potions/skill-potion.md) | -0.40 ±0.03 | -0.027 ±0.011 | 299k |
| [Elixir](../potions/elixir.md) | -0.36 ±0.04 | -0.051 ±0.013 | 253k |
| [Duplication Potion](../potions/duplication-potion.md) | -0.35 ±0.05 | (-0.008 ±0.016) | 143k |

</details>

**More HP lost with it**

![More HP lost with it](charts/nemesis-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +1.07 ±0.13 | (-0.038 ±0.055) | 22k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.68 ±0.06 | (-0.009 ±0.024) | 83k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.60 ±0.06 | +0.036 ±0.024 | 82k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.37 ±0.02 | -0.114 ±0.009 | 763k |
| [Strength Potion](../potions/strength-potion.md) | +0.29 ±0.05 | (+0.007 ±0.020) | 110k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.27 ±0.08 | (-0.014 ±0.028) | 52k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.22 ±0.06 | (-0.004 ±0.021) | 94k |
| [Fear Potion](../potions/fear-potion.md) | +0.20 ±0.05 | (+0.010 ±0.018) | 129k |

</details>
