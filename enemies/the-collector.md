# The Collector

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/the-collector.html)** · hover for exact numbers, sortable tables

**Tier A** · Act 2 boss. Ranked 2 of 68 overall, 1 of 3 among Act 2 bosses.

## The short answer

- **It kills 1.24 per 100 fights** at equal HP (1.15 as actually fought, 19k deaths in 1.6M fights).
- **It takes 20.7% of max HP** on average, over 6.9 turns. The AI drinks 0.59 potions per fight (48% of fights use one or more).
- **HP going in:** under 35% HP it kills 15.28 per 100; at 85%+ it kills 0.66.
- **Cards that help most here (tested):** Apotheosis, [Corruption](../cards/corruption.md), J.A.X..
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Dead Branch](../relics/dead-branch.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Power Potion](../potions/power-potion.md), [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +3.6, [Clash](../cards/clash.md) +2.9, Bite +2.6.

## HP going in

![HP going in](charts/the-collector-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 15.28 | 12.5% | 0.93 | 5,824 |
| 35-59% | 4.77 | 17.3% | 0.76 | 73k |
| 60-84% | 1.79 | 19.1% | 0.68 | 356k |
| 85%+ | 0.66 | 21.5% | 0.55 | 1.2M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## What the AI drinks here

![What the AI drinks here](charts/the-collector-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Power Potion](../potions/power-potion.md) | 88k | 5.4% |
| [Strength Potion](../potions/strength-potion.md) | 59k | 3.7% |
| [Cultist Potion](../potions/cultist-potion.md) | 45k | 2.8% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 41k | 2.5% |
| [Energy Potion](../potions/energy-potion.md) | 40k | 2.5% |
| [Colorless Potion](../potions/colorless-potion.md) | 39k | 2.4% |
| [Swift Potion](../potions/swift-potion.md) | 39k | 2.4% |
| [Skill Potion](../potions/skill-potion.md) | 38k | 2.3% |

</details>

## Cards: tested in this fight

Real decks from the published games fought The Collector twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/the-collector-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +3.57 ±1.07 | +1.800 ±0.974 | +1.19 ±1.15 | 1,000 |
| [Clash](../cards/clash.md) | +2.94 ±1.27 | (+0.800 ±1.166) | (+1.30 ±1.33) | 1,000 |
| Bite | +2.63 ±1.34 | +1.500 ±1.246 | (+1.14 ±1.46) | 1,000 |
| [Cleave](../cards/cleave.md) | +2.39 ±1.15 | (0.000 ±0.980) | (+0.90 ±1.19) | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +2.20 ±1.21 | +1.400 ±1.016 | (+0.60 ±1.33) | 1,000 |
| Hand of Greed | +1.55 ±1.13 | (+0.600 ±0.894) | (+0.08 ±1.14) | 1,000 |
| [Clothesline](../cards/clothesline.md) | +1.33 ±1.13 | (-0.400 ±0.938) | +1.21 ±1.19 | 1,000 |
| [Twin Strike](../cards/twin-strike.md) | +1.31 ±1.12 | (-0.200 ±0.980) | (+0.60 ±1.15) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/the-collector-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -14.82 ±1.53 | -5.300 ±1.446 | -2.70 ±1.42 | 1,000 |
| [Corruption](../cards/corruption.md) | -12.07 ±1.46 | -1.900 ±1.108 | -3.93 ±1.29 | 1,000 |
| J.A.X. | -11.16 ±1.57 | -4.000 ±1.303 | (-0.17 ±1.48) | 1,000 |
| [Reaper](../cards/reaper.md) | -8.73 ±1.14 | (-0.100 ±0.721) | -2.08 ±1.09 | 1,000 |
| Magnetism | -8.55 ±1.52 | -4.000 ±1.421 | (-0.24 ±1.54) | 1,000 |
| [Barricade](../cards/barricade.md) | -6.87 ±1.30 | -2.600 ±1.046 | (+0.19 ±1.23) | 1,000 |
| [Demon Form](../cards/demon-form.md) | -6.19 ±1.44 | -2.900 ±1.268 | (+1.27 ±1.30) | 1,000 |
| [Dark Embrace](../cards/dark-embrace.md) | -6.03 ±1.25 | -1.400 ±1.016 | -1.47 ±1.19 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +3.04 ±1.08 | (+0.500 ±0.916) | (+0.42 ±1.12) | 1,000 |
| [Bash](../cards/bash.md) | +1.15 ±1.11 | (0.000 ±0.895) | (-0.22 ±1.13) | 1,000 |
| [Defend](../cards/defend.md) | +1.13 ±1.10 | (-0.300 ±0.917) | (-0.42 ±1.18) | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Writhe | +7.77 ±0.43 | +1.980 ±0.255 | 7,262 |
| Decay | +7.63 ±0.31 | +3.556 ±0.208 | 15k |
| Curse of the Bell | +5.75 ±0.20 | +1.422 ±0.114 | 35k |
| Necronomicurse | +1.92 ±0.20 | +0.172 ±0.120 | 35k |
| Clumsy | (-0.29 ±0.36) | -0.206 ±0.203 | 11k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/the-collector-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -6.43 ±0.09 | -0.982 ±0.048 | 202k |
| [Dead Branch](../relics/dead-branch.md) | -5.33 ±0.14 | -0.646 ±0.071 | 73k |
| [Pocketwatch](../relics/pocketwatch.md) | -4.60 ±0.14 | -0.779 ±0.074 | 75k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -4.54 ±0.14 | -0.704 ±0.087 | 68k |
| [Pandora's Box](../relics/pandora-s-box.md) | -4.01 ±0.09 | -0.687 ±0.052 | 181k |
| [Brimstone](../relics/brimstone.md) | -3.88 ±0.22 | -0.813 ±0.135 | 27k |
| [Ice Cream](../relics/ice-cream.md) | -3.81 ±0.14 | -0.681 ±0.081 | 69k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | -2.93 ±0.14 | -0.623 ±0.080 | 68k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-collector-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +8.37 ±0.44 | +2.564 ±0.274 | 7,050 |
| [Busted Crown](../relics/busted-crown.md) | +6.47 ±0.35 | +1.477 ±0.219 | 11k |
| [Velvet Choker](../relics/velvet-choker.md) | +5.98 ±0.19 | +0.952 ±0.109 | 39k |
| [Calling Bell](../relics/calling-bell.md) | +5.70 ±0.19 | +1.429 ±0.108 | 39k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +5.15 ±0.23 | +0.761 ±0.135 | 27k |
| [Fusion Hammer](../relics/fusion-hammer.md) | +4.77 ±0.10 | +0.344 ±0.055 | 132k |
| [Sozu](../relics/sozu.md) | +4.30 ±0.16 | +1.046 ±0.090 | 56k |
| [Tiny House](../relics/tiny-house.md) | +4.13 ±0.24 | +1.114 ±0.146 | 24k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/the-collector-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | -3.99 ±0.11 | -0.564 ±0.070 | 111k |
| [Regen Potion](../potions/regen-potion.md) | -3.62 ±0.19 | (+0.084 ±0.109) | 37k |
| [Blood Potion](../potions/blood-potion.md) | -3.54 ±0.20 | -0.178 ±0.103 | 34k |
| [Block Potion](../potions/block-potion.md) | -1.87 ±0.13 | -0.183 ±0.077 | 76k |
| [Distilled Chaos](../potions/distilled-chaos.md) | -1.68 ±0.12 | -0.333 ±0.069 | 105k |
| [Heart of Iron](../potions/heart-of-iron.md) | -1.61 ±0.17 | -0.516 ±0.100 | 48k |
| [Skill Potion](../potions/skill-potion.md) | -1.53 ±0.12 | -0.215 ±0.070 | 101k |
| [Duplication Potion](../potions/duplication-potion.md) | -1.44 ±0.15 | -0.225 ±0.086 | 63k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-collector-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +2.67 ±0.43 | +0.811 ±0.248 | 7,018 |
| [Snecko Oil](../potions/snecko-oil.md) | +2.06 ±0.21 | +0.220 ±0.128 | 29k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.02 ±0.08 | -1.055 ±0.047 | 284k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.54 ±0.15 | +0.115 ±0.086 | 58k |
| [Fear Potion](../potions/fear-potion.md) | +0.37 ±0.14 | (+0.009 ±0.080) | 71k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.27 ±0.15 | +0.121 ±0.090 | 61k |
| [Ancient Potion](../potions/ancient-potion.md) | +0.25 ±0.17 | -0.184 ±0.099 | 46k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +0.23 ±0.17 | +0.098 ±0.098 | 47k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. Card pages use the same test as above. The relic tables compare runs that were offered the relic with runs that were not, which is a fairer test than the one for relics above. See also [events with The Collector on the map](../events/boss-the-collector.md).
