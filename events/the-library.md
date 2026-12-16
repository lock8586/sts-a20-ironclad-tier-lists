# The Library

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/the-library.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 5 of 50. Running into it is worth +1.19 ±0.05 Heart wins per 100 runs, against running into another event (656k visits).

**Where:** Act 2.

## The short answer

- **Clicks:** **Read** 99% (647k), **Sleep** 1% (9,059).
- **Read brings in:** Feel No Pain 12%, Dark Embrace 11%, Second Wind 10%.
- **Does it make sense?** Yes. It reads unless it badly needs the heal, and the cards it takes (Feel No Pain, Dark Embrace, Second Wind, Shockwave) are ones the card guides rate highly.

## What each button does

Books and a comfortable chair.

- **Read:** Choose one of 20 cards.
- **Sleep:** Heal.

On average a visit changes HP by +0.2, max HP by 0.0 and gold by +1 (up to the event's last button), and the deck by +0.99 cards (from arrival to the next floor). 656k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Read | 0.0 | 0.0 | 0 | +1.00 | 0.00 | – | 647k |
| Sleep | +16.0 | 0.0 | 0 | 0.00 | 0.00 | – | 9,059 |

</details>

## What the AI clicks

### Read / Sleep

![Read / Sleep](charts/the-library-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Read | 647k | 98.6% |
| Sleep | 9,059 | 1.4% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Read / Sleep](charts/the-library-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Read | Sleep | n screens |
|---|---:|---:|---:|
| Act 2 | 99% | 1% | 656k |
| HP under 35% | 70% | 30% | 8,529 |
| HP 35-59% | 92% | 8% | 49k |
| HP 60-84% | 99% | 1% | 196k |
| HP 85%+ | 100% | 0% | 402k |
| Gold under 75 | 99% | 1% | 148k |
| Gold 75-199 | 99% | 1% | 255k |
| Gold 200+ | 98% | 2% | 253k |

</details>

## What it does with the click

### Read: the card that comes in

646k cards over 646k clicks.

![Read: the card that comes in](charts/the-library-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Feel No Pain](../cards/feel-no-pain.md) | 76k | 12 |
| [Dark Embrace](../cards/dark-embrace.md) | 73k | 11 |
| [Second Wind](../cards/second-wind.md) | 65k | 10 |
| [Shockwave](../cards/shockwave.md) | 60k | 9 |
| [Burning Pact](../cards/burning-pact.md) | 50k | 8 |
| [Battle Trance](../cards/battle-trance.md) | 41k | 6 |
| [Bloodletting](../cards/bloodletting.md) | 28k | 4 |
| [Shrug It Off](../cards/shrug-it-off.md) | 23k | 4 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Read / Sleep

**Read / Sleep:** the AI presses Read 99% of the time. Matched on the state, Read goes with +3.82 ±0.65 more wins per 100 than the other buttons.

![Read / Sleep](charts/the-library-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Read | +3.82 ±0.65 | 98.6% | 656k | 96.4% |
| Sleep | -3.82 ±0.65 | 1.4% | 656k | 87.0% |

</details>

## Running into it

![Running into it](charts/the-library-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +1.19 ±0.05 | 656k |
| First half of the act | – | +1.28 ±0.07 | 462k |
| Second half of the act | – | +0.97 ±0.09 | 194k |
| HP under 35% | – | +6.66 ±0.92 | 8,516 |
| HP 35-59% | – | +2.72 ±0.29 | 49k |
| HP 60-84% | – | +1.51 ±0.11 | 196k |
| HP 85%+ | – | +0.73 ±0.06 | 402k |
| Gold under 35 | – | +1.46 ±0.19 | 60k |
| Gold 35-49 | – | +1.35 ±0.26 | 33k |
| Gold 50-74 | – | +1.32 ±0.19 | 55k |
| Gold 75-149 | – | +1.10 ±0.11 | 154k |
| Gold 150-299 | – | +1.12 ±0.09 | 252k |
| Gold 300+ | – | +1.21 ±0.13 | 102k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/the-library-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | +1.11 ±0.09 | 219k | yes |
| [The Collector](boss-the-collector.md) | +1.32 ±0.10 | 218k | yes |
| [Bronze Automaton](boss-bronze-automaton.md) | +1.14 ±0.09 | 218k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

No card or relic passes the bar.

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/the-library-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | +0.6 ±0.1 | +0.21 ±0.03 | 218k |
| Act 2: The Collector | +0.8 ±0.1 | +0.39 ±0.05 | 217k |
| Act 2: Bronze Automaton | +0.9 ±0.1 | +0.29 ±0.04 | 217k |

</details>

## Guides that mention it

- **Cards:** 38 guides list it in their Events table ([all cards](../cards/README.md)).
