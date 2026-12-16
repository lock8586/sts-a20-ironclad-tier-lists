# Wing Statue

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/wing-statue.html)** · hover for exact numbers, sortable tables

**Tier B**, ranked 14 of 50. Running into it is worth +0.56 ±0.07 Heart wins per 100 runs, against running into another event (607k visits).

**Where:** Act 1.

## The short answer

- **Clicks:** **Pray** 86% (281k), **Destroy** 14% (46k), Leave 1 times.
- **Clicks:** **Pray** 100% (280k), Leave 1,344 times.
- **Pray takes out:** Strike 92%, Defend 2%, Doubt 1%.
- **Does it make sense?** Yes. It pays 7 HP to remove a Strike, and takes the gold more often when it cannot spare the HP.

## What each button does

A statue with a winged shape.

- **Pray:** Take 7 damage, remove a card.
- **Destroy:** Gain 50-80 gold (needs a strong attack card).
- **Leave:** Nothing.

On average a visit changes HP by -6.4, max HP by 0.0 and gold by +5 (up to the event's last button), and the deck by -0.92 cards (from arrival to the next floor). 607k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pray | -7.0 | 0.0 | 0 | -1.00 | 0.00 | – | 560k |
| Destroy | 0.0 | 0.0 | +65 | 0.00 | 0.00 | – | 46k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 1,345 |

</details>

## What the AI clicks

### Destroy / Leave / Pray

![Destroy / Leave / Pray](charts/wing-statue-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Times clicked | Share |
|---|---:|---:|
| Pray | 281k | 86.0% |
| Destroy | 46k | 14.0% |
| Leave | 1 | 0.0% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Destroy / Leave / Pray](charts/wing-statue-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Pray | Destroy | n screens |
|---|---:|---:|---:|
| Act 1 | 86% | 14% | 326k |
| HP under 35% | 53% | 47% | 7,257 |
| HP 35-59% | 81% | 19% | 41k |
| HP 60-84% | 86% | 14% | 118k |
| HP 85%+ | 89% | 11% | 160k |
| Gold under 75 | 91% | 9% | 88k |
| Gold 75-199 | 82% | 18% | 180k |
| Gold 200+ | 89% | 11% | 58k |

</details>

### Leave / Pray

![Leave / Pray](charts/wing-statue-clicks-leave-pray.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Times clicked | Share |
|---|---:|---:|
| Pray | 280k | 99.5% |
| Leave | 1,344 | 0.5% |

</details>

## What it does with the click

### Pray: the card it takes out

560k cards over 560k clicks.

![Pray: the card it takes out](charts/wing-statue-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 517k | 92 |
| [Defend](../cards/defend.md) | 13k | 2 |
| Doubt | 6,814 | 1 |
| Pain | 3,371 | 1 |
| Parasite | 2,049 | <1 |
| Injury | 1,843 | <1 |
| Decay | 1,779 | <1 |
| [Entrench](../cards/entrench.md) | 1,748 | <1 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Destroy / Leave / Pray

**Destroy / Leave / Pray:** the AI presses Pray 86% of the time. Matched on the state, Pray goes with +2.66 ±0.26 more wins per 100 than the other buttons.

![Destroy / Leave / Pray](charts/wing-statue-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Pray | +2.66 ±0.26 | 86.0% | 326k | 94.7% |
| Destroy | -2.66 ±0.26 | 14.0% | 326k | 91.2% |
| Leave | – | 0.0% | 326k | – |

</details>

### Leave / Pray

**Leave / Pray:** the AI presses Pray 100% of the time. The other buttons are too rare to compare.

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Pray | – | 99.5% | 281k | 93.7% |
| Leave | – | 0.5% | 281k | 82.6% |

</details>

## Running into it

![Running into it](charts/wing-statue-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | B | +0.56 ±0.07 | 607k |
| First half of the act | – | +0.52 ±0.08 | 425k |
| Second half of the act | – | +0.63 ±0.12 | 182k |
| HP under 35% | – | (+0.15 ±0.74) | 9,930 |
| HP 35-59% | – | +0.57 ±0.24 | 59k |
| HP 60-84% | – | +0.47 ±0.12 | 202k |
| HP 85%+ | – | +0.62 ±0.08 | 336k |
| Gold under 35 | – | +0.56 ±0.20 | 69k |
| Gold 35-49 | – | +0.55 ±0.27 | 38k |
| Gold 50-74 | – | +0.52 ±0.23 | 52k |
| Gold 75-149 | – | +0.58 ±0.10 | 269k |
| Gold 150-299 | – | +0.55 ±0.14 | 142k |
| Gold 300+ | – | +0.48 ±0.26 | 37k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/wing-statue-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +0.56 ±0.11 | 213k |  |
| [Hexaghost](boss-hexaghost.md) | +0.63 ±0.12 | 194k |  |
| [Slime Boss](boss-slime-boss.md) | +0.48 ±0.11 | 201k |  |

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

![Against the bosses](charts/wing-statue-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | +1.0 ±0.1 | (+0.03 ±0.04) | 211k |
| Act 1: Hexaghost | +1.1 ±0.1 | (-0.01 ±0.06) | 192k |
| Act 1: Slime Boss | +0.3 ±0.1 | -0.07 ±0.04 | 200k |

</details>

## Guides that mention it

- **Cards:** [Clash](../cards/clash.md), [Defend](../cards/defend.md), [Entrench](../cards/entrench.md), [Limit Break](../cards/limit-break.md), [Searing Blow](../cards/searing-blow.md), [Strike](../cards/strike.md).
