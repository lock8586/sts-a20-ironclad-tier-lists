# The Champ

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/the-champ.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 boss. Ranked 12 of 68 overall, 3 of 3 among Act 2 bosses.

## The short answer

- **It kills 0.48 per 100 fights** at equal HP (0.50 as actually fought, 8,097 deaths in 1.6M fights).
- **It takes 13.7% of max HP** on average, over 9.6 turns. The AI drinks 0.36 potions per fight (32% of fights use one or more).
- **HP going in:** under 35% HP it kills 5.50 per 100; at 85%+ it kills 0.27.
- **Cards that help most here (tested):** Apotheosis, J.A.X., Magnetism.
- **Goes with less HP lost (relics):** [Nilry's Codex](../relics/nilry-s-codex.md), [Runic Pyramid](../relics/runic-pyramid.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Cultist Potion](../potions/cultist-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +2.3, Hand of Greed +1.5, [Immolate](../cards/immolate.md) +1.4.

## HP going in

![HP going in](charts/the-champ-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 5.50 | 9.8% | 0.49 | 11k |
| 35-59% | 1.66 | 12.4% | 0.41 | 111k |
| 60-84% | 0.69 | 12.6% | 0.41 | 370k |
| 85%+ | 0.27 | 14.2% | 0.34 | 1.1M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## What the AI drinks here

![What the AI drinks here](charts/the-champ-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 56k | 3.5% |
| [Strength Potion](../potions/strength-potion.md) | 36k | 2.2% |
| [Cultist Potion](../potions/cultist-potion.md) | 36k | 2.2% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 30k | 1.8% |
| [Colorless Potion](../potions/colorless-potion.md) | 26k | 1.6% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 25k | 1.6% |
| [Elixir](../potions/elixir.md) | 25k | 1.5% |
| [Block Potion](../potions/block-potion.md) | 23k | 1.4% |

</details>

## Cards: tested in this fight

Real decks from the published games fought The Champ twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/the-champ-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +2.27 ±0.85 | (+0.500 ±0.663) | (-0.76 ±1.10) | 1,000 |
| Hand of Greed | +1.45 ±0.84 | (-0.100 ±0.664) | (-0.07 ±1.17) | 1,000 |
| [Immolate](../cards/immolate.md) | +1.39 ±0.81 | (-0.100 ±0.664) | (+0.42 ±1.11) | 1,000 |
| [Cleave](../cards/cleave.md) | +1.39 ±0.84 | (+0.600 ±0.799) | (-0.60 ±1.10) | 1,000 |
| [Clash](../cards/clash.md) | +1.26 ±0.79 | (+0.300 ±0.775) | -1.21 ±1.15 | 1,000 |
| [Twin Strike](../cards/twin-strike.md) | +1.26 ±0.74 | (-0.200 ±0.566) | (+0.53 ±1.10) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.22 ±0.95 | (-0.200 ±0.895) | (-0.86 ±1.30) | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +1.04 ±0.78 | (-0.100 ±0.447) | (-0.22 ±1.06) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/the-champ-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -10.73 ±1.24 | -2.500 ±1.028 | +3.43 ±1.39 | 1,000 |
| J.A.X. | -10.52 ±1.37 | -2.900 ±1.062 | (+0.79 ±1.39) | 1,000 |
| Magnetism | -9.87 ±1.38 | -4.200 ±1.331 | -2.23 ±1.54 | 1,000 |
| [Demon Form](../cards/demon-form.md) | -9.68 ±1.38 | -2.700 ±1.064 | -3.97 ±1.30 | 1,000 |
| [Barricade](../cards/barricade.md) | -6.94 ±1.09 | -1.900 ±0.864 | (+0.09 ±1.17) | 1,000 |
| [Rupture](../cards/rupture.md) | -5.66 ±1.05 | -1.200 ±0.689 | -1.68 ±1.15 | 1,000 |
| [Spot Weakness](../cards/spot-weakness.md) | -5.33 ±1.12 | -1.800 ±0.841 | (-1.22 ±1.26) | 1,000 |
| [Reaper](../cards/reaper.md) | -5.16 ±0.85 | (0.000 ±0.490) | +3.27 ±1.04 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +2.02 ±0.80 | (+0.100 ±0.447) | -1.11 ±1.08 | 1,000 |
| [Defend](../cards/defend.md) | +1.08 ±0.83 | (0.000 ±0.566) | (-0.49 ±1.08) | 1,000 |
| [Bash](../cards/bash.md) | +1.04 ±0.82 | (-0.400 ±0.565) | (-0.38 ±1.07) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +5.00 ±0.23 | +1.551 ±0.135 | 15k |
| Writhe | +4.56 ±0.32 | +0.561 ±0.169 | 7,466 |
| Pain | +4.34 ±0.38 | +0.518 ±0.188 | 5,149 |
| Curse of the Bell | +4.30 ±0.15 | +0.659 ±0.077 | 34k |
| Necronomicurse | +2.62 ±0.15 | +0.249 ±0.080 | 33k |
| Clumsy | -0.29 ±0.26 | -0.165 ±0.131 | 11k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/the-champ-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Nilry's Codex](../relics/nilry-s-codex.md) | -5.54 ±0.11 | -0.544 ±0.059 | 69k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -3.85 ±0.06 | -0.434 ±0.032 | 202k |
| [Pocketwatch](../relics/pocketwatch.md) | -3.05 ±0.10 | -0.332 ±0.049 | 74k |
| [Dead Branch](../relics/dead-branch.md) | -2.89 ±0.10 | -0.292 ±0.047 | 73k |
| [Ice Cream](../relics/ice-cream.md) | -2.53 ±0.11 | -0.331 ±0.054 | 68k |
| [Pandora's Box](../relics/pandora-s-box.md) | -2.09 ±0.07 | -0.313 ±0.034 | 183k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.88 ±0.11 | -0.107 ±0.053 | 65k |
| [Thread and Needle](../relics/thread-and-needle.md) | -1.85 ±0.11 | -0.199 ±0.053 | 66k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-champ-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +4.50 ±0.33 | +0.913 ±0.188 | 7,079 |
| [Calling Bell](../relics/calling-bell.md) | +4.14 ±0.14 | +0.656 ±0.073 | 38k |
| [Tiny House](../relics/tiny-house.md) | +3.23 ±0.18 | +0.544 ±0.099 | 24k |
| [Runic Cube](../relics/runic-cube.md) | +3.21 ±0.08 | +0.171 ±0.040 | 128k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +3.18 ±0.18 | +0.240 ±0.096 | 25k |
| [Busted Crown](../relics/busted-crown.md) | +2.88 ±0.26 | +0.890 ±0.152 | 11k |
| [Pantograph](../relics/pantograph.md) | +2.71 ±0.07 | +0.098 ±0.034 | 130k |
| [Bottled Flame](../relics/bottled-flame.md) | +2.53 ±0.13 | +0.331 ±0.075 | 44k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/the-champ-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.07 ±0.14 | (+0.001 ±0.074) | 34k |
| [Blood Potion](../potions/blood-potion.md) | -2.61 ±0.17 | (+0.017 ±0.079) | 24k |
| [Cultist Potion](../potions/cultist-potion.md) | -2.10 ±0.13 | -0.415 ±0.067 | 49k |
| [Power Potion](../potions/power-potion.md) | -1.82 ±0.10 | -0.097 ±0.052 | 84k |
| [Block Potion](../potions/block-potion.md) | -1.26 ±0.10 | (-0.050 ±0.052) | 74k |
| [Essence of Steel](../potions/essence-of-steel.md) | -1.09 ±0.14 | (-0.009 ±0.074) | 36k |
| [Heart of Iron](../potions/heart-of-iron.md) | -0.97 ±0.14 | (-0.065 ±0.071) | 41k |
| [Skill Potion](../potions/skill-potion.md) | -0.67 ±0.09 | -0.085 ±0.049 | 88k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-champ-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +1.78 ±0.31 | +0.286 ±0.160 | 7,760 |
| [Entropic Brew](../potions/entropic-brew.md) | +1.03 ±0.30 | (+0.089 ±0.177) | 8,652 |
| [Snecko Oil](../potions/snecko-oil.md) | +1.00 ±0.17 | (-0.004 ±0.088) | 27k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.93 ±0.13 | +0.130 ±0.066 | 46k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.67 ±0.11 | +0.157 ±0.058 | 57k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.43 ±0.06 | -0.431 ±0.031 | 284k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.43 ±0.12 | +0.136 ±0.063 | 54k |
| [Strength Potion](../potions/strength-potion.md) | +0.34 ±0.10 | -0.073 ±0.053 | 73k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. Card pages use the same test as above. The relic tables compare runs that were offered the relic with runs that were not, which is a fairer test than the one for relics above. See also [events with The Champ on the map](../events/boss-the-champ.md).
