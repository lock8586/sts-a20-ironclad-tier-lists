# Transient

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/transient.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 3 hallway fight. Ranked 24 of 68 overall, 1 of 10 among Act 3 hallway fights.

## The short answer

- **It kills 0.19 per 100 fights** at equal HP (0.06 as actually fought, 1,362 deaths in 2.2M fights).
- **It takes 8.8% of max HP** on average, over 6.0 turns. The AI drinks 0.19 potions per fight (17% of fights use one or more).
- **HP going in:** under 35% HP it kills 9.26 per 100; at 85%+ it kills 0.01.
- **Goes with less HP lost (cards):** Madness, Secret Technique, [Reaper](../cards/reaper.md).
- **Goes with less HP lost (relics):** [Brimstone](../relics/brimstone.md), [Fossilized Helix](../relics/fossilized-helix.md), [Dead Branch](../relics/dead-branch.md).
- **Goes with less HP lost (potions):** [Smoke Bomb](../potions/smoke-bomb.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Clash](../cards/clash.md) +1.0, [Barricade](../cards/barricade.md) +0.8, [Evolve](../cards/evolve.md) +0.6.

## HP going in

![HP going in](charts/transient-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 9.26 | 8.9% | 0.33 | 5,444 |
| 35-59% | 1.30 | 10.2% | 0.26 | 27k |
| 60-84% | 0.16 | 8.8% | 0.27 | 168k |
| 85%+ | 0.01 | 8.8% | 0.18 | 2.0M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/transient-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 37 | 0.11 | 11.9% | 6.0 | 90k |
| 38 | 0.09 | 11.3% | 6.0 | 207k |
| 39 | 0.07 | 10.8% | 6.0 | 288k |
| 40 | 0.06 | 9.5% | 6.0 | 18k |
| 41 | 0.10 | 9.3% | 6.0 | 193k |
| 42 | 0.08 | 8.9% | 6.0 | 165k |
| 44 | 0.06 | 8.4% | 6.0 | 197k |
| 45 | 0.06 | 8.0% | 6.0 | 246k |
| 46 | 0.04 | 7.7% | 6.0 | 235k |
| 47 | 0.04 | 7.5% | 6.0 | 237k |
| 48 | 0.03 | 7.1% | 6.0 | 316k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/transient-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Fire Potion](../potions/fire-potion.md) | 29k | 1.3% |
| [Attack Potion](../potions/attack-potion.md) | 27k | 1.2% |
| [Swift Potion](../potions/swift-potion.md) | 23k | 1.0% |
| [Skill Potion](../potions/skill-potion.md) | 20k | 0.9% |
| [Explosive Potion](../potions/explosive-potion.md) | 19k | 0.9% |
| [Colorless Potion](../potions/colorless-potion.md) | 19k | 0.9% |
| [Fear Potion](../potions/fear-potion.md) | 19k | 0.9% |
| [Block Potion](../potions/block-potion.md) | 18k | 0.8% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/transient-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.01 ±0.13 | +0.126 ±0.060 | 15k |
| [Barricade](../cards/barricade.md) | +0.77 ±0.02 | +0.031 ±0.008 | 459k |
| [Evolve](../cards/evolve.md) | +0.61 ±0.02 | +0.015 ±0.007 | 917k |
| [Wild Strike](../cards/wild-strike.md) | +0.58 ±0.05 | +0.026 ±0.017 | 109k |
| [Cleave](../cards/cleave.md) | +0.58 ±0.06 | +0.049 ±0.024 | 67k |
| [Immolate](../cards/immolate.md) | +0.50 ±0.03 | +0.036 ±0.012 | 218k |
| [Metallicize](../cards/metallicize.md) | +0.48 ±0.02 | +0.017 ±0.008 | 481k |
| [Searing Blow](../cards/searing-blow.md) | +0.45 ±0.11 | +0.069 ±0.047 | 18k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +5.69 ±0.19 | +0.742 ±0.079 | 7,235 |
| Regret | +1.55 ±0.14 | +0.055 ±0.052 | 11k |
| Writhe | +1.52 ±0.12 | +0.097 ±0.049 | 18k |
| Pain | +1.26 ±0.13 | (+0.004 ±0.045) | 13k |
| Decay | +1.18 ±0.09 | +0.118 ±0.037 | 29k |
| Parasite | +1.04 ±0.06 | +0.023 ±0.021 | 58k |
| Curse of the Bell | +0.97 ±0.05 | +0.085 ±0.020 | 91k |
| Doubt | +0.73 ±0.14 | (-0.024 ±0.046) | 11k |
| Shame | +0.60 ±0.14 | (+0.020 ±0.049) | 12k |
| Injury | +0.49 ±0.13 | (+0.036 ±0.045) | 13k |
| Clumsy | +0.12 ±0.09 | (-0.010 ±0.030) | 25k |
| Necronomicurse | -0.60 ±0.07 | (-0.018 ±0.026) | 46k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/transient-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Madness | -1.72 ±0.05 | -0.029 ±0.016 | 111k |
| Secret Technique | -1.10 ±0.07 | (-0.010 ±0.023) | 47k |
| [Reaper](../cards/reaper.md) | -1.01 ±0.02 | +0.019 ±0.006 | 957k |
| Chrysalis | -0.99 ±0.13 | (+0.020 ±0.040) | 13k |
| Violence | -0.82 ±0.09 | (+0.005 ±0.028) | 32k |
| Bandage Up | -0.82 ±0.05 | (-0.003 ±0.015) | 109k |
| Master of Strategy | -0.80 ±0.05 | -0.018 ±0.015 | 104k |
| Hand of Greed | -0.74 ±0.10 | (-0.025 ±0.032) | 19k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/transient-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Brimstone](../relics/brimstone.md) | -1.57 ±0.08 | -0.040 ±0.025 | 34k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.14 ±0.04 | -0.016 ±0.012 | 129k |
| [Dead Branch](../relics/dead-branch.md) | -1.10 ±0.04 | -0.016 ±0.010 | 128k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -0.82 ±0.02 | -0.022 ±0.006 | 524k |
| [Snecko Eye](../relics/snecko-eye.md) | -0.77 ±0.03 | (-0.007 ±0.009) | 268k |
| [Bag of Preparation](../relics/bag-of-preparation.md) | -0.75 ±0.02 | -0.013 ±0.007 | 423k |
| [Mummified Hand](../relics/mummified-hand.md) | -0.69 ±0.03 | -0.021 ±0.009 | 244k |
| [Coffee Dripper](../relics/coffee-dripper.md) | -0.69 ±0.02 | -0.037 ±0.008 | 474k |

</details>

**More HP lost with it**

![More HP lost with it](charts/transient-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Slaver's Collar](../relics/slaver-s-collar.md) | +1.66 ±0.03 | +0.090 ±0.011 | 252k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +1.25 ±0.16 | +0.119 ±0.076 | 9,204 |
| [Velvet Choker](../relics/velvet-choker.md) | +1.22 ±0.06 | +0.030 ±0.023 | 68k |
| [Sacred Bark](../relics/sacred-bark.md) | +0.95 ±0.13 | (-0.007 ±0.051) | 15k |
| [Calling Bell](../relics/calling-bell.md) | +0.95 ±0.05 | +0.082 ±0.018 | 103k |
| [Tiny House](../relics/tiny-house.md) | +0.81 ±0.05 | (+0.001 ±0.020) | 80k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +0.79 ±0.08 | (+0.024 ±0.031) | 38k |
| [Regal Pillow](../relics/regal-pillow.md) | +0.58 ±0.04 | +0.023 ±0.015 | 165k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/transient-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | -2.55 ±0.17 | -0.084 ±0.064 | 7,734 |
| [Regen Potion](../potions/regen-potion.md) | -1.01 ±0.06 | (-0.014 ±0.018) | 58k |
| [Blood Potion](../potions/blood-potion.md) | -0.95 ±0.05 | (-0.011 ±0.011) | 88k |
| [Fire Potion](../potions/fire-potion.md) | -0.93 ±0.04 | -0.029 ±0.012 | 140k |
| [Attack Potion](../potions/attack-potion.md) | -0.66 ±0.04 | -0.023 ±0.011 | 162k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -0.51 ±0.03 | -0.032 ±0.010 | 194k |
| [Colorless Potion](../potions/colorless-potion.md) | -0.50 ±0.04 | (-0.009 ±0.013) | 108k |
| [Swift Potion](../potions/swift-potion.md) | -0.47 ±0.03 | -0.024 ±0.010 | 191k |

</details>

**More HP lost with it**

![More HP lost with it](charts/transient-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +0.92 ±0.15 | (-0.057 ±0.061) | 11k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.48 ±0.07 | (+0.014 ±0.023) | 53k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.38 ±0.06 | +0.019 ±0.019 | 64k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.26 ±0.02 | -0.084 ±0.008 | 502k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.21 ±0.06 | (-0.003 ±0.021) | 52k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.20 ±0.08 | (-0.013 ±0.026) | 33k |
| [Snecko Oil](../potions/snecko-oil.md) | +0.12 ±0.07 | -0.040 ±0.026 | 45k |
| [Strength Potion](../potions/strength-potion.md) | +0.11 ±0.06 | (-0.009 ±0.019) | 70k |

</details>
