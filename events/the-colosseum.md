# The Colosseum

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/the-colosseum.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 4 of 50. Running into it is worth +1.22 ±0.09 Heart wins per 100 runs, against running into another event (214k visits).

**Where:** Act 2; needs the second half of the act.

## The short answer

- **Clicks:** **VICTORY** 98% (415k), **COWARDICE** 2% (6,458).
- **Does it make sense?** Yes. It almost always takes the second fight for the two relics, and backs out more often when low on HP.

## What each button does

A forced fight, then an optional harder one.

- **VICTORY:** Fight a second, much harder battle for two relics and gold.
- **COWARDICE:** Leave.

On average a visit changes HP by +1.0, max HP by +1.0 and gold by 0 (up to the event's last button), and the deck by +0.55 cards (from arrival to the next floor). 214k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| VICTORY | +0.1 | 0.0 | 0 | +0.57 | 1.91 | 0.21% | 415k |
| COWARDICE | 0.0 | 0.0 | 0 | 0.00 | 0.00 | 0.00% | 6,458 |

</details>

## What the AI clicks

### COWARDICE / VICTORY

![COWARDICE / VICTORY](charts/the-colosseum-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| VICTORY | 415k | 98.5% |
| COWARDICE | 6,458 | 1.5% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![COWARDICE / VICTORY](charts/the-colosseum-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | VICTORY | COWARDICE | n screens |
|---|---:|---:|---:|
| Act 2 | 98% | 2% | 422k |
| HP under 35% | 82% | 18% | 8,629 |
| HP 35-59% | 94% | 6% | 37k |
| HP 60-84% | 98% | 2% | 105k |
| HP 85%+ | 100% | 0% | 271k |
| Gold under 75 | 98% | 2% | 77k |
| Gold 75-199 | 99% | 1% | 222k |
| Gold 200+ | 98% | 2% | 123k |

</details>

## What it does with the click

### VICTORY: the card taken afterwards (fight rewards included)

119k cards over 207k clicks.

![VICTORY: the card taken afterwards (fight rewards included)](charts/the-colosseum-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Shrug It Off](../cards/shrug-it-off.md) | 9,055 | 4 |
| [Body Slam](../cards/body-slam.md) | 7,130 | 3 |
| [Pommel Strike](../cards/pommel-strike.md) | 6,418 | 3 |
| [Feel No Pain](../cards/feel-no-pain.md) | 5,822 | 3 |
| [Dark Embrace](../cards/dark-embrace.md) | 5,287 | 3 |
| [Second Wind](../cards/second-wind.md) | 5,115 | 2 |
| [Shockwave](../cards/shockwave.md) | 5,064 | 2 |
| [Burning Pact](../cards/burning-pact.md) | 5,051 | 2 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### COWARDICE / VICTORY

**COWARDICE / VICTORY:** the AI presses VICTORY 98% of the time. Matched on the state, VICTORY goes with +5.74 ±0.68 more wins per 100 than the other buttons.

![COWARDICE / VICTORY](charts/the-colosseum-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| VICTORY | +5.74 ±0.68 | 98.5% | 422k | 97.6% |
| COWARDICE | -5.74 ±0.68 | 1.5% | 422k | 86.3% |

</details>

## Running into it

![Running into it](charts/the-colosseum-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +1.22 ±0.09 | 214k |
| Second half of the act | – | +1.22 ±0.09 | 214k |
| HP under 35% | – | -2.75 ±1.30 | 4,163 |
| HP 35-59% | – | +2.02 ±0.44 | 19k |
| HP 60-84% | – | +1.79 ±0.18 | 59k |
| HP 85%+ | – | +0.97 ±0.08 | 132k |
| Gold under 35 | – | +2.23 ±0.44 | 13k |
| Gold 35-49 | – | +1.85 ±0.51 | 8,292 |
| Gold 50-74 | – | +1.69 ±0.32 | 18k |
| Gold 75-149 | – | +1.20 ±0.15 | 72k |
| Gold 150-299 | – | +1.02 ±0.13 | 81k |
| Gold 300+ | – | +0.83 ±0.25 | 22k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/the-colosseum-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | +0.96 ±0.14 | 72k | yes |
| [The Collector](boss-the-collector.md) | +1.45 ±0.16 | 71k | yes |
| [Bronze Automaton](boss-bronze-automaton.md) | +1.25 ±0.15 | 71k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/the-colosseum-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Headbutt](../cards/headbutt.md) | card | +1.50 ±0.14 | +1.11 | +0.40 ±0.19 | +0.96 ±0.11 | 92k |
| [Preserved Insect](../relics/preserved-insect.md) | relic | +1.80 ±0.26 | +1.04 | +0.76 ±0.27 | +1.11 ±0.09 | 23k |
| [Red Skull](../relics/red-skull.md) | relic | +1.61 ±0.25 | +0.96 | +0.64 ±0.26 | +1.14 ±0.09 | 23k |
| [Bag of Marbles](../relics/bag-of-marbles.md) | relic | +1.69 ±0.27 | +1.09 | +0.60 ±0.28 | +1.13 ±0.09 | 22k |

</details>

**Worse with**

![Worse with](charts/the-colosseum-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Dark Embrace](../cards/dark-embrace.md) | card | +0.53 ±0.11 | +0.98 | -0.45 ±0.13 | +1.69 ±0.13 | 94k |
| [Armaments](../cards/armaments.md) | card | +1.04 ±0.13 | +1.41 | -0.38 ±0.18 | +1.33 ±0.12 | 105k |
| [Second Wind](../cards/second-wind.md) | card | +0.61 ±0.12 | +0.94 | -0.33 ±0.14 | +1.57 ±0.12 | 87k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/the-colosseum-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | +1.3 ±0.1 | +0.18 ±0.06 | 72k |
| Act 2: The Collector | +2.1 ±0.1 | +0.49 ±0.09 | 70k |
| Act 2: Bronze Automaton | +1.7 ±0.1 | +0.34 ±0.08 | 71k |

</details>

## Guides that mention it

- **Relics:** 58 guides list it in their Events table ([all relics](../relics/README.md)).
