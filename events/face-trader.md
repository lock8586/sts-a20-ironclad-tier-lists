# Face Trader

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/face-trader.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 42 of 50. Running into it is worth -0.81 ±0.08 Heart wins per 100 runs, against running into another event (334k visits).

**Where:** Act 1 and Act 2.

## The short answer

- **Clicks:** **Touch** 84% (279k), **Leave** 16% (54k), Trade 771 times.
- **Does it make sense?** Yes. It sells HP for gold when healthy, leaves when hurt, and all but never takes a random face.

## What each button does

He would like your face.

- **Touch:** Take damage, gain gold.
- **Trade:** Gain a random face relic (some are bad).
- **Leave:** Nothing.

On average a visit changes HP by -5.9, max HP by 0.0 and gold by +42 (up to the event's last button), and the deck by 0.00 cards (from arrival to the next floor). 334k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Touch | -7.1 | 0.0 | +50 | 0.00 | 0.00 | – | 279k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 54k |
| Trade | 0.0 | 0.0 | 0 | 0.00 | 1.00 | – | 771 |

</details>

## What the AI clicks

### Leave / Touch / Trade

![Leave / Touch / Trade](charts/face-trader-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Touch | 279k | 83.6% |
| Leave | 54k | 16.2% |
| Trade | 771 | 0.2% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Leave / Touch / Trade](charts/face-trader-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Touch | Leave | n screens |
|---|---:|---:|---:|
| Act 1 | 85% | 15% | 177k |
| Act 2 | 83% | 17% | 157k |
| HP under 35% | 24% | 74% | 4,978 |
| HP 35-59% | 50% | 50% | 28k |
| HP 60-84% | 73% | 27% | 95k |
| HP 85%+ | 94% | 6% | 207k |
| Gold under 75 | 79% | 21% | 82k |
| Gold 75-199 | 87% | 13% | 160k |
| Gold 200+ | 83% | 16% | 92k |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Leave / Touch / Trade

**Leave / Touch / Trade:** the AI presses Touch 84% of the time. Matched on the state, Touch goes with +2.31 ±0.28 more wins per 100 than the other buttons.

![Leave / Touch / Trade](charts/face-trader-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Touch | +2.31 ±0.28 | 83.6% | 334k | 94.4% |
| Leave | -1.87 ±0.28 | 16.2% | 334k | 89.7% |
| Trade | – | 0.2% | 334k | 69.1% |

</details>

## Running into it

![Running into it](charts/face-trader-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.81 ±0.08 | 334k |
| Act 1 | – | -0.59 ±0.12 | 177k |
| Act 2 | – | -1.06 ±0.11 | 157k |
| First half of the act | – | -0.75 ±0.10 | 229k |
| Second half of the act | – | -0.94 ±0.14 | 105k |
| HP under 35% | – | -2.73 ±1.08 | 4,974 |
| HP 35-59% | – | -1.79 ±0.36 | 28k |
| HP 60-84% | – | -1.23 ±0.16 | 95k |
| HP 85%+ | – | -0.44 ±0.09 | 207k |
| Gold under 35 | – | -1.05 ±0.25 | 37k |
| Gold 35-49 | – | -0.67 ±0.34 | 19k |
| Gold 50-74 | – | -0.89 ±0.29 | 27k |
| Gold 75-149 | – | -0.56 ±0.14 | 115k |
| Gold 150-299 | – | -0.99 ±0.14 | 100k |
| Gold 300+ | – | -0.90 ±0.23 | 36k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/face-trader-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | -0.64 ±0.19 | 62k |  |
| [Hexaghost](boss-hexaghost.md) | -0.47 ±0.22 | 56k |  |
| [Slime Boss](boss-slime-boss.md) | -0.65 ±0.20 | 59k |  |
| [The Champ](boss-the-champ.md) | -0.92 ±0.18 | 53k |  |
| [The Collector](boss-the-collector.md) | -1.11 ±0.19 | 52k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | -1.15 ±0.19 | 52k |  |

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

![Worse with](charts/face-trader-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Pommel Strike](../cards/pommel-strike.md) | card | -1.01 ±0.11 | -0.44 | -0.58 ±0.14 | -0.59 ±0.11 | 140k |
| [Offering](../cards/offering.md) | card | -0.94 ±0.15 | -0.37 | -0.57 ±0.15 | -0.74 ±0.09 | 56k |
| [Fire Breathing](../cards/fire-breathing.md) | card | -1.20 ±0.23 | -0.64 | -0.57 ±0.24 | -0.72 ±0.09 | 38k |
| [Feed](../cards/feed.md) | card | -0.96 ±0.18 | -0.48 | -0.49 ±0.19 | -0.75 ±0.09 | 43k |
| [Impervious](../cards/impervious.md) | card | -1.04 ±0.22 | -0.58 | -0.46 ±0.23 | -0.74 ±0.09 | 37k |
| [Disarm](../cards/disarm.md) | card | -1.08 ±0.20 | -0.62 | -0.46 ±0.21 | -0.73 ±0.09 | 47k |
| [Calipers](../relics/calipers.md) | relic | -1.86 ±0.59 | -0.66 | -1.20 ±0.59 | -0.75 ±0.08 | 5,751 |
| [Ornamental Fan](../relics/ornamental-fan.md) | relic | -1.51 ±0.42 | -0.65 | -0.86 ±0.42 | -0.75 ±0.08 | 11k |
| [Ceramic Fish](../relics/ceramic-fish.md) | relic | -1.57 ±0.38 | -0.72 | -0.85 ±0.39 | -0.74 ±0.08 | 14k |
| [Coffee Dripper](../relics/coffee-dripper.md) | relic | -1.36 ±0.32 | -0.54 | -0.82 ±0.33 | -0.75 ±0.08 | 16k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/face-trader-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -0.3 ±0.1 | -0.07 ±0.06 | 62k |
| Act 1: Hexaghost | +0.9 ±0.1 | (-0.02 ±0.11) | 56k |
| Act 1: Slime Boss | +0.3 ±0.1 | (-0.03 ±0.08) | 58k |
| Act 2: The Champ | -0.6 ±0.1 | -0.22 ±0.07 | 52k |
| Act 2: The Collector | -1.0 ±0.1 | -0.42 ±0.10 | 51k |
| Act 2: Bronze Automaton | -0.8 ±0.1 | -0.30 ±0.09 | 51k |

</details>

## Guides that mention it

- **Relics:** [Face Of Cleric](../relics/face-of-cleric.md), [Gremlin Visage](../relics/gremlin-visage.md), [N'loth's Hungry Face](../relics/n-loth-s-hungry-face.md), [Ssserpent Head](../relics/ssserpent-head.md).
