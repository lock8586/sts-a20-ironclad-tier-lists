# The Cleric

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/the-cleric.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 31 of 50. Running into it is worth -0.39 ±0.07 Heart wins per 100 runs, against running into another event (540k visits).

**Where:** Act 1; needs 35+ gold.

## The short answer

- **Clicks:** **Purify** 69% (344k), **Heal** 23% (114k), **Leave** 9% (44k).
- **Clicks:** **Leave** 56% (21k), **Heal** 44% (16k).
- **Purify takes out:** Strike 93%, Doubt 2%, Defend 1%.
- **Does it make sense?** Yes. It buys the removal when it can afford it and healthy, and the heal when it is hurt.

## What each button does

A healer who works for gold.

- **Heal:** Pay 35 gold, heal a quarter of max HP.
- **Purify:** Pay 75 gold, remove a card.
- **Leave:** Nothing.

On average a visit changes HP by +4.1, max HP by 0.0 and gold by -56 (up to the event's last button), and the deck by -0.64 cards (from arrival to the next floor). 540k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Purify | 0.0 | 0.0 | -75 | -1.00 | 0.00 | – | 344k |
| Heal | +17.1 | 0.0 | -35 | 0.00 | 0.00 | – | 130k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 65k |

</details>

## What the AI clicks

### Heal / Leave / Purify

![Heal / Leave / Purify](charts/the-cleric-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Times clicked | Share |
|---|---:|---:|
| Purify | 344k | 68.5% |
| Heal | 114k | 22.7% |
| Leave | 44k | 8.8% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Heal / Leave / Purify](charts/the-cleric-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Purify | Heal | Leave | n screens |
|---|---:|---:|---:|---:|
| Act 1 | 69% | 23% | 9% | 502k |
| HP under 35% | 26% | 74% | 0% | 9,241 |
| HP 35-59% | 46% | 53% | 1% | 56k |
| HP 60-84% | 57% | 41% | 2% | 176k |
| HP 85%+ | 83% | 2% | 15% | 261k |
| Gold under 75 | 0% | 47% | 53% | 50k |
| Gold 75-199 | 77% | 19% | 4% | 341k |
| Gold 200+ | 74% | 22% | 4% | 111k |

</details>

### Heal / Leave

![Heal / Leave](charts/the-cleric-clicks-heal-leave.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Times clicked | Share |
|---|---:|---:|
| Leave | 21k | 55.9% |
| Heal | 16k | 44.1% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Heal / Leave](charts/the-cleric-switch-heal-leave.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Leave | Heal | n screens |
|---|---:|---:|---:|
| Act 1 | 56% | 44% | 37k |
| HP 35-59% | 7% | 93% | 2,674 |
| HP 60-84% | 11% | 89% | 11k |
| HP 85%+ | 84% | 16% | 23k |
| Gold under 75 | 56% | 44% | 37k |

</details>

## What it does with the click

### Purify: the card it takes out

344k cards over 344k clicks.

![Purify: the card it takes out](charts/the-cleric-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 319k | 93 |
| Doubt | 5,954 | 2 |
| [Defend](../cards/defend.md) | 3,290 | 1 |
| Pain | 3,008 | 1 |
| Regret | 1,607 | <1 |
| Injury | 1,277 | <1 |
| Decay | 1,276 | <1 |
| Parasite | 1,251 | <1 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Heal / Leave / Purify

**Heal / Leave / Purify:** the AI presses Purify 69% of the time. Matched on the state, Purify goes with +2.62 ±0.22 more wins per 100 than the other buttons.

![Heal / Leave / Purify](charts/the-cleric-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Purify | +2.62 ±0.22 | 68.5% | 502k | 93.9% |
| Heal | -2.54 ±0.25 | 22.7% | 502k | 91.1% |
| Leave | -1.33 ±0.35 | 8.8% | 502k | 92.5% |

</details>

### Heal / Leave

**Heal / Leave:** the AI presses Leave 56% of the time. Matched on the state, Leave goes with +1.95 ±0.80 more wins per 100 than the other buttons.

![Heal / Leave](charts/the-cleric-by-button-screen-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Leave | +1.95 ±0.80 | 55.9% | 37k | 93.4% |
| Heal | -1.95 ±0.80 | 44.1% | 37k | 91.8% |

</details>

## Running into it

![Running into it](charts/the-cleric-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.39 ±0.07 | 540k |
| First half of the act | – | -0.56 ±0.09 | 364k |
| Second half of the act | – | (-0.02 ±0.12) | 175k |
| HP under 35% | – | +2.12 ±0.74 | 9,665 |
| HP 35-59% | – | +0.33 ±0.24 | 58k |
| HP 60-84% | – | -0.32 ±0.12 | 187k |
| HP 85%+ | – | -0.66 ±0.09 | 284k |
| Gold 35-49 | – | -0.70 ±0.27 | 37k |
| Gold 50-74 | – | -0.52 ±0.23 | 50k |
| Gold 75-149 | – | -0.53 ±0.10 | 270k |
| Gold 150-299 | – | (-0.08 ±0.13) | 145k |
| Gold 300+ | – | (-0.05 ±0.25) | 37k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/the-cleric-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | -0.31 ±0.11 | 189k |  |
| [Hexaghost](boss-hexaghost.md) | -0.49 ±0.13 | 172k |  |
| [Slime Boss](boss-slime-boss.md) | -0.37 ±0.12 | 178k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/the-cleric-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Pommel Strike](../cards/pommel-strike.md) | card | -0.08 ±0.12 | -0.42 | +0.34 ±0.14 | -0.52 ±0.08 | 146k |

</details>

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/the-cleric-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -0.1 ±0.1 | (-0.01 ±0.04) | 188k |
| Act 1: Hexaghost | -0.8 ±0.1 | -0.13 ±0.06 | 171k |
| Act 1: Slime Boss | -0.6 ±0.1 | -0.09 ±0.04 | 177k |

</details>

## Guides that mention it

- **Cards:** [Strike](../cards/strike.md).
