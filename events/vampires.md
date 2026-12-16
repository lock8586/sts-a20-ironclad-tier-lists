# Vampires

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/vampires.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 36 of 50. Running into it is worth -0.59 ±0.05 Heart wins per 100 runs, against running into another event (656k visits).

**Where:** Act 2.

## The short answer

- **Clicks:** **Refuse** 94% (572k), **Accept** 6% (38k).
- **Clicks:** **Refuse** 66% (30k), **Give the Blood Vial** 34% (15k).
- **Accept takes out:** Strike 100%.
- **Accept brings in:** Bite 100%.
- **Give the Blood Vial takes out:** Strike 100%.
- **Give the Blood Vial brings in:** Bite 100%.
- **Does it make sense?** Mostly. It usually keeps its Strikes. The Blood Vial trade, which costs no max HP, is taken much more often than the paid version.

## What each button does

Vampires offer to share their gift.

- **Accept:** Swap every Strike for five Bites, lose 30% of max HP.
- **Give the Blood Vial:** Get the Bites without losing max HP.
- **Refuse:** Nothing.

On average a visit changes HP by -0.4, max HP by -1.5 and gold by 0 (up to the event's last button), and the deck by +0.07 cards (from arrival to the next floor). 656k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Refuse | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 602k |
| Accept | -6.1 | -24.9 | +3 | +0.72 | 0.00 | – | 38k |
| Give the Blood Vial | 0.0 | 0.0 | +3 | +1.17 | 0.00 | – | 15k |

</details>

## What the AI clicks

### Accept / Refuse

![Accept / Refuse](charts/vampires-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Times clicked | Share |
|---|---:|---:|
| Refuse | 572k | 93.7% |
| Accept | 38k | 6.3% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Accept / Refuse](charts/vampires-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Refuse | Accept | n screens |
|---|---:|---:|---:|
| Act 2 | 94% | 6% | 611k |
| HP under 35% | 74% | 26% | 7,809 |
| HP 35-59% | 82% | 18% | 46k |
| HP 60-84% | 89% | 11% | 183k |
| HP 85%+ | 98% | 2% | 374k |
| Gold under 75 | 94% | 6% | 138k |
| Gold 75-199 | 95% | 5% | 237k |
| Gold 200+ | 92% | 8% | 236k |

</details>

### Accept / Refuse / Give the Blood Vial

![Accept / Refuse / Give the Blood Vial](charts/vampires-clicks-accept-refuse-give-the-blood-vial.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Times clicked | Share |
|---|---:|---:|
| Refuse | 30k | 66.2% |
| Give the Blood Vial | 15k | 33.8% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Accept / Refuse / Give the Blood Vial](charts/vampires-switch-accept-refuse-give-the-blood-vial.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Refuse | Give the Blood Vial | n screens |
|---|---:|---:|---:|
| Act 2 | 66% | 34% | 45k |
| HP 35-59% | 52% | 48% | 3,489 |
| HP 60-84% | 58% | 42% | 13k |
| HP 85%+ | 72% | 28% | 28k |
| Gold under 75 | 66% | 34% | 9,936 |
| Gold 75-199 | 72% | 28% | 18k |
| Gold 200+ | 61% | 39% | 17k |

</details>

## What it does with the click

### Accept: the card it takes out

164k cards over 38k clicks.

![Accept: the card it takes out](charts/vampires-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 164k | 428 |

</details>

### Accept: the card that comes in

192k cards over 38k clicks.

![Accept: the card that comes in](charts/vampires-picks-accept-the-card-that-comes-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Bite | 192k | 500 |

</details>

### Give the Blood Vial: the card it takes out

59k cards over 15k clicks.

![Give the Blood Vial: the card it takes out](charts/vampires-picks-give-the-blood-vial-the-card-it-takes-out.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 59k | 383 |

</details>

### Give the Blood Vial: the card that comes in

77k cards over 15k clicks.

![Give the Blood Vial: the card that comes in](charts/vampires-picks-give-the-blood-vial-the-card-that-comes-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Bite | 77k | 500 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Accept / Refuse

**Accept / Refuse:** the AI presses Refuse 94% of the time. Matched on the state, Refuse goes with +5.37 ±0.29 more wins per 100 than the other buttons.

![Accept / Refuse](charts/vampires-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Refuse | +5.37 ±0.29 | 93.7% | 611k | 95.2% |
| Accept | -5.37 ±0.29 | 6.3% | 611k | 87.5% |

</details>

### Accept / Refuse / Give the Blood Vial

**Accept / Refuse / Give the Blood Vial:** the AI presses Refuse 66% of the time. Matched on the state, Refuse goes with +2.23 ±0.47 more wins per 100 than the other buttons.

![Accept / Refuse / Give the Blood Vial](charts/vampires-by-button-screen-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Refuse | +2.23 ±0.47 | 66.2% | 45k | 95.9% |
| Give the Blood Vial | -2.23 ±0.47 | 33.8% | 45k | 93.3% |

</details>

## Running into it

![Running into it](charts/vampires-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.59 ±0.05 | 656k |
| First half of the act | – | -0.56 ±0.07 | 462k |
| Second half of the act | – | -0.66 ±0.09 | 194k |
| HP under 35% | – | (-0.45 ±0.93) | 8,448 |
| HP 35-59% | – | -0.95 ±0.29 | 49k |
| HP 60-84% | – | -0.65 ±0.11 | 196k |
| HP 85%+ | – | -0.51 ±0.05 | 402k |
| Gold under 35 | – | -0.72 ±0.19 | 60k |
| Gold 35-49 | – | -0.69 ±0.25 | 32k |
| Gold 50-74 | – | -0.90 ±0.19 | 55k |
| Gold 75-149 | – | -0.64 ±0.11 | 153k |
| Gold 150-299 | – | -0.50 ±0.08 | 254k |
| Gold 300+ | – | -0.44 ±0.13 | 102k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/vampires-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | -0.54 ±0.09 | 219k |  |
| [The Collector](boss-the-collector.md) | -0.67 ±0.10 | 218k | yes |
| [Bronze Automaton](boss-bronze-automaton.md) | -0.55 ±0.09 | 219k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/vampires-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Blood Vial](../relics/blood-vial.md) | relic | +0.06 ±0.21 | -0.69 | +0.75 ±0.22 | -0.64 ±0.06 | 45k |

</details>

**Worse with**

![Worse with](charts/vampires-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Reaper](../cards/reaper.md) | card | -0.68 ±0.09 | -0.36 | -0.31 ±0.10 | -0.56 ±0.07 | 166k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/vampires-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | -0.8 ±0.1 | -0.09 ±0.03 | 217k |
| Act 2: The Collector | -1.1 ±0.1 | -0.21 ±0.05 | 216k |
| Act 2: Bronze Automaton | -1.1 ±0.1 | -0.16 ±0.04 | 216k |

</details>

## Guides that mention it

- **Relics:** [Blood Vial](../relics/blood-vial.md).
