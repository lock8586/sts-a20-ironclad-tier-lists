# Bronze Automaton

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/bronze-automaton.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 2 boss. Ranked 5 of 68 overall, 2 of 3 among Act 2 bosses.

## The short answer

- **It kills 0.92 per 100 fights** at equal HP (0.87 as actually fought, 14k deaths in 1.6M fights).
- **It takes 17.8% of max HP** on average, over 7.8 turns. The AI drinks 0.51 potions per fight (42% of fights use one or more).
- **HP going in:** under 35% HP it kills 12.86 per 100; at 85%+ it kills 0.46.
- **Cards that help most here (tested):** Apotheosis, J.A.X., [Corruption](../cards/corruption.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Power Potion](../potions/power-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +2.5, Bite +2.1, [Clash](../cards/clash.md) +2.0.

## HP going in

![HP going in](charts/bronze-automaton-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 12.86 | 11.2% | 0.79 | 6,329 |
| 35-59% | 3.57 | 14.6% | 0.63 | 81k |
| 60-84% | 1.35 | 16.2% | 0.58 | 363k |
| 85%+ | 0.46 | 18.5% | 0.47 | 1.2M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## What the AI drinks here

![What the AI drinks here](charts/bronze-automaton-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 78k | 4.9% |
| [Strength Potion](../potions/strength-potion.md) | 54k | 3.3% |
| [Cultist Potion](../potions/cultist-potion.md) | 45k | 2.8% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 37k | 2.3% |
| [Energy Potion](../potions/energy-potion.md) | 35k | 2.2% |
| [Elixir](../potions/elixir.md) | 34k | 2.1% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 34k | 2.1% |
| [Colorless Potion](../potions/colorless-potion.md) | 33k | 2.1% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Bronze Automaton twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/bronze-automaton-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +2.49 ±1.08 | +1.000 ±0.936 | (-0.43 ±1.19) | 1,000 |
| Bite | +2.11 ±1.27 | (+0.600 ±1.058) | (+0.37 ±1.40) | 1,000 |
| [Clash](../cards/clash.md) | +2.01 ±1.13 | (-0.700 ±1.000) | (-0.09 ±1.25) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +1.96 ±1.29 | (+0.900 ±1.038) | (+0.25 ±1.43) | 1,000 |
| [Headbutt](../cards/headbutt.md) | +1.61 ±0.94 | (+0.300 ±0.600) | +1.02 ±1.01 | 1,000 |
| [Cleave](../cards/cleave.md) | +1.60 ±1.06 | (-0.200 ±0.938) | (-0.30 ±1.13) | 1,000 |
| Hand of Greed | +1.50 ±1.10 | (+0.600 ±0.692) | (-0.01 ±1.18) | 1,000 |
| [Hemokinesis](../cards/hemokinesis.md) | +1.37 ±1.03 | (+0.100 ±0.775) | (+0.29 ±1.15) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/bronze-automaton-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -13.50 ±1.51 | -3.900 ±1.319 | (-0.73 ±1.38) | 1,000 |
| J.A.X. | -11.46 ±1.60 | -3.400 ±1.279 | (-0.62 ±1.50) | 1,000 |
| [Corruption](../cards/corruption.md) | -11.43 ±1.33 | -2.800 ±1.082 | -2.99 ±1.22 | 1,000 |
| [Reaper](../cards/reaper.md) | -8.14 ±1.10 | -0.700 ±0.662 | -1.19 ±1.09 | 1,000 |
| [Barricade](../cards/barricade.md) | -7.18 ±1.23 | -1.300 ±0.913 | (-0.28 ±1.17) | 1,000 |
| Magnetism | -6.73 ±1.42 | -3.000 ±1.219 | +2.47 ±1.49 | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | -5.62 ±1.18 | -1.500 ±0.867 | (-0.86 ±1.22) | 1,000 |
| [Second Wind](../cards/second-wind.md) | -5.60 ±1.15 | (-0.500 ±0.663) | -1.38 ±1.10 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +3.22 ±1.02 | +0.800 ±0.564 | (+0.69 ±1.07) | 1,000 |
| [Defend](../cards/defend.md) | +2.01 ±1.03 | (+0.500 ±0.663) | (+0.91 ±1.19) | 1,000 |
| [Bash](../cards/bash.md) | +1.70 ±0.99 | (+0.500 ±0.663) | (+0.61 ±1.15) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Writhe | +7.09 ±0.40 | +1.739 ±0.223 | 7,075 |
| Decay | +6.72 ±0.28 | +2.575 ±0.180 | 15k |
| Curse of the Bell | +6.50 ±0.18 | +1.367 ±0.098 | 34k |
| Necronomicurse | +1.97 ±0.18 | (+0.073 ±0.104) | 34k |
| Clumsy | -0.48 ±0.33 | -0.182 ±0.175 | 11k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/bronze-automaton-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -6.06 ±0.08 | -0.753 ±0.042 | 203k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -4.81 ±0.13 | -0.618 ±0.077 | 68k |
| [Pocketwatch](../relics/pocketwatch.md) | -4.69 ±0.12 | -0.625 ±0.064 | 75k |
| [Dead Branch](../relics/dead-branch.md) | -3.98 ±0.13 | -0.400 ±0.061 | 73k |
| [Pandora's Box](../relics/pandora-s-box.md) | -3.95 ±0.08 | -0.550 ±0.045 | 183k |
| [Ice Cream](../relics/ice-cream.md) | -3.83 ±0.13 | -0.511 ±0.070 | 69k |
| [The Abacus](../relics/the-abacus.md) | -2.51 ±0.10 | -0.362 ±0.058 | 118k |
| [Calipers](../relics/calipers.md) | -2.23 ±0.13 | -0.223 ±0.073 | 66k |

</details>

**More HP lost with it**

![More HP lost with it](charts/bronze-automaton-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +8.40 ±0.40 | +1.889 ±0.238 | 7,183 |
| [Calling Bell](../relics/calling-bell.md) | +6.43 ±0.18 | +1.357 ±0.093 | 38k |
| [Tiny House](../relics/tiny-house.md) | +5.10 ±0.22 | +1.245 ±0.128 | 24k |
| [Busted Crown](../relics/busted-crown.md) | +4.95 ±0.32 | +1.353 ±0.198 | 11k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +4.57 ±0.21 | +0.595 ±0.121 | 26k |
| [Runic Cube](../relics/runic-cube.md) | +4.36 ±0.10 | +0.493 ±0.052 | 127k |
| [Velvet Choker](../relics/velvet-choker.md) | +4.05 ±0.17 | +0.435 ±0.096 | 39k |
| [Black Blood](../relics/black-blood.md) | +3.62 ±0.37 | +1.523 ±0.194 | 8,203 |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/bronze-automaton-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -3.68 ±0.18 | (-0.014 ±0.095) | 36k |
| [Power Potion](../potions/power-potion.md) | -3.45 ±0.11 | -0.416 ±0.064 | 100k |
| [Blood Potion](../potions/blood-potion.md) | -3.05 ±0.19 | (-0.024 ±0.093) | 30k |
| [Block Potion](../potions/block-potion.md) | -1.56 ±0.12 | -0.177 ±0.067 | 76k |
| [Elixir](../potions/elixir.md) | -1.53 ±0.11 | -0.311 ±0.062 | 97k |
| [Cultist Potion](../potions/cultist-potion.md) | -1.43 ±0.15 | -0.403 ±0.085 | 52k |
| [Heart of Iron](../potions/heart-of-iron.md) | -1.36 ±0.16 | -0.251 ±0.089 | 45k |
| [Skill Potion](../potions/skill-potion.md) | -1.21 ±0.11 | -0.136 ±0.061 | 98k |

</details>

**More HP lost with it**

![More HP lost with it](charts/bronze-automaton-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +2.38 ±0.40 | +0.493 ±0.212 | 7,282 |
| [Snecko Oil](../potions/snecko-oil.md) | +2.21 ±0.20 | +0.115 ±0.112 | 29k |
| [Ancient Potion](../potions/ancient-potion.md) | +2.04 ±0.16 | +0.427 ±0.086 | 46k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.86 ±0.07 | -0.900 ±0.041 | 283k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.64 ±0.31 | (-0.051 ±0.189) | 12k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.34 ±0.14 | +0.114 ±0.080 | 59k |
| [Fear Potion](../potions/fear-potion.md) | +0.21 ±0.13 | +0.079 ±0.070 | 71k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. Card pages use the same test as above. The relic tables compare runs that were offered the relic with runs that were not, which is a fairer test than the one for relics above. See also [events with Bronze Automaton on the map](../events/boss-bronze-automaton.md).
