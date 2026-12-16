# Snecko

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/snecko.html)** · hover for exact numbers, sortable tables

**Tier D** · Act 2 hallway fight. Ranked 37 of 68 overall, 7 of 13 among Act 2 hallway fights.

## The short answer

- **It kills 0.07 per 100 fights** at equal HP (0.12 as actually fought, 2,806 deaths in 2.4M fights).
- **It takes 7.6% of max HP** on average, over 4.9 turns. The AI drinks 0.21 potions per fight (20% of fights use one or more).
- **HP going in:** under 35% HP it kills 4.44 per 100; at 85%+ it kills 0.01.
- **Cards that help most here (tested):** [Corruption](../cards/corruption.md), [Reaper](../cards/reaper.md), Apotheosis.
- **Goes with less HP lost (relics):** [Snecko Eye](../relics/snecko-eye.md), [Pocketwatch](../relics/pocketwatch.md), [Nilry's Codex](../relics/nilry-s-codex.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Smoke Bomb](../potions/smoke-bomb.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Cleave](../cards/cleave.md) +1.3, [Anger](../cards/anger.md) +1.3, Metamorphosis +1.3.

## HP going in

![HP going in](charts/snecko-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 4.44 | 6.9% | 0.30 | 35k |
| 35-59% | 0.38 | 8.1% | 0.22 | 208k |
| 60-84% | 0.05 | 7.8% | 0.25 | 703k |
| 85%+ | 0.01 | 7.4% | 0.19 | 1.4M |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## By floor

![By floor](charts/snecko-by-floor.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Floor | Deaths per 100 | HP lost | Turns | n fights |
|---|---:|---:|---:|---:|
| 20 | 0.14 | 10.0% | 4.9 | 89k |
| 21 | 0.15 | 9.9% | 5.0 | 222k |
| 22 | 0.18 | 9.6% | 5.0 | 312k |
| 23 | 0.29 | 8.9% | 5.1 | 21k |
| 24 | 0.11 | 8.6% | 5.0 | 222k |
| 25 | 0.18 | 8.0% | 5.0 | 189k |
| 27 | 0.13 | 7.1% | 4.9 | 213k |
| 28 | 0.10 | 6.7% | 4.9 | 265k |
| 29 | 0.08 | 6.3% | 4.9 | 257k |
| 30 | 0.07 | 6.0% | 4.9 | 257k |
| 31 | 0.07 | 5.9% | 4.9 | 331k |

</details>

## What the AI drinks here

![What the AI drinks here](charts/snecko-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Ancient Potion](../potions/ancient-potion.md) | 33k | 1.4% |
| [Swift Potion](../potions/swift-potion.md) | 26k | 1.1% |
| [Block Potion](../potions/block-potion.md) | 24k | 1.0% |
| [Regen Potion](../potions/regen-potion.md) | 23k | 1.0% |
| [Skill Potion](../potions/skill-potion.md) | 22k | 0.9% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 21k | 0.9% |
| [Colorless Potion](../potions/colorless-potion.md) | 20k | 0.9% |
| [Speed Potion](../potions/speed-potion.md) | 20k | 0.8% |

</details>

## Cards: tested in this fight

Real decks from the published games fought Snecko twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/snecko-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Cleave](../cards/cleave.md) | +1.31 ±0.63 | (-0.100 ±0.447) | (+0.19 ±0.62) | 1,000 |
| [Anger](../cards/anger.md) | +1.30 ±0.59 | (+0.100 ±0.200) | +1.37 ±0.64 | 1,000 |
| Metamorphosis | +1.26 ±0.66 | (+0.200 ±0.283) | +0.92 ±0.70 | 1,000 |
| [Rampage](../cards/rampage.md) | +1.10 ±0.59 | (0.000 ±0.283) | (+0.19 ±0.59) | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +0.99 ±0.59 | +0.500 ±0.446 | (+0.45 ±0.60) | 1,000 |
| [Searing Blow](../cards/searing-blow.md) | +0.81 ±0.62 | (+0.100 ±0.200) | -0.66 ±0.66 | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +0.79 ±0.51 | (-0.100 ±0.200) | (-0.13 ±0.53) | 1,000 |
| [Clash](../cards/clash.md) | +0.79 ±0.65 | (+0.100 ±0.529) | (-0.39 ±0.67) | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/snecko-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Corruption](../cards/corruption.md) | -4.12 ±0.63 | (-0.100 ±0.200) | -1.47 ±0.62 | 1,000 |
| [Reaper](../cards/reaper.md) | -3.65 ±0.61 | (0.000 ±0.283) | +1.62 ±0.55 | 1,000 |
| Apotheosis | -3.32 ±0.66 | (-0.300 ±0.447) | +0.73 ±0.66 | 1,000 |
| Bandage Up | -2.47 ±0.63 | 0.000 ±0.000 | (+0.42 ±0.61) | 1,000 |
| [Feed](../cards/feed.md) | -2.44 ±0.55 | (-0.100 ±0.347) | (+0.48 ±0.56) | 1,000 |
| [Fiend Fire](../cards/fiend-fire.md) | -2.23 ±0.70 | (+0.200 ±0.283) | -0.70 ±0.66 | 1,000 |
| [Shockwave](../cards/shockwave.md) | -2.20 ±0.59 | (-0.200 ±0.283) | (-0.45 ±0.58) | 1,000 |
| Panacea | -1.87 ±1.31 | 0.000 ±0.000 | (-0.57 ±1.23) | 340 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +0.94 ±0.54 | (-0.100 ±0.200) | (-0.11 ±0.54) | 1,000 |
| [Defend](../cards/defend.md) | (+0.32 ±0.55) | (-0.100 ±0.200) | (-0.27 ±0.54) | 1,000 |
| [Bash](../cards/bash.md) | (-0.06 ±0.59) | (-0.100 ±0.200) | -0.87 ±0.60 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +3.67 ±0.15 | +0.463 ±0.074 | 20k |
| Curse of the Bell | +2.34 ±0.09 | +0.206 ±0.037 | 48k |
| Pain | +2.30 ±0.20 | (+0.053 ±0.077) | 9,228 |
| Writhe | +1.78 ±0.23 | (+0.036 ±0.084) | 7,573 |
| Clumsy | (+0.10 ±0.15) | (+0.037 ±0.054) | 15k |
| Necronomicurse | -1.82 ±0.11 | -0.135 ±0.050 | 34k |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/snecko-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Snecko Eye](../relics/snecko-eye.md) | -2.92 ±0.04 | -0.069 ±0.013 | 186k |
| [Pocketwatch](../relics/pocketwatch.md) | -2.67 ±0.06 | -0.054 ±0.017 | 85k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | -2.20 ±0.09 | -0.077 ±0.033 | 55k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -1.89 ±0.07 | -0.035 ±0.020 | 70k |
| [Clockwork Souvenir](../relics/clockwork-souvenir.md) | -1.88 ±0.07 | -0.061 ±0.022 | 75k |
| [Enchiridion](../relics/enchiridion.md) | -1.86 ±0.09 | -0.059 ±0.033 | 58k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | -1.79 ±0.07 | (-0.018 ±0.023) | 70k |
| [Runic Pyramid](../relics/runic-pyramid.md) | -1.64 ±0.03 | +0.053 ±0.010 | 325k |

</details>

**More HP lost with it**

![More HP lost with it](charts/snecko-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Sacred Bark](../relics/sacred-bark.md) | +3.02 ±0.27 | +0.234 ±0.119 | 5,182 |
| [Tiny House](../relics/tiny-house.md) | +2.78 ±0.11 | +0.131 ±0.045 | 33k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | +2.58 ±0.07 | +0.106 ±0.027 | 77k |
| [Black Star](../relics/black-star.md) | +2.43 ±0.26 | (+0.065 ±0.098) | 5,472 |
| [N'loth's Gift](../relics/n-loth-s-gift.md) | +2.36 ±0.25 | +0.172 ±0.104 | 6,344 |
| [Calling Bell](../relics/calling-bell.md) | +2.29 ±0.09 | +0.194 ±0.035 | 53k |
| [Runic Cube](../relics/runic-cube.md) | +2.22 ±0.05 | +0.029 ±0.017 | 178k |
| [Empty Cage](../relics/empty-cage.md) | +1.80 ±0.09 | +0.105 ±0.035 | 52k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/snecko-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -4.63 ±0.09 | -0.088 ±0.031 | 47k |
| [Blood Potion](../potions/blood-potion.md) | -3.68 ±0.08 | -0.025 ±0.018 | 46k |
| [Smoke Bomb](../potions/smoke-bomb.md) | -3.30 ±0.18 | -0.127 ±0.065 | 12k |
| [Block Potion](../potions/block-potion.md) | -1.28 ±0.06 | -0.052 ±0.021 | 97k |
| [Ancient Potion](../potions/ancient-potion.md) | -1.17 ±0.07 | -0.066 ±0.025 | 70k |
| [Snecko Oil](../potions/snecko-oil.md) | -1.00 ±0.09 | -0.114 ±0.037 | 44k |
| [Essence of Steel](../potions/essence-of-steel.md) | -0.84 ±0.09 | -0.047 ±0.030 | 46k |
| [Weak Potion](../potions/weak-potion.md) | -0.48 ±0.06 | -0.024 ±0.021 | 85k |

</details>

**More HP lost with it**

![More HP lost with it](charts/snecko-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Power Potion](../potions/power-potion.md) | +0.30 ±0.05 | -0.069 ±0.020 | 126k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +0.30 ±0.07 | (-0.015 ±0.022) | 78k |
| [Entropic Brew](../potions/entropic-brew.md) | +0.28 ±0.13 | -0.115 ±0.057 | 21k |
| [Cultist Potion](../potions/cultist-potion.md) | +0.20 ±0.08 | -0.038 ±0.026 | 59k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +0.14 ±0.04 | -0.192 ±0.015 | 342k |
| [Strength Potion](../potions/strength-potion.md) | +0.13 ±0.06 | (-0.018 ±0.020) | 104k |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | +0.10 ±0.07 | -0.032 ±0.025 | 82k |

</details>
