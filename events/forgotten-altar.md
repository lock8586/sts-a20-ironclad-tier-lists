# Forgotten Altar

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/forgotten-altar.html)** · hover for exact numbers, sortable tables

**Tier F**, ranked 50 of 50. Running into it is worth -1.92 ±0.05 Heart wins per 100 runs, against running into another event (656k visits).

**Where:** Act 2.

## The short answer

- **Clicks:** **Sacrifice** 87% (565k), **Desecrate** 13% (82k).
- **Desecrate brings in:** Decay 100%.
- **Does it make sense?** Mostly. It gives the HP when healthy and takes the Decay curse when it cannot, more readily with Omamori.

## What each button does

An altar that wants blood or an idol.

- **Offer: Golden Idol:** Swap the Golden Idol for the Bloody Idol.
- **Sacrifice:** Gain 5 max HP, take heavy damage.
- **Desecrate:** Get the Decay curse.

On average a visit changes HP by -19.5, max HP by +4.4 and gold by 0 (up to the event's last button), and the deck by +0.08 cards (from arrival to the next floor). 656k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sacrifice | -22.7 | +5.0 | 0 | 0.00 | 0.00 | – | 568k |
| Desecrate | +0.4 | +0.4 | 0 | +0.67 | 0.00 | – | 83k |
| Offer: Golden Idol | 0.0 | 0.0 | 0 | 0.00 | 1.00 | – | 5,351 |

</details>

## What the AI clicks

### Desecrate / Sacrifice

![Desecrate / Sacrifice](charts/forgotten-altar-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Sacrifice | 565k | 87.3% |
| Desecrate | 82k | 12.7% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Desecrate / Sacrifice](charts/forgotten-altar-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Sacrifice | Desecrate | n screens |
|---|---:|---:|---:|
| Act 2 | 87% | 13% | 648k |
| HP under 35% | 18% | 82% | 7,039 |
| HP 35-59% | 52% | 48% | 41k |
| HP 60-84% | 79% | 21% | 186k |
| HP 85%+ | 96% | 4% | 413k |
| Gold under 75 | 89% | 11% | 146k |
| Gold 75-199 | 89% | 11% | 252k |
| Gold 200+ | 84% | 16% | 249k |

</details>

- **Desecrate leans on Omamori**, a relic that blocks curses (here, Decay). The AI presses Desecrate in 55.3% of visits once it has picked up Omamori and 9.1% when it has not, so much of what Desecrate shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### Desecrate: the card that comes in

55k cards over 82k clicks.

![Desecrate: the card that comes in](charts/forgotten-altar-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Decay | 55k | 67 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Desecrate / Sacrifice

**Desecrate / Sacrifice:** the AI presses Sacrifice 87% of the time. Matched on the state, Sacrifice goes with +3.06 ±0.24 more wins per 100 than the other buttons.

![Desecrate / Sacrifice](charts/forgotten-altar-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Sacrifice | +3.06 ±0.24 | 87.3% | 648k | 94.6% |
| Desecrate | -3.06 ±0.24 | 12.7% | 648k | 86.4% |

</details>

## Running into it

![Running into it](charts/forgotten-altar-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | F | -1.92 ±0.05 | 656k |
| First half of the act | – | -2.14 ±0.07 | 462k |
| Second half of the act | – | -1.39 ±0.09 | 194k |
| HP under 35% | – | -10.66 ±1.01 | 7,188 |
| HP 35-59% | – | -5.47 ±0.32 | 42k |
| HP 60-84% | – | -2.76 ±0.11 | 189k |
| HP 85%+ | – | -1.03 ±0.05 | 417k |
| Gold under 35 | – | -2.44 ±0.19 | 60k |
| Gold 35-49 | – | -2.09 ±0.25 | 33k |
| Gold 50-74 | – | -1.99 ±0.19 | 55k |
| Gold 75-149 | – | -1.85 ±0.11 | 154k |
| Gold 150-299 | – | -1.86 ±0.08 | 252k |
| Gold 300+ | – | -1.76 ±0.13 | 101k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/forgotten-altar-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | -1.70 ±0.09 | 220k | yes |
| [The Collector](boss-the-collector.md) | -2.09 ±0.10 | 218k | yes |
| [Bronze Automaton](boss-bronze-automaton.md) | -1.97 ±0.09 | 219k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/forgotten-altar-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Twin Strike](../cards/twin-strike.md) | card | -2.04 ±0.17 | -2.42 | +0.37 ±0.18 | -1.92 ±0.06 | 81k |
| [Golden Idol](../relics/golden-idol.md) | relic | +0.22 ±0.60 | -3.21 | +3.43 ±0.60 | -1.97 ±0.05 | 8,337 |
| [Omamori](../relics/omamori.md) | relic | -1.42 ±0.20 | -2.07 | +0.65 ±0.21 | -1.98 ±0.06 | 50k |
| [Regal Pillow](../relics/regal-pillow.md) | relic | -2.03 ±0.24 | -2.57 | +0.54 ±0.25 | -1.93 ±0.05 | 42k |

</details>

**Worse with**

![Worse with](charts/forgotten-altar-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | card | -1.84 ±0.10 | -1.41 | -0.44 ±0.11 | -1.96 ±0.06 | 153k |
| [Coffee Dripper](../relics/coffee-dripper.md) | relic | -2.61 ±0.16 | -1.56 | -1.05 ±0.17 | -1.86 ±0.06 | 65k |
| [Pear](../relics/pear.md) | relic | -2.28 ±0.22 | -1.81 | -0.47 ±0.23 | -1.92 ±0.06 | 37k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/forgotten-altar-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | -0.9 ±0.1 | -0.32 ±0.03 | 216k |
| Act 2: The Collector | -1.4 ±0.1 | -0.75 ±0.05 | 214k |
| Act 2: Bronze Automaton | -1.4 ±0.1 | -0.60 ±0.04 | 215k |

</details>

## Guides that mention it

- **Relics:** [Bloody Idol](../relics/bloody-idol.md), [Golden Idol](../relics/golden-idol.md).
