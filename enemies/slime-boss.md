# Slime Boss

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/slime-boss.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 1 boss. Ranked 11 of 68 overall, 2 of 3 among Act 1 bosses.

## The short answer

- **It kills 0.56 per 100 fights** at equal HP (0.74 as actually fought, 12k deaths in 1.7M fights).
- **It takes 21.9% of max HP** on average, over 8.3 turns. The AI drinks 0.49 potions per fight (43% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.96 per 100; at 85%+ it kills 0.42.
- **Goes with less HP lost (cards):** [Fire Breathing](../cards/fire-breathing.md), [Reaper](../cards/reaper.md), [Fiend Fire](../cards/fiend-fire.md).
- **Goes with less HP lost (relics):** [Brimstone](../relics/brimstone.md), [Fossilized Helix](../relics/fossilized-helix.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Power Potion](../potions/power-potion.md), [Regen Potion](../potions/regen-potion.md), [Cultist Potion](../potions/cultist-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): [Combust](../cards/combust.md) +4.7, [Blood for Blood](../cards/blood-for-blood.md) +4.0, [Searing Blow](../cards/searing-blow.md) +3.3.

## HP going in

![HP going in](charts/slime-boss-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 1.96 | 8.6% | 0.68 | 15k |
| 35-59% | 1.57 | 17.1% | 0.57 | 252k |
| 60-84% | 0.73 | 21.9% | 0.51 | 689k |
| 85%+ | 0.42 | 24.1% | 0.45 | 698k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## What the AI drinks here

![What the AI drinks here](charts/slime-boss-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 74k | 4.5% |
| [Strength Potion](../potions/strength-potion.md) | 67k | 4.1% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 45k | 2.7% |
| [Fear Potion](../potions/fear-potion.md) | 41k | 2.5% |
| [Flex Potion](../potions/flex-potion.md) | 40k | 2.4% |
| [Cultist Potion](../potions/cultist-potion.md) | 38k | 2.3% |
| [Attack Potion](../potions/attack-potion.md) | 36k | 2.2% |
| [Colorless Potion](../potions/colorless-potion.md) | 36k | 2.2% |

</details>

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/slime-boss-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Combust](../cards/combust.md) | +4.67 ±0.15 | +0.271 ±0.069 | 66k |
| [Blood for Blood](../cards/blood-for-blood.md) | +4.00 ±0.08 | +0.080 ±0.039 | 228k |
| [Searing Blow](../cards/searing-blow.md) | +3.32 ±0.45 | +0.649 ±0.218 | 6,528 |
| [Cleave](../cards/cleave.md) | +2.80 ±0.15 | +0.562 ±0.069 | 66k |
| [Spot Weakness](../cards/spot-weakness.md) | +2.69 ±0.09 | +0.222 ±0.040 | 198k |
| Finesse | +2.67 ±0.34 | +0.207 ±0.164 | 11k |
| [Clash](../cards/clash.md) | +2.62 ±0.32 | +0.713 ±0.150 | 14k |
| [Perfected Strike](../cards/perfected-strike.md) | +2.49 ±0.21 | +0.600 ±0.099 | 32k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +4.97 ±0.50 | +1.299 ±0.236 | 5,449 |
| Pain | +1.36 ±0.32 | (-0.108 ±0.138) | 13k |
| Doubt | (+0.16 ±0.44) | +0.579 ±0.209 | 6,845 |
| Clumsy | -1.73 ±0.37 | -0.195 ±0.164 | 10k |

</details>

**Less HP lost with it**

![Less HP lost with it](charts/slime-boss-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Fire Breathing](../cards/fire-breathing.md) | -7.44 ±0.07 | -0.794 ±0.037 | 294k |
| [Reaper](../cards/reaper.md) | -6.27 ±0.10 | (+0.032 ±0.042) | 160k |
| [Fiend Fire](../cards/fiend-fire.md) | -4.07 ±0.10 | -0.297 ±0.045 | 154k |
| [Battle Trance](../cards/battle-trance.md) | -3.78 ±0.07 | -0.304 ±0.030 | 443k |
| Apotheosis | -3.75 ±0.16 | -0.401 ±0.067 | 58k |
| [Offering](../cards/offering.md) | -3.03 ±0.09 | -0.302 ±0.042 | 186k |
| Panic Button | -2.91 ±0.18 | -0.088 ±0.085 | 41k |
| [Evolve](../cards/evolve.md) | -2.78 ±0.07 | -0.532 ±0.034 | 327k |

</details>

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/slime-boss-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Brimstone](../relics/brimstone.md) | -14.03 ±0.23 | -0.757 ±0.105 | 27k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -12.51 ±0.20 | -0.524 ±0.088 | 36k |
| [Pocketwatch](../relics/pocketwatch.md) | -11.17 ±0.19 | -0.621 ±0.084 | 39k |
| [Dead Branch](../relics/dead-branch.md) | -10.79 ±0.19 | -0.550 ±0.079 | 39k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | -9.02 ±0.20 | -0.518 ±0.091 | 35k |
| [Ice Cream](../relics/ice-cream.md) | -6.44 ±0.20 | -0.512 ±0.090 | 36k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -5.51 ±0.20 | -0.471 ±0.088 | 36k |
| [Thread and Needle](../relics/thread-and-needle.md) | -4.67 ±0.20 | -0.325 ±0.088 | 36k |

</details>

**More HP lost with it**

![More HP lost with it](charts/slime-boss-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Bottled Flame](../relics/bottled-flame.md) | +4.66 ±0.20 | +0.801 ±0.101 | 33k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +4.04 ±0.39 | (-0.093 ±0.166) | 9,470 |
| [Golden Idol](../relics/golden-idol.md) | +3.92 ±0.29 | +1.186 ±0.145 | 16k |
| [Regal Pillow](../relics/regal-pillow.md) | +3.02 ±0.13 | (-0.006 ±0.057) | 92k |
| [Tiny Chest](../relics/tiny-chest.md) | +2.89 ±0.14 | +0.357 ±0.068 | 72k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +2.63 ±0.14 | +0.321 ±0.068 | 73k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +2.59 ±0.17 | +0.382 ±0.083 | 47k |
| [Dream Catcher](../relics/dream-catcher.md) | +2.14 ±0.12 | (+0.024 ±0.054) | 97k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/slime-boss-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | -6.47 ±0.11 | -0.478 ±0.056 | 110k |
| [Regen Potion](../potions/regen-potion.md) | -5.93 ±0.19 | (-0.030 ±0.089) | 38k |
| [Cultist Potion](../potions/cultist-potion.md) | -4.20 ±0.15 | -0.548 ±0.075 | 58k |
| [Strength Potion](../potions/strength-potion.md) | -3.41 ±0.12 | -0.373 ±0.056 | 103k |
| [Blood Potion](../potions/blood-potion.md) | -3.29 ±0.27 | -0.139 ±0.102 | 21k |
| [Fear Potion](../potions/fear-potion.md) | -1.82 ±0.13 | (-0.051 ±0.062) | 79k |
| [Liquid Memories](../potions/liquid-memories.md) | -1.67 ±0.13 | -0.396 ±0.061 | 89k |
| [Attack Potion](../potions/attack-potion.md) | -1.66 ±0.11 | -0.497 ±0.052 | 127k |

</details>

**More HP lost with it**

![More HP lost with it](charts/slime-boss-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +3.73 ±0.42 | +0.693 ±0.185 | 8,028 |
| [Liquid Bronze](../potions/liquid-bronze.md) | +2.53 ±0.14 | +0.330 ±0.062 | 74k |
| [Snecko Oil](../potions/snecko-oil.md) | +1.84 ±0.20 | -0.100 ±0.096 | 34k |
| [Elixir](../potions/elixir.md) | +1.72 ±0.13 | +0.211 ±0.062 | 79k |
| [Ancient Potion](../potions/ancient-potion.md) | +1.51 ±0.16 | +0.412 ±0.070 | 59k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.46 ±0.10 | -0.615 ±0.051 | 142k |
| [Essence of Steel](../potions/essence-of-steel.md) | +1.40 ±0.18 | +0.157 ±0.083 | 44k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.98 ±0.16 | +0.180 ±0.071 | 58k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. The card and relic tables there compare runs that were offered the item with runs that were not, which is a fairer test than the one above. See also [events with Slime Boss on the map](../events/boss-slime-boss.md).
