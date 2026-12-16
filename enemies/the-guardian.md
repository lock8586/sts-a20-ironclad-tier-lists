# The Guardian

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All enemy guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/enemies/the-guardian.html)** · hover for exact numbers, sortable tables

**Tier C** · Act 1 boss. Ranked 17 of 68 overall, 3 of 3 among Act 1 bosses.

## The short answer

- **It kills 0.34 per 100 fights** at equal HP (0.54 as actually fought, 8,888 deaths in 1.7M fights).
- **It takes 22.8% of max HP** on average, over 12.8 turns. The AI drinks 0.48 potions per fight (42% of fights use one or more).
- **HP going in:** under 35% HP it kills 1.85 per 100; at 85%+ it kills 0.17.
- **Cards that help most here (tested):** Apotheosis, [Armaments](../cards/armaments.md), [Disarm](../cards/disarm.md).
- **Goes with less HP lost (relics):** [Pocketwatch](../relics/pocketwatch.md), [Fossilized Helix](../relics/fossilized-helix.md), [Ice Cream](../relics/ice-cream.md).
- **Goes with less HP lost (potions):** [Regen Potion](../potions/regen-potion.md), [Blood Potion](../potions/blood-potion.md), [Fire Potion](../potions/fire-potion.md).
- **⚠️ Cards to watch out for** (tested: extra HP lost with one, in points of max HP): [Searing Blow](../cards/searing-blow.md) +3.0, [Combust](../cards/combust.md) +3.0, [Cleave](../cards/cleave.md) +2.8.

## HP going in

![HP going in](charts/the-guardian-by-hp-going-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP going in | Deaths per 100 | HP lost | Potions | n fights |
|---|---:|---:|---:|---:|
| under 35% | 1.85 | 11.0% | 0.73 | 11k |
| 35-59% | 1.50 | 18.8% | 0.57 | 237k |
| 60-84% | 0.55 | 23.1% | 0.47 | 708k |
| 85%+ | 0.17 | 24.0% | 0.45 | 698k |

</details>

Low-HP runs are different runs (they have been struggling), so this is not only the effect of the HP. HP lost can be smaller at low HP because a fight cannot take more than you have.

## What the AI drinks here

![What the AI drinks here](charts/the-guardian-drunk-here.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | Fights it was drunk in | Share of fights |
|---|---:|---:|
| [Strength Potion](../potions/strength-potion.md) | 50k | 3.0% |
| [Fire Potion](../potions/fire-potion.md) | 45k | 2.7% |
| [Blessing of the Forge](../potions/blessing-of-the-forge.md) | 43k | 2.6% |
| [Dexterity Potion](../potions/dexterity-potion.md) | 42k | 2.6% |
| [Power Potion](../potions/power-potion.md) | 41k | 2.5% |
| [Fear Potion](../potions/fear-potion.md) | 37k | 2.2% |
| [Attack Potion](../potions/attack-potion.md) | 35k | 2.1% |
| [Essence of Steel](../potions/essence-of-steel.md) | 34k | 2.1% |

</details>

## Cards: tested in this fight

Real decks from the published games fought The Guardian twice: as they were, and with one copy of the card taken out, played by the same AI (1,000 decks for most cards). **Extra HP lost** is how much more the fight cost with the card, in points of max HP: above zero, the card hurt; below zero, it helped. Only clear results are listed (at least two standard errors from zero; with this many tests, a few will still be chance). It measures one copy, in this one fight, as this AI plays it: not whether the card is worth taking. **Compared with similar fights** (in the tables) is this result minus the same test against the other fights of this kind and act: above zero, the card does worse here than there.

**Cards to watch out for**

![Cards to watch out for](charts/the-guardian-card-watch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card to watch out for | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Searing Blow](../cards/searing-blow.md) | +3.03 ±1.13 | +1.300 ±1.036 | (+1.25 ±1.35) | 1,000 |
| [Combust](../cards/combust.md) | +3.02 ±1.12 | (+1.000 ±1.057) | +5.30 ±1.38 | 1,000 |
| [Cleave](../cards/cleave.md) | +2.82 ±1.12 | (+0.400 ±1.020) | +2.91 ±1.38 | 1,000 |
| [Dual Wield](../cards/dual-wield.md) | +2.73 ±1.12 | (+0.800 ±1.131) | +2.72 ±1.35 | 1,000 |
| [Perfected Strike](../cards/perfected-strike.md) | +2.46 ±1.15 | (+0.500 ±1.217) | +1.77 ±1.43 | 1,000 |
| [Heavy Blade](../cards/heavy-blade.md) | +1.98 ±1.13 | (+0.900 ±1.113) | +2.02 ±1.36 | 1,000 |
| [Clash](../cards/clash.md) | +1.89 ±1.14 | +1.300 ±1.147 | +1.42 ±1.41 | 1,000 |
| [Thunderclap](../cards/thunderclap.md) | +1.59 ±1.17 | (-0.300 ±1.149) | +2.34 ±1.40 | 1,000 |

</details>

**Cards that help most**

![Cards that help most](charts/the-guardian-card-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| Apotheosis | -22.37 ±1.48 | -6.400 ±1.549 | (-0.19 ±1.54) | 1,000 |
| [Armaments](../cards/armaments.md) | -11.14 ±1.31 | -3.600 ±1.277 | -4.55 ±1.50 | 1,000 |
| [Disarm](../cards/disarm.md) | -9.33 ±1.12 | -2.200 ±0.970 | -4.69 ±1.39 | 1,000 |
| Magnetism | -9.27 ±1.36 | -4.000 ±1.392 | +3.21 ±1.63 | 1,000 |
| [Battle Trance](../cards/battle-trance.md) | -9.13 ±1.15 | -2.100 ±0.992 | (-0.76 ±1.38) | 1,000 |
| [Reaper](../cards/reaper.md) | -7.97 ±1.21 | (-0.200 ±0.693) | (-0.33 ±1.46) | 1,000 |
| Blind | -6.63 ±1.18 | -1.000 ±0.936 | -3.27 ±1.38 | 1,000 |
| [Power Through](../cards/power-through.md) | -6.49 ±1.23 | -1.400 ±0.976 | -4.05 ±1.41 | 1,000 |

</details>

**Starting cards** (Strike, Defend, Bash) are left out of the lists above; their results are in the table below.

<details>
<summary title="Show the table">▦ Table</summary>

| Starting card | Extra HP lost | Deaths per 100 | Compared with similar fights | Decks tested |
|---|---:|---:|---:|---:|
| [Strike](../cards/strike.md) | +3.46 ±1.08 | (+0.300 ±0.775) | +1.61 ±1.36 | 1,000 |
| [Defend](../cards/defend.md) | (+1.02 ±1.10) | (-0.400 ±0.895) | (-0.61 ±1.38) | 1,000 |
| [Bash](../cards/bash.md) | (+0.81 ±1.08) | (-0.500 ±1.000) | +2.34 ±1.36 | 1,000 |

</details>

**Curses were not part of the test**: that they hurt is no surprise. The table below compares runs that held the curse going into this fight with runs that did not, so it is weaker evidence than the lists above (in brackets: cannot be told from no effect).

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| Decay | +8.38 ±0.47 | +1.173 ±0.198 | 5,227 |
| Pain | +2.41 ±0.31 | (-0.091 ±0.116) | 13k |
| Clumsy | -1.51 ±0.36 | (-0.082 ±0.143) | 9,306 |

</details>

## Relics and potions that go with doing better or worse

These were not tested. Fights where the run held the thing, against fights where it did not, matched on HP going in, floor and deck size. **HP lost** here is what is still missing on the first screen after the fight (so healing counts, unlike the tables above), in points of max HP: negative is better. **Correlation, not proof:** which relics a run holds is partly the AI's choice, and runs that pick them differ in other ways. Potions are closer to chance, since drops are random. Smoke Bomb escapes the fight, which is why it looks so good.

### Relics

**Less HP lost with it**

![Less HP lost with it](charts/the-guardian-relic-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Pocketwatch](../relics/pocketwatch.md) | -13.65 ±0.18 | -0.439 ±0.072 | 38k |
| [Fossilized Helix](../relics/fossilized-helix.md) | -9.34 ±0.19 | -0.395 ±0.075 | 34k |
| [Ice Cream](../relics/ice-cream.md) | -6.92 ±0.19 | -0.408 ±0.079 | 34k |
| [Thread and Needle](../relics/thread-and-needle.md) | -6.79 ±0.19 | -0.350 ±0.076 | 35k |
| [Dead Branch](../relics/dead-branch.md) | -6.33 ±0.18 | -0.148 ±0.061 | 37k |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | -4.65 ±0.13 | -0.080 ±0.052 | 72k |
| [Horn Cleat](../relics/horn-cleat.md) | -4.62 ±0.13 | -0.333 ±0.053 | 75k |
| [The Abacus](../relics/the-abacus.md) | -4.38 ±0.17 | -0.304 ±0.074 | 43k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-guardian-relic-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Golden Idol](../relics/golden-idol.md) | +5.93 ±0.30 | +1.159 ±0.140 | 13k |
| [Brimstone](../relics/brimstone.md) | +4.23 ±0.28 | +0.353 ±0.103 | 15k |
| [Lee's Waffle](../relics/lee-s-waffle.md) | +3.51 ±0.39 | (+0.032 ±0.149) | 7,983 |
| [Bottled Flame](../relics/bottled-flame.md) | +3.49 ±0.21 | +0.366 ±0.099 | 27k |
| [Regal Pillow](../relics/regal-pillow.md) | +3.19 ±0.12 | (-0.020 ±0.048) | 91k |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | +3.06 ±0.16 | +0.294 ±0.074 | 45k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | +3.00 ±0.13 | +0.352 ±0.060 | 68k |
| [Tiny Chest](../relics/tiny-chest.md) | +2.91 ±0.13 | +0.261 ±0.061 | 67k |

</details>

### Potions

**Less HP lost with it**

![Less HP lost with it](charts/the-guardian-potion-saves.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Regen Potion](../potions/regen-potion.md) | -9.62 ±0.18 | -0.174 ±0.079 | 35k |
| [Blood Potion](../potions/blood-potion.md) | -5.11 ±0.25 | -0.237 ±0.083 | 19k |
| [Fire Potion](../potions/fire-potion.md) | -4.01 ±0.11 | -0.320 ±0.049 | 99k |
| [Essence of Steel](../potions/essence-of-steel.md) | -3.38 ±0.17 | -0.098 ±0.073 | 42k |
| [Dexterity Potion](../potions/dexterity-potion.md) | -3.19 ±0.14 | -0.236 ±0.061 | 61k |
| [Heart of Iron](../potions/heart-of-iron.md) | -3.08 ±0.17 | -0.525 ±0.080 | 40k |
| [Attack Potion](../potions/attack-potion.md) | -2.72 ±0.11 | -0.286 ±0.049 | 102k |
| [Cultist Potion](../potions/cultist-potion.md) | -2.65 ±0.16 | -0.278 ±0.071 | 48k |

</details>

**More HP lost with it**

![More HP lost with it](charts/the-guardian-potion-costs.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion | HP lost | Deaths per 100 | n fights holding it |
|---|---:|---:|---:|
| [Smoke Bomb](../potions/smoke-bomb.md) | +3.74 ±0.36 | +0.404 ±0.147 | 8,989 |
| [Ancient Potion](../potions/ancient-potion.md) | +2.54 ±0.14 | +0.411 ±0.059 | 60k |
| [Snecko Oil](../potions/snecko-oil.md) | +2.46 ±0.20 | (+0.055 ±0.085) | 30k |
| [Fairy in a Bottle](../potions/fairy-in-a-bottle.md) | +1.78 ±0.09 | -0.592 ±0.045 | 139k |
| [Liquid Bronze](../potions/liquid-bronze.md) | +1.30 ±0.12 | +0.068 ±0.052 | 79k |
| [Elixir](../potions/elixir.md) | +0.68 ±0.13 | -0.062 ±0.055 | 74k |
| [Gambler's Brew](../potions/gambler-s-brew.md) | +0.65 ±0.13 | -0.060 ±0.056 | 77k |
| [Swift Potion](../potions/swift-potion.md) | +0.60 ±0.11 | -0.060 ±0.048 | 107k |

</details>

## More on this boss

Each [card](../cards/README.md), [relic](../relics/README.md) and [potion](../potions/README.md) page has a table against every boss. Card pages use the same test as above. The relic tables compare runs that were offered the relic with runs that were not, which is a fairer test than the one for relics above. See also [events with The Guardian on the map](../events/boss-the-guardian.md).
