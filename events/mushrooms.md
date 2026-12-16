# Mushrooms

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/mushrooms.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 6 of 50. Running into it is worth +1.13 ±0.10 Heart wins per 100 runs, against running into another event (256k visits).

**Where:** Act 1; needs floor 7 or later.

## The short answer

- **Clicks:** **Stomp** 98% (252k), **Eat** 2% (4,255).
- **Does it make sense?** Yes. It fights for the relic and only eats, taking the Parasite curse, when it is hurt.

## What each button does

A clearing full of mushrooms.

- **Stomp:** Fight the Fungi Beasts for the Odd Mushroom relic.
- **Eat:** Heal a quarter of max HP and get the Parasite curse.

On average a visit changes HP by +0.4, max HP by 0.0 and gold by 0 (up to the event's last button), and the deck by +0.75 cards (from arrival to the next floor). 256k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stomp | 0.0 | 0.0 | 0 | +0.75 | 0.99 | 0.15% | 252k |
| Eat | +18.5 | +0.2 | 0 | +0.86 | 0.00 | – | 4,255 |

</details>

## What the AI clicks

### Eat / Stomp

![Eat / Stomp](charts/mushrooms-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Stomp | 252k | 98.3% |
| Eat | 4,255 | 1.7% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Eat / Stomp](charts/mushrooms-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Stomp | Eat | n screens |
|---|---:|---:|---:|
| Act 1 | 98% | 2% | 256k |
| HP under 35% | 72% | 28% | 9,582 |
| HP 35-59% | 97% | 3% | 49k |
| HP 60-84% | 100% | 0% | 111k |
| HP 85%+ | 100% | 0% | 87k |
| Gold under 75 | 99% | 1% | 56k |
| Gold 75-199 | 98% | 2% | 144k |
| Gold 200+ | 98% | 2% | 57k |

</details>

- **Eat leans on Omamori**, a relic that blocks curses (here, Parasite). The AI presses Eat in 4.9% of visits once it has picked up Omamori and 1.5% when it has not, so much of what Eat shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### Stomp: the card taken afterwards (fight rewards included)

188k cards over 251k clicks.

![Stomp: the card taken afterwards (fight rewards included)](charts/mushrooms-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Shrug It Off](../cards/shrug-it-off.md) | 16k | 6 |
| [Pommel Strike](../cards/pommel-strike.md) | 15k | 6 |
| [Headbutt](../cards/headbutt.md) | 8,510 | 3 |
| [Armaments](../cards/armaments.md) | 7,811 | 3 |
| [Shockwave](../cards/shockwave.md) | 6,914 | 3 |
| [Feel No Pain](../cards/feel-no-pain.md) | 6,601 | 3 |
| [Battle Trance](../cards/battle-trance.md) | 6,506 | 3 |
| [Second Wind](../cards/second-wind.md) | 6,346 | 3 |

</details>

### Eat: the card taken afterwards (fight rewards included)

3,638 cards over 4,239 clicks.

![Eat: the card taken afterwards (fight rewards included)](charts/mushrooms-picks-eat-the-card-taken-afterwards-fight-rewards-included.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Parasite | 3,638 | 86 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Eat / Stomp

**Eat / Stomp:** the AI presses Stomp 98% of the time. Matched on the state, Stomp goes with +7.76 ±1.10 more wins per 100 than the other buttons.

![Eat / Stomp](charts/mushrooms-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Stomp | +7.76 ±1.10 | 98.3% | 256k | 94.8% |
| Eat | -7.76 ±1.10 | 1.7% | 256k | 81.7% |

</details>

## Running into it

![Running into it](charts/mushrooms-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +1.13 ±0.10 | 256k |
| First half of the act | – | +0.76 ±0.22 | 59k |
| Second half of the act | – | +1.25 ±0.11 | 197k |
| HP under 35% | – | (+0.13 ±0.75) | 9,575 |
| HP 35-59% | – | +1.31 ±0.26 | 49k |
| HP 60-84% | – | +1.25 ±0.15 | 111k |
| HP 85%+ | – | +0.99 ±0.15 | 87k |
| Gold under 35 | – | +1.24 ±0.42 | 17k |
| Gold 35-49 | – | +1.32 ±0.48 | 12k |
| Gold 50-74 | – | +1.00 ±0.32 | 26k |
| Gold 75-149 | – | +1.21 ±0.17 | 92k |
| Gold 150-299 | – | +1.09 ±0.16 | 97k |
| Gold 300+ | – | +0.86 ±0.46 | 12k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/mushrooms-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +1.03 ±0.16 | 88k |  |
| [Hexaghost](boss-hexaghost.md) | +1.26 ±0.19 | 83k |  |
| [Slime Boss](boss-slime-boss.md) | +1.11 ±0.17 | 85k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/mushrooms-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Immolate](../cards/immolate.md) | card | +1.86 ±0.41 | +0.90 | +0.96 ±0.42 | +1.09 ±0.10 | 13k |

</details>

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/mushrooms-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | +0.5 ±0.1 | (+0.06 ±0.06) | 88k |
| Act 1: Hexaghost | +0.7 ±0.1 | +0.22 ±0.09 | 83k |
| Act 1: Slime Boss | +0.5 ±0.1 | +0.13 ±0.07 | 85k |

</details>

## Guides that mention it

- **Relics:** [Odd Mushroom](../relics/odd-mushroom.md).
