# Masked Bandits

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/masked-bandits.html)** · hover for exact numbers, sortable tables

**Tier C**, ranked 23 of 50. Running into it is worth +0.11 ±0.05 Heart wins per 100 runs, against running into another event (659k visits).

**Where:** Act 2.

## The short answer

- **Clicks:** **Fight!** 98% (644k), **Pay** 2% (15k).
- **Does it make sense?** Yes. It fights for the Red Mask and pays up mainly when it is hurt.

## What each button does

Bandits block the way.

- **Pay:** Give them all your gold.
- **Fight!:** Fight them for gold and the Red Mask relic.

On average a visit changes HP by +0.1, max HP by 0.0 and gold by -3 (up to the event's last button), and the deck by +0.59 cards (from arrival to the next floor). 659k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fight! | +0.1 | 0.0 | 0 | +0.61 | 1.00 | 0.40% | 644k |
| Pay | 0.0 | 0.0 | -133 | 0.00 | 0.00 | – | 15k |

</details>

## What the AI clicks

### Fight! / Pay

![Fight! / Pay](charts/masked-bandits-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Fight! | 644k | 97.7% |
| Pay | 15k | 2.3% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Fight! / Pay](charts/masked-bandits-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Fight! | Pay | n screens |
|---|---:|---:|---:|
| Act 2 | 98% | 2% | 659k |
| HP under 35% | 68% | 32% | 7,758 |
| HP 35-59% | 89% | 11% | 47k |
| HP 60-84% | 97% | 3% | 195k |
| HP 85%+ | 100% | 0% | 408k |
| Gold under 75 | 96% | 4% | 149k |
| Gold 75-199 | 98% | 2% | 257k |
| Gold 200+ | 98% | 2% | 252k |

</details>

## What it does with the click

### Fight!: the card taken afterwards (fight rewards included)

389k cards over 640k clicks.

![Fight!: the card taken afterwards (fight rewards included)](charts/masked-bandits-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Shrug It Off](../cards/shrug-it-off.md) | 33k | 5 |
| [Pommel Strike](../cards/pommel-strike.md) | 24k | 4 |
| [Body Slam](../cards/body-slam.md) | 21k | 3 |
| [Feel No Pain](../cards/feel-no-pain.md) | 18k | 3 |
| [Warcry](../cards/warcry.md) | 17k | 3 |
| [Dark Embrace](../cards/dark-embrace.md) | 17k | 3 |
| [Burning Pact](../cards/burning-pact.md) | 16k | 3 |
| [Shockwave](../cards/shockwave.md) | 16k | 2 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Fight! / Pay

**Fight! / Pay:** the AI presses Fight! 98% of the time. Matched on the state, Fight! goes with +9.01 ±0.52 more wins per 100 than the other buttons.

![Fight! / Pay](charts/masked-bandits-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Fight! | +9.01 ±0.52 | 97.7% | 659k | 95.7% |
| Pay | -9.01 ±0.52 | 2.3% | 659k | 80.3% |

</details>

## Running into it

![Running into it](charts/masked-bandits-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | C | +0.11 ±0.05 | 659k |
| First half of the act | – | (-0.06 ±0.07) | 465k |
| Second half of the act | – | +0.51 ±0.09 | 194k |
| HP under 35% | – | -5.13 ±0.97 | 7,747 |
| HP 35-59% | – | -1.62 ±0.30 | 47k |
| HP 60-84% | – | +0.11 ±0.11 | 195k |
| HP 85%+ | – | +0.40 ±0.06 | 408k |
| Gold under 35 | – | +0.40 ±0.19 | 61k |
| Gold 35-49 | – | +0.40 ±0.25 | 33k |
| Gold 50-74 | – | +0.60 ±0.19 | 56k |
| Gold 75-149 | – | +0.31 ±0.11 | 156k |
| Gold 150-299 | – | (+0.03 ±0.09) | 253k |
| Gold 300+ | – | -0.53 ±0.13 | 100k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/masked-bandits-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | (+0.04 ±0.09) | 220k |  |
| [The Collector](boss-the-collector.md) | (+0.05 ±0.10) | 219k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | +0.24 ±0.09 | 220k | yes |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/masked-bandits-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Immolate](../cards/immolate.md) | card | +0.93 ±0.17 | 0.00 | +0.93 ±0.19 | 0.00 ±0.06 | 75k |
| [Whirlwind](../cards/whirlwind.md) | card | +0.62 ±0.22 | +0.07 | +0.55 ±0.22 | +0.07 ±0.06 | 46k |
| [Pummel](../cards/pummel.md) | card | +0.52 ±0.21 | +0.08 | +0.45 ±0.22 | +0.07 ±0.06 | 48k |
| [Fiend Fire](../cards/fiend-fire.md) | card | +0.45 ±0.13 | +0.02 | +0.43 ±0.14 | +0.03 ±0.06 | 122k |
| [Battle Trance](../cards/battle-trance.md) | card | +0.32 ±0.08 | 0.00 | +0.32 ±0.09 | 0.00 ±0.07 | 230k |
| [Spot Weakness](../cards/spot-weakness.md) | card | +0.35 ±0.11 | +0.03 | +0.32 ±0.12 | +0.03 ±0.06 | 146k |
| [Velvet Choker](../relics/velvet-choker.md) | relic | +1.19 ±0.47 | +0.16 | +1.03 ±0.49 | +0.08 ±0.05 | 16k |
| [Clockwork Souvenir](../relics/clockwork-souvenir.md) | relic | +0.78 ±0.30 | +0.07 | +0.71 ±0.30 | +0.09 ±0.06 | 17k |
| [Bag of Marbles](../relics/bag-of-marbles.md) | relic | +0.65 ±0.19 | +0.05 | +0.59 ±0.20 | +0.06 ±0.06 | 50k |
| [Molten Egg](../relics/molten-egg.md) | relic | +0.57 ±0.22 | +0.07 | +0.51 ±0.22 | +0.08 ±0.06 | 35k |
| [Gremlin Horn](../relics/gremlin-horn.md) | relic | +0.56 ±0.22 | +0.07 | +0.49 ±0.23 | +0.08 ±0.06 | 36k |
| [Akabeko](../relics/akabeko.md) | relic | +0.52 ±0.18 | +0.06 | +0.46 ±0.19 | +0.07 ±0.06 | 51k |

</details>

**Worse with**

![Worse with](charts/masked-bandits-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Barricade](../cards/barricade.md) | card | -0.26 ±0.17 | +0.13 | -0.39 ±0.17 | +0.14 ±0.06 | 64k |
| [Second Wind](../cards/second-wind.md) | card | -0.16 ±0.08 | +0.15 | -0.31 ±0.09 | +0.24 ±0.07 | 216k |
| [Evolve](../cards/evolve.md) | card | -0.10 ±0.10 | +0.14 | -0.24 ±0.11 | +0.17 ±0.06 | 159k |
| [Dark Embrace](../cards/dark-embrace.md) | card | -0.10 ±0.08 | +0.13 | -0.24 ±0.09 | +0.22 ±0.07 | 227k |
| [Slaver's Collar](../relics/slaver-s-collar.md) | relic | -0.54 ±0.26 | +0.13 | -0.67 ±0.26 | +0.13 ±0.06 | 28k |
| [Omamori](../relics/omamori.md) | relic | -0.36 ±0.20 | +0.15 | -0.51 ±0.21 | +0.14 ±0.06 | 50k |
| [Maw Bank](../relics/maw-bank.md) | relic | -0.31 ±0.21 | +0.15 | -0.45 ±0.22 | +0.13 ±0.06 | 45k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/masked-bandits-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | +0.5 ±0.1 | (+0.03 ±0.03) | 217k |
| Act 2: The Collector | -0.4 ±0.1 | (0.00 ±0.05) | 215k |
| Act 2: Bronze Automaton | +0.7 ±0.1 | +0.21 ±0.04 | 216k |

</details>

## Guides that mention it

- **Relics:** [Red Mask](../relics/red-mask.md).
