# Hexaghost

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/hexaghost.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 1 boss. Ranked 3 of 68 overall, 1 of 3 among Act 1 bosses.

## The short answer

- **It kills 1.00 per 100 fights** at equal HP (1.42 as actually fought, 23k deaths in 1.7M fights).
- **It takes 29.5% of max HP** on average, over 8.3 turns. The AI drinks 0.66 potions per fight (55% of fights use one or more).
- **HP going in:** under 35% HP it kills 2.75 per 100; at 85%+ it kills 0.77.
- **Goes with less HP lost (cards):** [Disarm](../cards/disarm.md), [Reaper](../cards/reaper.md), Apotheosis.
- **Goes with less HP lost (relics):** [Pocketwatch](../relics/pocketwatch.md), [Dead Branch](../relics/dead-branch.md), [Horn Cleat](../relics/horn-cleat.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Power Potion](../potions/power-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Perfected Strike](../cards/perfected-strike.md) +4.3, [Thunderclap](../cards/thunderclap.md) +3.8, [Hemokinesis](../cards/hemokinesis.md) +3.7.

## HP going in

![HP going in](charts/hexaghost-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 2.75 | 11.8% | 0.78 | 51k |
| 35-59% | 2.21 | 21.2% | 0.67 | 387k |
| 60-84% | 1.39 | 29.6% | 0.64 | 674k |
| 85%+ | 0.77 | 37.1% | 0.67 | 539k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## What the AI drinks here

![What the AI drinks here](charts/hexaghost-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 110k | 6.6% |
| [Strength Potion](../potions/strength-potion.md) | 76k | 4.6% |
| [Liquid Bronze](../potions/liquid-bronze.md) | 73k | 4.4% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 69k | 4.2% |
| [Cultist Potion](../potions/cultist-potion.md) | 56k | 3.4% |
| [Colorless Potion](../potions/colorless-potion.md) | 53k | 3.2% |
| [Skill Potion](../potions/skill-potion.md) | 49k | 2.9% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 42k | 2.6% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/hexaghost-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Perfected Strike](../cards/perfected-strike.md) | +4.29 ±0.21 | +1.294 ±0.142 | 29k |
| [Thunderclap](../cards/thunderclap.md) | +3.83 ±0.16 | +1.052 ±0.114 | 47k |
| [Hemokinesis](../cards/hemokinesis.md) | +3.66 ±0.11 | +0.473 ±0.075 | 108k |
| [Combust](../cards/combust.md) | +3.61 ±0.20 | +0.840 ±0.132 | 34k |
| [Searing Blow](../cards/searing-blow.md) | +3.54 ±0.46 | +1.154 ±0.309 | 6,119 |
| [Whirlwind](../cards/whirlwind.md) | +3.45 ±0.16 | +0.770 ±0.109 | 49k |
| [Immolate](../cards/immolate.md) | +3.23 ±0.13 | +0.391 ±0.079 | 88k |
| [Bludgeon](../cards/bludgeon.md) | +3.16 ±0.15 | +0.261 ±0.096 | 62k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +6.73 ±0.50 | +3.080 ±0.334 | 5,118 |
| Pain | +3.33 ±0.34 | (-0.088 ±0.204) | 12k |
| Doubt | +2.64 ±0.50 | +0.890 ±0.321 | 5,209 |
| Clumsy | -1.23 ±0.38 | (-0.210 ±0.237) | 9,304 |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/hexaghost-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Disarm](../cards/disarm.md) | -7.00 ±0.07 | -0.834 ±0.047 | 331k |
| [Reaper](../cards/reaper.md) | -4.90 ±0.10 | (-0.009 ±0.059) | 153k |
| Apotheosis | -4.65 ±0.16 | -0.727 ±0.094 | 57k |
| [Battle Trance](../cards/battle-trance.md) | -4.47 ±0.06 | -0.735 ±0.041 | 450k |
| [Shockwave](../cards/shockwave.md) | -4.17 ±0.06 | -0.625 ±0.041 | 448k |
| [Barricade](../cards/barricade.md) | -4.04 ±0.17 | +0.139 ±0.111 | 46k |
| [Evolve](../cards/evolve.md) | -3.18 ±0.07 | -0.559 ±0.049 | 290k |
| [Demon Form](../cards/demon-form.md) | -2.48 ±0.12 | -0.838 ±0.077 | 100k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/hexaghost-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Pocketwatch](../relics/pocketwatch.md) | -13.53 ±0.19 | -1.108 ±0.116 | 38k |
| [Dead Branch](../relics/dead-branch.md) | -11.53 ±0.20 | -0.791 ±0.109 | 38k |
| [Horn Cleat](../relics/horn-cleat.md) | -9.13 ±0.14 | -0.783 ±0.085 | 76k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -7.37 ±0.14 | -0.244 ±0.087 | 72k |
| [Torii](../relics/torii.md) | -7.06 ±0.20 | -0.711 ±0.128 | 35k |
| [Ice Cream](../relics/ice-cream.md) | -6.27 ±0.20 | -0.826 ±0.125 | 35k |
| [Tungsten Rod](../relics/tungsten-rod.md) | -5.51 ±0.20 | -0.867 ±0.127 | 35k |
| [Thread and Needle](../relics/thread-and-needle.md) | -5.10 ±0.20 | -0.437 ±0.123 | 35k |

</details>

**More HP lost with it**

![More HP lost with it](charts/hexaghost-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Lee's Waffle](../relics/lee-s-waffle.md) | +6.48 ±0.42 | (+0.072 ±0.238) | 8,369 |
| [Brimstone](../relics/brimstone.md) | +5.49 ±0.24 | -0.198 ±0.141 | 26k |
| [Pantograph](../relics/pantograph.md) | +4.68 ±0.15 | (-0.011 ±0.077) | 72k |
| [Bottled Flame](../relics/bottled-flame.md) | +4.11 ±0.19 | +0.921 ±0.139 | 33k |
| [Regal Pillow](../relics/regal-pillow.md) | +3.65 ±0.12 | +0.170 ±0.079 | 92k |
| [Golden Idol](../relics/golden-idol.md) | +3.17 ±0.19 | +1.723 ±0.136 | 33k |
| [Dream Catcher](../relics/dream-catcher.md) | +3.13 ±0.12 | (+0.043 ±0.075) | 96k |
| [Tiny Chest](../relics/tiny-chest.md) | +2.90 ±0.14 | +0.675 ±0.096 | 68k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/hexaghost-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -7.44 ±0.18 | (-0.005 ±0.115) | 43k |
| [Blood Potion](../potions/blood-potion.md) | -6.99 ±0.21 | -0.547 ±0.118 | 35k |
| [Power Potion](../potions/power-potion.md) | -6.00 ±0.10 | -0.714 ±0.067 | 142k |
| [Cultist Potion](../potions/cultist-potion.md) | -4.35 ±0.13 | -1.112 ±0.091 | 75k |
| [Heart of Iron](../potions/heart-of-iron.md) | -3.72 ±0.15 | -0.934 ±0.101 | 61k |
| [Entropic Brew](../potions/entropic-brew.md) | -3.50 ±0.22 | -0.754 ±0.154 | 26k |
| [Colorless Potion](../potions/colorless-potion.md) | -2.17 ±0.12 | -0.290 ±0.077 | 100k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | -2.02 ±0.11 | -0.381 ±0.075 | 110k |

</details>

**More HP lost with it**

![More HP lost with it](charts/hexaghost-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +4.44 ±0.46 | +1.746 ±0.286 | 6,489 |
| [Ancient Potion](../potions/ancient-potion.md) | +2.84 ±0.17 | +1.196 ±0.104 | 51k |
| [Snecko Oil](../potions/snecko-oil.md) | +2.46 ±0.20 | -0.148 ±0.135 | 32k |
| [Fire Potion](../potions/fire-potion.md) | +2.04 ±0.11 | +0.138 ±0.074 | 109k |
| [Explosive Potion](../potions/explosive-potion.md) | +1.89 ±0.14 | +0.527 ±0.086 | 77k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.62 ±0.10 | -0.969 ±0.067 | 147k |
| [Flex Potion](../potions/flex-potion.md) | +1.54 ±0.12 | +0.172 ±0.078 | 96k |
| [Elixir](../potions/elixir.md) | +1.33 ±0.14 | +0.227 ±0.088 | 75k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. The card and relic tables there compare runs that were offered the item with runs that were not, which is a fairer test than the one above. See also [events with Hexaghost on the map](../events/boss-hexaghost.md).
