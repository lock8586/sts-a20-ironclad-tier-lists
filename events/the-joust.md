# The Joust

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/the-joust.html)** · hover for exact numbers, sortable tables

**Tier F**, ranked 47 of 50. Running into it is worth -1.07 ±0.11 Heart wins per 100 runs, against running into another event (138k visits).

**Where:** Act 2; needs 50+ gold.

## The short answer

- **Clicks:** **Murderer** 100% (137k), Owner 445 times.
- **Does it make sense?** Yes. It bets on the likely winner. There is no way to walk past without betting.

## What each button does

Bet on a fight.

- **Murderer:** Bet 50 gold on the likely winner.
- **Owner:** Bet 50 gold on the long shot, which pays more.

On average a visit changes HP by 0.0, max HP by 0.0 and gold by +19 (up to the event's last button), and the deck by 0.00 cards (from arrival to the next floor). 138k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Murderer | 0.0 | 0.0 | -50 | 0.00 | 0.00 | – | 137k |
| Owner | 0.0 | 0.0 | -50 | 0.00 | 0.00 | – | 445 |

</details>

## What the AI clicks

### Murderer / Owner

![Murderer / Owner](charts/the-joust-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Murderer | 137k | 99.7% |
| Owner | 445 | 0.3% |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Murderer / Owner

**Murderer / Owner:** the AI presses Murderer 100% of the time. The other buttons are too rare to compare.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Murderer | – | 99.7% | 138k | 94.5% |
| Owner | – | 0.3% | 138k | 59.8% |

</details>

## Running into it

![Running into it](charts/the-joust-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | F | -1.07 ±0.11 | 138k |
| First half of the act | – | -1.19 ±0.14 | 92k |
| Second half of the act | – | -0.82 ±0.18 | 46k |
| HP 35-59% | – | -2.65 ±0.62 | 10k |
| HP 60-84% | – | -1.34 ±0.24 | 41k |
| HP 85%+ | – | -0.73 ±0.11 | 86k |
| Gold 50-74 | – | -0.85 ±0.37 | 13k |
| Gold 75-149 | – | -1.06 ±0.21 | 38k |
| Gold 150-299 | – | -1.02 ±0.17 | 62k |
| Gold 300+ | – | -1.31 ±0.27 | 24k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/the-joust-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | -0.89 ±0.19 | 46k | yes |
| [The Collector](boss-the-collector.md) | -1.18 ±0.20 | 46k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | -1.13 ±0.19 | 46k |  |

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

![Against the bosses](charts/the-joust-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | -0.7 ±0.1 | -0.15 ±0.07 | 46k |
| Act 2: The Collector | -1.0 ±0.2 | -0.27 ±0.11 | 45k |
| Act 2: Bronze Automaton | -1.0 ±0.1 | -0.36 ±0.09 | 45k |

</details>
