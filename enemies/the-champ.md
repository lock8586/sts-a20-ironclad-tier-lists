# The Champ

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/the-champ.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 2 boss. Ranked 12 of 68 overall, 3 of 3 among Act 2 bosses.

## The short answer

- **It kills 0.48 per 100 fights** at equal HP (0.50 as actually fought, 8,097 deaths in 1.6M fights).
- **It takes 13.7% of max HP** on average, over 9.6 turns. The AI drinks 0.36 potions per fight (32% of fights use one or more).
- **HP going in:** under 35% HP it kills 5.50 per 100; at 85%+ it kills 0.27.
- **Goes with less HP lost (cards):** [Reaper](../cards/reaper.md), [Demon Form](../cards/demon-form.md), [Barricade](../cards/barricade.md).
- **Goes with less HP lost (relics):** [Nilry's Codex](../relics/nilry-s-codex.md), [Runic Pyramid](../relics/runic-pyramid.md), [Pocketwatch](../relics/pocketwatch.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Cultist Potion](../potions/cultist-potion.md).
- **⚠️ Cards to watch out for** (extra HP lost with them, in points of max HP; curses aside): Apparition +4.1, [Perfected Strike](../cards/perfected-strike.md) +2.8, [Clash](../cards/clash.md) +2.7.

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

## Cards, relics and potions that go with doing better or worse

Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which cards and relics a run holds is mostly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Cards

**Cards to watch out for**

![Cards to watch out for](charts/the-champ-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Apparition | +4.14 ±0.15 | +1.494 ±0.074 | 32k |
| [Perfected Strike](../cards/perfected-strike.md) | +2.82 ±0.17 | +0.632 ±0.086 | 27k |
| [Clash](../cards/clash.md) | +2.72 ±0.24 | +0.529 ±0.129 | 13k |
| Trip | +2.22 ±0.32 | +0.492 ±0.170 | 7,346 |
| [Defend](../cards/defend.md) | +2.09 ±0.07 | +0.314 ±0.034 | 1.4M |
| [Strike](../cards/strike.md) | +2.09 ±0.05 | +0.273 ±0.025 | 1.1M |
| [Immolate](../cards/immolate.md) | +1.96 ±0.07 | +0.284 ±0.035 | 180k |
| [Bludgeon](../cards/bludgeon.md) | +1.36 ±0.09 | +0.163 ±0.046 | 97k |

</details>

**Curses are left out of the card lists here**: that they hurt is no surprise, and they would crowd out the rest. Their numbers against this fight are in the table below (in brackets: cannot be told from no effect).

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

**Less HP lost with it**

![Less HP lost with it](charts/the-champ-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Reaper](../cards/reaper.md) | -4.05 ±0.05 | (-0.006 ±0.022) | 488k |
| [Demon Form](../cards/demon-form.md) | -3.44 ±0.07 | -0.461 ±0.034 | 193k |
| [Barricade](../cards/barricade.md) | -3.35 ±0.06 | -0.417 ±0.034 | 213k |
| [Burning Pact](../cards/burning-pact.md) | -2.11 ±0.04 | -0.373 ±0.023 | 645k |
| [Feel No Pain](../cards/feel-no-pain.md) | -1.82 ±0.04 | -0.230 ±0.023 | 879k |
| [Limit Break](../cards/limit-break.md) | -1.77 ±0.10 | -0.161 ±0.050 | 83k |
| Bite | -1.47 ±0.20 | +0.817 ±0.093 | 17k |
| [Dark Embrace](../cards/dark-embrace.md) | -1.45 ±0.04 | -0.261 ±0.022 | 797k |

</details>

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

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. The card and relic tables there compare runs that were offered the item with runs that were not, which is a fairer test than the one above. See also [events with The Champ on the map](../events/boss-the-champ.md).
