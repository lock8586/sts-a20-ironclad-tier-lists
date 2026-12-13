# Old Beggar

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/old-beggar.html)** · hover for exact numbers, sortable tables

**Tier C**, ranked 26 of 50. Running into it is worth -0.09 ±0.06 Heart wins per 100 runs, against running into another event (519k visits).

**Where:** Act 2; needs 75+ gold.

## The short answer

- **Clicks:** **Offer Gold** 97% (503k), **Leave** 3% (16k).
- **Offer Gold takes out:** Strike 73%, Defend 5%, Anger 2%.
- **Does it make sense?** Looks odd. It pays 75 gold to remove a card almost every time, yet the few runs that leave did a little better. The gold may be worth more at a shop. Worth testing.

## What each button does

A beggar who can take a card off your hands.

- **Offer Gold:** Pay 75 gold, remove a card.
- **Leave:** Nothing.

On average a visit changes HP by 0.0, max HP by 0.0 and gold by -73 (up to the event's last button), and the deck by -0.97 cards (from arrival to the next floor). 519k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Offer Gold | 0.0 | 0.0 | -75 | -1.00 | 0.00 | – | 503k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 16k |

</details>

## What the AI clicks

### Leave / Offer Gold

![Leave / Offer Gold](charts/old-beggar-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Offer Gold | 503k | 96.9% |
| Leave | 16k | 3.1% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Leave / Offer Gold](charts/old-beggar-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Offer Gold | Leave | n screens |
|---|---:|---:|---:|
| Act 2 | 97% | 3% | 519k |
| HP under 35% | 97% | 3% | 6,341 |
| HP 35-59% | 98% | 2% | 37k |
| HP 60-84% | 97% | 3% | 153k |
| HP 85%+ | 96% | 4% | 322k |
| Gold 75-199 | 96% | 4% | 260k |
| Gold 200+ | 98% | 2% | 259k |

</details>

## What it does with the click

### Offer Gold: the card it takes out

502k cards over 502k clicks.

![Offer Gold: the card it takes out](charts/old-beggar-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 369k | 73 |
| [Defend](../cards/defend.md) | 27k | 5 |
| [Anger](../cards/anger.md) | 12k | 2 |
| [Perfected Strike](../cards/perfected-strike.md) | 6,600 | 1 |
| [Wild Strike](../cards/wild-strike.md) | 5,579 | 1 |
| [Clash](../cards/clash.md) | 5,217 | 1 |
| [Searing Blow](../cards/searing-blow.md) | 5,095 | 1 |
| [Twin Strike](../cards/twin-strike.md) | 4,499 | 1 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Leave / Offer Gold

**Leave / Offer Gold:** the AI presses Offer Gold 97% of the time. Matched on the state, Leave goes with +0.81 ±0.32 more wins per 100 than the other buttons.

![Leave / Offer Gold](charts/old-beggar-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Offer Gold | -0.81 ±0.32 | 96.9% | 519k | 95.3% |
| Leave | +0.81 ±0.32 | 3.1% | 519k | 96.7% |

</details>

## Running into it

![Running into it](charts/old-beggar-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | C | -0.09 ±0.06 | 519k |
| First half of the act | – | -0.10 ±0.08 | 353k |
| Second half of the act | – | (-0.06 ±0.09) | 166k |
| HP under 35% | – | +1.20 ±1.06 | 6,338 |
| HP 35-59% | – | (+0.07 ±0.33) | 37k |
| HP 60-84% | – | (-0.08 ±0.13) | 153k |
| HP 85%+ | – | -0.13 ±0.06 | 322k |
| Gold 75-149 | – | (-0.10 ±0.11) | 156k |
| Gold 150-299 | – | -0.14 ±0.08 | 259k |
| Gold 300+ | – | (+0.06 ±0.13) | 104k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/old-beggar-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | (-0.09 ±0.10) | 174k |  |
| [The Collector](boss-the-collector.md) | (-0.08 ±0.11) | 172k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | (-0.09 ±0.10) | 173k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/old-beggar-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Second Wind](../cards/second-wind.md) | card | +0.12 ±0.09 | -0.12 | +0.24 ±0.10 | -0.20 ±0.08 | 168k |

</details>

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/old-beggar-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | +0.2 ±0.1 | (-0.03 ±0.04) | 173k |
| Act 2: The Collector | +0.3 ±0.1 | (-0.01 ±0.06) | 171k |
| Act 2: Bronze Automaton | +0.2 ±0.1 | (-0.04 ±0.05) | 171k |

</details>

## Guides that mention it

- **Cards:** 24 guides list it in their Events table ([all cards](../cards/README.md)).
