# Slime Boss

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/slime-boss.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 1 boss. Ranked 11 of 68 overall, 2 of 3 among Act 1 bosses.

## The short answer

- **It kills 0.56 per 100 fights** at equal HP (0.74 as actually fought, 12k deaths in 1.7M fights).
- **It takes 21.9% of max HP** on average, over 8.3 turns. The AI drinks 0.49 potions per fight (43% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.96 per 100; at 85%+ it kills 0.42.
- **Cards that help most here (tested):** Apotheosis, [Fire Breathing](../cards/fire-breathing.md), Metamorphosis.
- **Goes with less HP lost (relics):** [Brimstone](../relics/brimstone.md), [Fossilized Helix](../relics/fossilized-helix.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Power Potion](../potions/power-potion.md), [Regen Potion](../potions/regen-potion.md), [Cultist Potion](../potions/cultist-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Disarm](../cards/disarm.md) +2.4, [Entrench](../cards/entrench.md) +1.8.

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

## Cards: tested in this fight

Real decks from the published games fought Slime Boss twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/slime-boss-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Disarm](../cards/disarm.md) | +2.36 ±1.30 | +1.500 ±1.454 | +12.85 ±1.51 | 1,000 |
| [Entrench](../cards/entrench.md) | +1.76 ±1.32 | (+0.900 ±1.248) | (+0.23 ±1.53) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/slime-boss-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -19.95 ±1.56 | -9.600 ±1.969 | +3.44 ±1.69 | 1,000 |
| [Fire Breathing](../cards/fire-breathing.md) | -18.70 ±1.57 | -8.800 ±1.837 | -12.67 ±1.60 | 1,000 |
| Metamorphosis | -17.07 ±1.78 | -14.300 ±2.286 | -5.42 ±1.83 | 1,000 |
| Magnetism | -11.01 ±1.59 | -9.400 ±1.993 | (+0.60 ±1.72) | 1,000 |
| [Demon Form](../cards/demon-form.md) | -10.96 ±1.62 | -8.000 ±1.785 | -1.71 ±1.63 | 1,000 |
| [Evolve](../cards/evolve.md) | -9.51 ±1.47 | -5.700 ±1.547 | -4.21 ±1.62 | 1,000 |
| [Bludgeon](../cards/bludgeon.md) | -9.40 ±1.52 | -6.700 ±1.750 | -5.54 ±1.63 | 1,000 |
| [Immolate](../cards/immolate.md) | -9.14 ±1.45 | -5.700 ±1.547 | -7.04 ±1.65 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Defend](../cards/defend.md) | +2.13 ±1.27 | (-0.300 ±1.249) | (+1.05 ±1.51) | 1,000 |
| [Strike](../cards/strike.md) | +1.59 ±1.21 | (0.000 ±1.201) | (-1.20 ±1.47) | 1,000 |
| [Bash](../cards/bash.md) | (-0.51 ±1.25) | -1.800 ±1.292 | (+0.35 ±1.52) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +4.97 ±0.50 | +1.299 ±0.236 | 5,449 |
| Pain | +1.36 ±0.32 | (-0.108 ±0.138) | 13k |
| Doubt | (+0.16 ±0.44) | +0.579 ±0.209 | 6,845 |
| Clumsy | -1.73 ±0.37 | -0.195 ±0.164 | 10k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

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

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. Card pages use the same test as above. The relic tables compare runs that were offered the relic with runs that were not, which is a fairer test than the one for relics above. See also [events with Slime Boss on the map](../events/boss-slime-boss.md).
