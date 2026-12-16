# World of Goop

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/world-of-goop.html)** · hover for exact numbers, sortable tables

**Tier F**, ranked 45 of 50. Running into it is worth -1.03 ±0.07 Heart wins per 100 runs, against running into another event (604k visits).

**Where:** Act 1.

## The short answer

- **Clicks:** **Gather Gold** 92% (556k), **Leave It** 8% (49k).
- **Does it make sense?** Yes. It takes the gold unless it is badly hurt.

## What each button does

Gold lying in a pool of slime.

- **Gather Gold:** Take damage, gain 75 gold.
- **Leave It:** Lose some gold.

On average a visit changes HP by -10.0, max HP by 0.0 and gold by +66 (up to the event's last button), and the deck by 0.00 cards (from arrival to the next floor). 604k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gather Gold | -11.0 | 0.0 | +75 | 0.00 | 0.00 | – | 556k |
| Leave It | 0.0 | 0.0 | -40 | 0.00 | 0.00 | – | 49k |

</details>

## What the AI clicks

### Gather Gold / Leave It

![Gather Gold / Leave It](charts/world-of-goop-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Gather Gold | 556k | 92.0% |
| Leave It | 49k | 8.0% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Gather Gold / Leave It](charts/world-of-goop-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Gather Gold | Leave It | n screens |
|---|---:|---:|---:|
| Act 1 | 92% | 8% | 604k |
| HP under 35% | 45% | 55% | 9,329 |
| HP 35-59% | 76% | 24% | 60k |
| HP 60-84% | 90% | 10% | 206k |
| HP 85%+ | 97% | 3% | 329k |
| Gold under 75 | 86% | 14% | 162k |
| Gold 75-199 | 95% | 5% | 341k |
| Gold 200+ | 93% | 7% | 101k |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Gather Gold / Leave It

**Gather Gold / Leave It:** the AI presses Gather Gold 92% of the time. Matched on the state, Gather Gold goes with +3.56 ±0.29 more wins per 100 than the other buttons.

![Gather Gold / Leave It](charts/world-of-goop-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Gather Gold | +3.56 ±0.29 | 92.0% | 604k | 93.0% |
| Leave It | -3.56 ±0.29 | 8.0% | 604k | 87.8% |

</details>

## Running into it

![Running into it](charts/world-of-goop-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | F | -1.03 ±0.07 | 604k |
| First half of the act | – | -0.98 ±0.08 | 423k |
| Second half of the act | – | -1.13 ±0.12 | 182k |
| HP under 35% | – | -4.83 ±0.76 | 9,318 |
| HP 35-59% | – | -1.79 ±0.24 | 60k |
| HP 60-84% | – | -1.10 ±0.11 | 206k |
| HP 85%+ | – | -0.74 ±0.09 | 329k |
| Gold under 35 | – | -0.88 ±0.20 | 69k |
| Gold 35-49 | – | -1.22 ±0.26 | 39k |
| Gold 50-74 | – | -0.98 ±0.23 | 53k |
| Gold 75-149 | – | -1.02 ±0.10 | 273k |
| Gold 150-299 | – | -1.09 ±0.14 | 135k |
| Gold 300+ | – | -0.95 ±0.26 | 35k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/world-of-goop-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | -0.94 ±0.11 | 213k | yes |
| [Hexaghost](boss-hexaghost.md) | -1.12 ±0.12 | 193k |  |
| [Slime Boss](boss-slime-boss.md) | -1.03 ±0.11 | 199k |  |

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

![Worse with](charts/world-of-goop-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Pommel Strike](../cards/pommel-strike.md) | card | -1.13 ±0.12 | -0.82 | -0.31 ±0.13 | -1.01 ±0.08 | 162k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/world-of-goop-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -0.6 ±0.1 | -0.25 ±0.03 | 211k |
| Act 1: Hexaghost | +0.5 ±0.1 | -0.42 ±0.06 | 191k |
| Act 1: Slime Boss | -0.3 ±0.1 | -0.24 ±0.04 | 198k |

</details>
