# Golden Idol

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/golden-idol.html)** · hover for exact numbers, sortable tables

**Tier F**, ranked 49 of 50. Running into it is worth -1.59 ±0.06 Heart wins per 100 runs, against running into another event (662k visits).

**Where:** Act 1.

## The short answer

- **Clicks:** **Leave** 90% (599k), **Take** 10% (63k).
- **Clicks:** **Hide** 99% (62k), **Outrun** 1% (777), Smash 27 times.
- **Outrun brings in:** Injury 100%.
- **Does it make sense?** Looks odd. It leaves the idol nine times in ten, and when it takes it, it nearly always pays max HP to escape. Leaving goes with more wins, but the runs that take it may differ in ways this cannot see. Worth testing.

## What each button does

An idol on a pressure plate.

- **Take:** Take the Golden Idol relic and set off the trap.
- **Leave:** Nothing.
- **Outrun:** Escape the trap with the Injury curse.
- **Smash:** Escape the trap by taking damage.
- **Hide:** Escape the trap by losing max HP.

On average a visit changes HP by 0.0, max HP by -0.7 and gold by 0 (up to the event's last button), and the deck by 0.00 cards (from arrival to the next floor). 662k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 599k |
| Take | 0.0 | 0.0 | 0 | 0.00 | 1.00 | – | 63k |
| Hide | -0.1 | -7.0 | 0 | 0.00 | 1.00 | – | 62k |
| Outrun | +0.2 | +0.2 | 0 | +0.36 | 1.00 | – | 777 |

</details>

## What the AI clicks

### Leave / Take

![Leave / Take](charts/golden-idol-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Times clicked | Share |
|---|---:|---:|
| Leave | 599k | 90.5% |
| Take | 63k | 9.5% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Leave / Take](charts/golden-idol-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Leave | Take | n screens |
|---|---:|---:|---:|
| Act 1 | 90% | 10% | 662k |
| HP under 35% | 98% | 2% | 9,881 |
| HP 35-59% | 92% | 8% | 59k |
| HP 60-84% | 81% | 19% | 212k |
| HP 85%+ | 95% | 5% | 380k |
| Gold under 75 | 92% | 8% | 220k |
| Gold 75-199 | 90% | 10% | 334k |
| Gold 200+ | 90% | 10% | 107k |

</details>

### Hide / Outrun / Smash

![Hide / Outrun / Smash](charts/golden-idol-clicks-hide-outrun-smash.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Times clicked | Share |
|---|---:|---:|
| Hide | 62k | 98.7% |
| Outrun | 777 | 1.2% |
| Smash | 27 | 0.0% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Hide / Outrun / Smash](charts/golden-idol-switch-hide-outrun-smash.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Hide | Outrun | n screens |
|---|---:|---:|---:|
| Act 1 | 99% | 1% | 63k |
| HP 35-59% | 97% | 3% | 4,629 |
| HP 60-84% | 99% | 1% | 41k |
| HP 85%+ | 99% | 1% | 17k |
| Gold under 75 | 99% | 1% | 18k |
| Gold 75-199 | 98% | 2% | 35k |
| Gold 200+ | 99% | 1% | 11k |

</details>

- **Outrun leans on Omamori**, a relic that blocks curses (here, Injury). The AI presses Outrun in 4.5% of visits once it has picked up Omamori and 0.0% when it has not, so much of what Outrun shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### Outrun: the card that comes in

282 cards over 776 clicks.

![Outrun: the card that comes in](charts/golden-idol-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Injury | 282 | 36 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Leave / Take

**Leave / Take:** the AI presses Leave 90% of the time. Matched on the state, Leave goes with +4.25 ±0.25 more wins per 100 than the other buttons.

![Leave / Take](charts/golden-idol-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Leave | +4.25 ±0.25 | 90.5% | 662k | 92.6% |
| Take | -4.25 ±0.25 | 9.5% | 662k | 88.2% |

</details>

### Hide / Outrun / Smash

**Hide / Outrun / Smash:** the AI presses Hide 99% of the time. The other buttons are too rare to compare.

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Hide | – | 98.7% | 63k | 88.2% |
| Outrun | – | 1.2% | 63k | 88.0% |
| Smash | – | 0.0% | 63k | – |

</details>

## Running into it

![Running into it](charts/golden-idol-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | F | -1.59 ±0.06 | 662k |
| First half of the act | – | -1.72 ±0.08 | 482k |
| Second half of the act | – | -1.26 ±0.12 | 180k |
| HP under 35% | – | -1.63 ±0.73 | 9,861 |
| HP 35-59% | – | -1.79 ±0.24 | 59k |
| HP 60-84% | – | -1.63 ±0.11 | 212k |
| HP 85%+ | – | -1.54 ±0.08 | 380k |
| Gold under 35 | – | -2.08 ±0.15 | 130k |
| Gold 35-49 | – | -1.34 ±0.27 | 38k |
| Gold 50-74 | – | -1.32 ±0.23 | 52k |
| Gold 75-149 | – | -1.61 ±0.10 | 265k |
| Gold 150-299 | – | -1.45 ±0.13 | 141k |
| Gold 300+ | – | -1.15 ±0.26 | 36k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/golden-idol-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | -1.40 ±0.10 | 235k | yes |
| [Hexaghost](boss-hexaghost.md) | -1.84 ±0.12 | 209k | yes |
| [Slime Boss](boss-slime-boss.md) | -1.56 ±0.11 | 218k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/golden-idol-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Fire Breathing](../cards/fire-breathing.md) | card | -0.99 ±0.25 | -1.51 | +0.52 ±0.26 | -1.58 ±0.07 | 41k |

</details>

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/golden-idol-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -1.2 ±0.1 | -0.20 ±0.03 | 233k |
| Act 1: Hexaghost | -0.6 ±0.1 | -0.50 ±0.06 | 207k |
| Act 1: Slime Boss | -0.9 ±0.1 | -0.28 ±0.04 | 216k |

</details>

## Guides that mention it

- **Relics:** [Golden Idol](../relics/golden-idol.md).
