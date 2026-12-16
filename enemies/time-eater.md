# Time Eater

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/time-eater.html)** · hover for exact numbers, sortable tables

**Tier B** · Act 3 boss. Ranked 6 of 68 overall, 1 of 3 among Act 3 bosses.

## The short answer

- **It kills 0.86 per 100 fights** at equal HP (0.32 as actually fought, 10k deaths in 3.2M fights).
- **It takes 16.0% of max HP** on average, over 8.1 turns. The AI drinks 0.18 potions per fight (16% of fights use one or more).
- **HP going in:** under 35% HP it kills 28.61 per 100; at 85%+ it kills 0.08.
- **Cards that help most here (tested):** Apotheosis, [Reaper](../cards/reaper.md), [Barricade](../cards/barricade.md).
- **Goes with less HP lost (relics):** [Runic Pyramid](../relics/runic-pyramid.md), [Nilry's Codex](../relics/nilry-s-codex.md), [Dead Branch](../relics/dead-branch.md).
- **Goes with less HP lost (potions):** [Duplication Potion](../potions/duplication-potion.md), [Block Potion](../potions/block-potion.md), [Blood Potion](../potions/blood-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Clash](../cards/clash.md) +1.6, [Whirlwind](../cards/whirlwind.md) +1.5, [Wild Strike](../cards/wild-strike.md) +1.3.

## HP going in

![HP going in](charts/time-eater-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 28.61 | 15.6% | 0.44 | 12k |
| 35-59% | 6.54 | 21.4% | 0.27 | 42k |
| 60-84% | 1.03 | 18.8% | 0.18 | 185k |
| 85%+ | 0.08 | 15.8% | 0.18 | 2.9M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/time-eater-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 50 | 0.21 | 16.2% | 8.0 | 1.6M |
| 51 | 0.44 | 15.9% | 8.1 | 1.6M |

</details>

## What the AI drinks here

![What the AI drinks here](charts/time-eater-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Skill Potion](../potions/skill-potion.md) | 38k | 1.2% |
| [Block Potion](../potions/block-potion.md) | 36k | 1.1% |
| [Power Potion](../potions/power-potion.md) | 35k | 1.1% |
| [Swift Potion](../potions/swift-potion.md) | 33k | 1.0% |
| [Blood Potion](../potions/blood-potion.md) | 28k | 0.9% |
| [Elixir](../potions/elixir.md) | 27k | 0.9% |
| [Duplication Potion](../potions/duplication-potion.md) | 27k | 0.9% |
| [Liquid Memories](../potions/liquid-memories.md) | 26k | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Time Eater twice: as they were, and with one copy of the card taken out, played by the same AI (500 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/time-eater-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Clash](../cards/clash.md) | +1.58 ±1.17 | (+0.398 ±0.563) | (-0.26 ±1.23) | 502 |
| [Whirlwind](../cards/whirlwind.md) | +1.45 ±0.98 | (0.000 ±0.558) | (+0.29 ±1.14) | 507 |
| [Wild Strike](../cards/wild-strike.md) | +1.31 ±1.05 | 0.000 ±0.000 | (+0.12 ±1.14) | 497 |
| Swift Strike | +1.05 ±0.95 | 0.000 ±0.000 | (+0.31 ±1.04) | 502 |
| [Immolate](../cards/immolate.md) | +1.01 ±0.97 | (+0.398 ±0.563) | (+0.35 ±1.00) | 502 |

</details>

**Cards that help most**

![Cards that help most](charts/time-eater-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -4.66 ±1.28 | -1.163 ±0.945 | (-1.19 ±1.30) | 516 |
| [Reaper](../cards/reaper.md) | -4.37 ±1.17 | 0.000 ±0.000 | (+0.60 ±1.19) | 481 |
| [Barricade](../cards/barricade.md) | -4.00 ±1.21 | (-0.396 ±0.560) | -2.72 ±1.16 | 505 |
| [Corruption](../cards/corruption.md) | -3.35 ±1.11 | (-0.208 ±0.417) | (-0.38 ±1.10) | 480 |
| [Limit Break](../cards/limit-break.md) | -3.17 ±1.29 | (-0.596 ±0.687) | -1.98 ±1.24 | 503 |
| [Dark Embrace](../cards/dark-embrace.md) | -3.02 ±1.12 | 0.000 ±0.000 | -1.13 ±1.13 | 496 |
| [Demon Form](../cards/demon-form.md) | -2.97 ±1.11 | 0.000 ±0.000 | -2.34 ±1.11 | 507 |
| [Feel No Pain](../cards/feel-no-pain.md) | -2.49 ±1.03 | (-0.416 ±0.587) | -1.15 ±1.15 | 481 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +1.39 ±0.91 | 0.000 ±0.000 | (+0.36 ±1.06) | 484 |
| [Bash](../cards/bash.md) | +1.37 ±0.89 | (-0.202 ±0.404) | +1.12 ±0.98 | 495 |
| [Defend](../cards/defend.md) | +1.05 ±0.87 | (-0.399 ±0.564) | +0.93 ±0.90 | 501 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Normality | +5.29 ±0.22 | +1.355 ±0.168 | 12k |
| Regret | +3.48 ±0.17 | +0.516 ±0.099 | 19k |
| Writhe | +3.45 ±0.13 | +0.483 ±0.090 | 35k |
| Pain | +2.61 ±0.15 | +0.272 ±0.090 | 24k |
| Decay | +2.21 ±0.10 | +0.275 ±0.058 | 52k |
| Shame | +2.01 ±0.14 | +0.118 ±0.081 | 24k |
| Curse of the Bell | +1.99 ±0.06 | +0.234 ±0.033 | 137k |
| Doubt | +1.84 ±0.15 | +0.189 ±0.085 | 23k |
| Necronomicurse | +1.34 ±0.09 | +0.087 ±0.047 | 67k |
| Injury | +1.31 ±0.13 | (+0.062 ±0.069) | 29k |
| Parasite | +1.19 ±0.06 | +0.092 ±0.031 | 160k |
| Clumsy | +0.30 ±0.10 | (+0.038 ±0.050) | 47k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/time-eater-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Runic Pyramid](../relics/runic-pyramid.md) | -2.73 ±0.03 | -0.165 ±0.011 | 764k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.09 ±0.06 | -0.127 ±0.026 | 136k |
| [Dead Branch](../relics/dead-branch.md) | -1.88 ±0.05 | -0.101 ±0.018 | 233k |
| [Pocketwatch](../relics/pocketwatch.md) | -1.83 ±0.04 | -0.129 ±0.018 | 271k |
| [Snecko Eye](../relics/snecko-eye.md) | -1.64 ±0.04 | -0.122 ±0.018 | 360k |
| [Ice Cream](../relics/ice-cream.md) | -1.47 ±0.04 | -0.115 ±0.019 | 263k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.26 ±0.05 | -0.055 ±0.020 | 243k |
| [Calipers](../relics/calipers.md) | -1.21 ±0.05 | -0.077 ±0.021 | 248k |

</details>

**More HP lost with it**

![More HP lost with it](charts/time-eater-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sacred Bark](../relics/sacred-bark.md) | +3.06 ±0.15 | +0.202 ±0.085 | 23k |
| [Bottled Flame](../relics/bottled-flame.md) | +2.72 ±0.07 | +0.223 ±0.042 | 111k |
| [Busted Crown](../relics/busted-crown.md) | +2.61 ±0.09 | +0.225 ±0.057 | 66k |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +2.27 ±0.20 | +0.303 ±0.124 | 14k |
| [Ectoplasm](../relics/ectoplasm.md) | +2.23 ±0.11 | +0.251 ±0.065 | 43k |
| [Pantograph](../relics/pantograph.md) | +2.20 ±0.04 | +0.101 ±0.012 | 370k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +2.20 ±0.09 | +0.194 ±0.057 | 61k |
| [Regal Pillow](../relics/regal-pillow.md) | +2.01 ±0.05 | +0.164 ±0.027 | 258k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/time-eater-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Duplication Potion](../potions/duplication-potion.md) | -0.59 ±0.06 | (-0.014 ±0.028) | 116k |
| [Block Potion](../potions/block-potion.md) | -0.52 ±0.05 | (-0.013 ±0.020) | 194k |
| [Blood Potion](../potions/blood-potion.md) | -0.47 ±0.05 | (-0.017 ±0.021) | 169k |
| [Explosive Potion](../potions/explosive-potion.md) | -0.30 ±0.07 | +0.051 ±0.031 | 110k |
| [Energy Potion](../potions/energy-potion.md) | -0.28 ±0.05 | -0.032 ±0.024 | 170k |
| [Fire Potion](../potions/fire-potion.md) | -0.24 ±0.06 | (+0.003 ±0.026) | 146k |
| [Weak Potion](../potions/weak-potion.md) | -0.17 ±0.06 | -0.039 ±0.025 | 157k |
| [Liquid Memories](../potions/liquid-memories.md) | -0.11 ±0.04 | (+0.001 ±0.018) | 298k |

</details>

**More HP lost with it**

![More HP lost with it](charts/time-eater-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Entropic Brew](../potions/entropic-brew.md) | +3.61 ±0.17 | (+0.094 ±0.100) | 18k |
| [Snecko Oil](../potions/snecko-oil.md) | +1.62 ±0.09 | +0.138 ±0.051 | 60k |
| [Dexterity Potion](../potions/dexterity-potion.md) | +1.14 ±0.09 | (+0.014 ±0.042) | 66k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.91 ±0.09 | +0.066 ±0.046 | 62k |
| [Speed Potion](../potions/speed-potion.md) | +0.89 ±0.09 | +0.111 ±0.044 | 58k |
| [Strength Potion](../potions/strength-potion.md) | +0.75 ±0.08 | (+0.023 ±0.037) | 85k |
| [Smoke Bomb](../potions/smoke-bomb.md) | +0.73 ±0.23 | (+0.095 ±0.117) | 9,800 |
| [Cultist Potion](../potions/cultist-potion.md) | +0.43 ±0.10 | (-0.037 ±0.049) | 49k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. Card pages use the same test as above. The relic tables compare runs that were offered the relic with runs that were not, which is a fairer test than the one for relics above. See also [events with Time Eater on the map](../events/boss-time-eater.md).
