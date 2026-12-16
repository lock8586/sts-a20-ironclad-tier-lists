# Winding Halls

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/winding-halls.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 37 of 50. Running into it is worth -0.62 ±0.03 Heart wins per 100 runs, against running into another event (1.3M visits).

**Where:** Act 3.

## The short answer

- **Clicks:** **Retrace Your Steps** 63% (838k), **Embrace Madness** 29% (391k), **Focus** 8% (105k).
- **Embrace Madness brings in:** Madness 100%, Parasite 0%.
- **Focus brings in:** Writhe 99%, Parasite 1%.
- **Does it make sense?** Yes. It usually pays a little max HP to walk away, and takes the heal with its curse almost only when Omamori blocks it.

## What each button does

A maze with no good way out.

- **Embrace Madness:** Take damage, gain two Madness cards.
- **Focus:** Heal, and get the Writhe curse.
- **Retrace Your Steps:** Lose 5% of max HP.

On average a visit changes HP by -6.3, max HP by -3.0 and gold by +1 (up to the event's last button), and the deck by +0.60 cards (from arrival to the next floor). 1.3M visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Retrace Your Steps | -3.4 | -4.8 | 0 | 0.00 | 0.00 | – | 838k |
| Embrace Madness | -15.9 | 0.0 | +2 | +2.00 | 0.00 | – | 391k |
| Focus | +6.2 | +0.5 | 0 | +0.17 | 0.00 | – | 105k |

</details>

## What the AI clicks

### Embrace Madness / Focus / Retrace Your Steps

![Embrace Madness / Focus / Retrace Your Steps](charts/winding-halls-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Retrace Your Steps | 838k | 62.8% |
| Embrace Madness | 391k | 29.3% |
| Focus | 105k | 7.9% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Embrace Madness / Focus / Retrace Your Steps](charts/winding-halls-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Retrace Your Steps | Embrace Madness | Focus | n screens |
|---|---:|---:|---:|---:|
| Act 3 | 63% | 29% | 8% | 1.3M |
| HP under 35% | 19% | 4% | 77% | 2,472 |
| HP 35-59% | 51% | 9% | 40% | 14k |
| HP 60-84% | 70% | 14% | 17% | 95k |
| HP 85%+ | 63% | 31% | 7% | 1.2M |
| Gold under 75 | 62% | 30% | 8% | 166k |
| Gold 75-199 | 62% | 30% | 8% | 479k |
| Gold 200+ | 63% | 28% | 8% | 688k |

</details>

- **Focus leans on Omamori**, a relic that blocks curses (here, Writhe). The AI presses Focus in 56.3% of visits once it has picked up Omamori and 1.6% when it has not, so much of what Focus shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### Embrace Madness: the card that comes in

783k cards over 391k clicks.

![Embrace Madness: the card that comes in](charts/winding-halls-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Madness | 781k | 200 |
| Parasite | 1,070 | <1 |

</details>

### Focus: the card that comes in

18k cards over 105k clicks.

![Focus: the card that comes in](charts/winding-halls-picks-focus-the-card-that-comes-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Writhe | 18k | 17 |
| Parasite | 189 | <1 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Embrace Madness / Focus / Retrace Your Steps

**Embrace Madness / Focus / Retrace Your Steps:** the AI presses Retrace Your Steps 63% of the time. Matched on the state, Retrace Your Steps goes with +0.58 ±0.06 more wins per 100 than the other buttons.

![Embrace Madness / Focus / Retrace Your Steps](charts/winding-halls-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Retrace Your Steps | +0.58 ±0.06 | 62.8% | 1.3M | 97.3% |
| Embrace Madness | -0.38 ±0.06 | 29.3% | 1.3M | 97.3% |
| Focus | -0.82 ±0.12 | 7.9% | 1.3M | 94.6% |

</details>

## Running into it

![Running into it](charts/winding-halls-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.62 ±0.03 | 1.3M |
| First half of the act | – | -0.64 ±0.04 | 906k |
| Second half of the act | – | -0.58 ±0.05 | 427k |
| HP under 35% | – | -4.58 ±1.98 | 2,417 |
| HP 35-59% | – | -2.64 ±0.68 | 14k |
| HP 60-84% | – | -1.74 ±0.18 | 95k |
| HP 85%+ | – | -0.51 ±0.03 | 1.2M |
| Gold under 35 | – | -1.03 ±0.15 | 67k |
| Gold 35-49 | – | -0.79 ±0.19 | 35k |
| Gold 50-74 | – | -0.78 ±0.13 | 64k |
| Gold 75-149 | – | -0.62 ±0.06 | 260k |
| Gold 150-299 | – | -0.60 ±0.04 | 583k |
| Gold 300+ | – | -0.52 ±0.05 | 324k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/winding-halls-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [Awakened One](boss-awakened-one.md) | -0.65 ±0.05 | 442k |  |
| [Time Eater](boss-time-eater.md) | -0.62 ±0.05 | 444k |  |
| [Donu and Deca](boss-donu-and-deca.md) | -0.59 ±0.05 | 446k |  |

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

![Worse with](charts/winding-halls-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Coffee Dripper](../relics/coffee-dripper.md) | relic | -0.59 ±0.06 | -0.46 | -0.13 ±0.06 | -0.60 ±0.03 | 287k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/winding-halls-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 3: Awakened One | -0.4 ±0.0 | -0.08 ±0.01 | 883k |
| Act 3: Time Eater | -0.6 ±0.0 | -0.10 ±0.01 | 885k |
| Act 3: Donu and Deca | -0.4 ±0.0 | -0.05 ±0.01 | 885k |

</details>
