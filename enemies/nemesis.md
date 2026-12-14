# Nemesis

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/nemesis.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 3 elite. Ranked 20 of 68 overall, 2 of 3 among Act 3 elites.

## The short answer

- **It kills 0.28 per 100 fights** at equal HP (0.11 as actually fought, 3,787 deaths in 3.5M fights).
- **It takes 9.5% of max HP** on average, over 5.6 turns. The AI drinks 0.24 potions per fight (22% of fights use one or more).
- **HP going in:** under 35% HP it kills 10.71 per 100; at 85%+ it kills 0.04.
- **Goes with less HP lost (cards):** [Feed](../cards/feed.md), [Second Wind](../cards/second-wind.md), Madness.
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Dead Branch](../relics/dead-branch.md), [Medical Kit](../relics/medical-kit.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Clash](../cards/clash.md) +1.9, [Perfected Strike](../cards/perfected-strike.md) +1.1, [Searing Blow](../cards/searing-blow.md) +1.0.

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

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/nemesis-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.86 ±0.12 | +0.223 ±0.055 | 24k |
| [Perfected Strike](../cards/perfected-strike.md) | +1.14 ±0.08 | +0.089 ±0.031 | 50k |
| [Searing Blow](../cards/searing-blow.md) | +1.03 ±0.11 | +0.061 ±0.042 | 29k |
| Deep Breath | +0.98 ±0.19 | +0.079 ±0.076 | 10k |
| [Cleave](../cards/cleave.md) | +0.91 ±0.06 | +0.074 ±0.021 | 112k |
| [Brutality](../cards/brutality.md) | +0.84 ±0.02 | (-0.001 ±0.009) | 690k |
| Jack of All Trades | +0.74 ±0.14 | +0.120 ±0.052 | 20k |
| [Heavy Blade](../cards/heavy-blade.md) | +0.71 ±0.05 | +0.029 ±0.018 | 128k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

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

**Less HP lost with it**

![Less HP lost with it](charts/nemesis-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Feed](../cards/feed.md) | -1.75 ±0.02 | -0.039 ±0.007 | 1.5M |
| [Second Wind](../cards/second-wind.md) | -1.16 ±0.02 | -0.056 ±0.007 | 1.8M |
| Madness | -1.14 ±0.04 | (-0.013 ±0.014) | 226k |
| Bandage Up | -1.07 ±0.04 | (-0.014 ±0.014) | 189k |
| Secret Technique | -1.07 ±0.06 | (-0.007 ±0.021) | 88k |
| Chrysalis | -0.99 ±0.12 | (-0.012 ±0.034) | 24k |
| [Dark Embrace](../cards/dark-embrace.md) | -0.86 ±0.02 | -0.041 ±0.007 | 2.1M |
| Dark Shackles | -0.81 ±0.03 | -0.019 ±0.011 | 333k |

</details>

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
