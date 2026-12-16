# Golden Shrine

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/golden-shrine.html)** · hover for exact numbers, sortable tables

**Tier C**, ranked 25 of 50. Running into it is worth (-0.03 ±0.06) Heart wins per 100 runs, against running into another event (519k visits).

**Where:** Any act.

## The short answer

- **Clicks:** **Pray** 65% (338k), **Desecrate** 35% (180k).
- **Desecrate brings in:** Regret 100%, Parasite 0%.
- **Does it make sense?** Mostly. It takes the big payout with its curse much more often when Omamori can block it.

## What each button does

A golden shrine.

- **Pray:** Gain 50 gold.
- **Desecrate:** Gain 275 gold and the Regret curse.
- **Leave:** Nothing.

On average a visit changes HP by +0.1, max HP by +0.1 and gold by +127 (up to the event's last button), and the deck by +0.28 cards (from arrival to the next floor). 519k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pray | 0.0 | 0.0 | +49 | 0.00 | 0.00 | – | 338k |
| Desecrate | +0.3 | +0.3 | +274 | +0.81 | 0.00 | – | 180k |

</details>

## What the AI clicks

### Desecrate / Leave / Pray

![Desecrate / Leave / Pray](charts/golden-shrine-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Pray | 338k | 65.2% |
| Desecrate | 180k | 34.8% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Desecrate / Leave / Pray](charts/golden-shrine-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Pray | Desecrate | n screens |
|---|---:|---:|---:|
| Act 1 | 57% | 43% | 158k |
| Act 2 | 63% | 37% | 163k |
| Act 3 | 73% | 27% | 198k |
| HP under 35% | 71% | 29% | 5,533 |
| HP 35-59% | 67% | 33% | 31k |
| HP 60-84% | 64% | 36% | 114k |
| HP 85%+ | 66% | 34% | 368k |
| Gold under 75 | 71% | 29% | 116k |
| Gold 75-199 | 61% | 39% | 217k |
| Gold 200+ | 67% | 33% | 186k |

</details>

- **Desecrate leans on Omamori**, a relic that blocks curses (here, Regret). The AI presses Desecrate in 89.0% of visits once it has picked up Omamori and 30.5% when it has not, so much of what Desecrate shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### Desecrate: the card that comes in

146k cards over 180k clicks.

![Desecrate: the card that comes in](charts/golden-shrine-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Regret | 146k | 81 |
| Parasite | 158 | <1 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Desecrate / Leave / Pray

**Desecrate / Leave / Pray:** the AI presses Pray 65% of the time. Matched on the state, Pray goes with +0.29 ±0.12 more wins per 100 than the other buttons.

![Desecrate / Leave / Pray](charts/golden-shrine-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Pray | +0.29 ±0.12 | 65.2% | 519k | 95.7% |
| Desecrate | -0.29 ±0.12 | 34.8% | 519k | 95.2% |

</details>

## Running into it

![Running into it](charts/golden-shrine-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | C | (-0.03 ±0.06) | 519k |
| Act 1 | – | +0.59 ±0.13 | 158k |
| Act 2 | – | -0.33 ±0.11 | 163k |
| Act 3 | – | -0.28 ±0.07 | 198k |
| First half of the act | – | +0.09 ±0.07 | 348k |
| Second half of the act | – | -0.27 ±0.10 | 171k |
| HP under 35% | – | -2.03 ±1.04 | 5,523 |
| HP 35-59% | – | -0.60 ±0.35 | 31k |
| HP 60-84% | – | -0.15 ±0.15 | 114k |
| HP 85%+ | – | +0.08 ±0.06 | 368k |
| Gold under 35 | – | -0.24 ±0.21 | 50k |
| Gold 35-49 | – | -0.38 ±0.28 | 26k |
| Gold 50-74 | – | (+0.16 ±0.22) | 40k |
| Gold 75-149 | – | +0.23 ±0.12 | 140k |
| Gold 150-299 | – | (-0.04 ±0.09) | 187k |
| Gold 300+ | – | -0.33 ±0.13 | 76k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/golden-shrine-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +0.62 ±0.20 | 55k |  |
| [Hexaghost](boss-hexaghost.md) | +0.65 ±0.23 | 51k |  |
| [Slime Boss](boss-slime-boss.md) | +0.51 ±0.21 | 52k |  |
| [The Champ](boss-the-champ.md) | -0.25 ±0.17 | 54k |  |
| [The Collector](boss-the-collector.md) | -0.42 ±0.19 | 54k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | -0.34 ±0.18 | 54k |  |
| [Awakened One](boss-awakened-one.md) | -0.26 ±0.12 | 65k |  |
| [Time Eater](boss-time-eater.md) | -0.27 ±0.12 | 66k |  |
| [Donu and Deca](boss-donu-and-deca.md) | -0.30 ±0.12 | 67k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/golden-shrine-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Omamori](../relics/omamori.md) | relic | +0.53 ±0.20 | -0.08 | +0.61 ±0.20 | -0.09 ±0.06 | 39k |

</details>

**Worse with**

![Worse with](charts/golden-shrine-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Havoc](../cards/havoc.md) | card | -0.52 ±0.14 | +0.04 | -0.56 ±0.15 | +0.04 ±0.06 | 80k |
| [Shrug It Off](../cards/shrug-it-off.md) | card | -0.29 ±0.07 | +0.18 | -0.48 ±0.10 | +0.26 ±0.09 | 285k |
| [Warcry](../cards/warcry.md) | card | -0.40 ±0.11 | +0.02 | -0.42 ±0.12 | +0.04 ±0.07 | 100k |
| [Pommel Strike](../cards/pommel-strike.md) | card | -0.26 ±0.07 | +0.14 | -0.40 ±0.09 | +0.22 ±0.10 | 287k |
| [Evolve](../cards/evolve.md) | card | -0.34 ±0.10 | +0.03 | -0.37 ±0.11 | +0.05 ±0.07 | 133k |
| [Disarm](../cards/disarm.md) | card | -0.34 ±0.11 | +0.03 | -0.37 ±0.12 | +0.04 ±0.07 | 118k |
| [Ectoplasm](../relics/ectoplasm.md) | relic | -3.73 ±0.82 | -0.01 | -3.72 ±0.83 | 0.00 ±0.06 | 5,373 |
| [Blood Vial](../relics/blood-vial.md) | relic | -0.54 ±0.20 | -0.01 | -0.53 ±0.21 | -0.01 ±0.06 | 36k |
| [Odd Mushroom](../relics/odd-mushroom.md) | relic | -0.54 ±0.25 | -0.02 | -0.52 ±0.25 | -0.03 ±0.06 | 20k |
| [Sundial](../relics/sundial.md) | relic | -0.54 ±0.25 | -0.02 | -0.52 ±0.26 | -0.02 ±0.06 | 24k |
| [Red Mask](../relics/red-mask.md) | relic | -0.51 ±0.16 | -0.01 | -0.50 ±0.17 | -0.01 ±0.06 | 39k |
| [Letter Opener](../relics/letter-opener.md) | relic | -0.49 ±0.21 | -0.01 | -0.48 ±0.22 | -0.02 ±0.06 | 30k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/golden-shrine-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | (-0.1 ±0.1) | +0.13 ±0.07 | 55k |
| Act 1: Hexaghost | -0.4 ±0.1 | +0.21 ±0.11 | 50k |
| Act 1: Slime Boss | +0.2 ±0.1 | +0.16 ±0.08 | 52k |
| Act 2: The Champ | -0.5 ±0.1 | -0.09 ±0.07 | 54k |
| Act 2: The Collector | -0.7 ±0.1 | -0.10 ±0.10 | 54k |
| Act 2: Bronze Automaton | -0.8 ±0.1 | (-0.05 ±0.09) | 53k |
| Act 3: Awakened One | -1.1 ±0.1 | -0.09 ±0.03 | 131k |
| Act 3: Time Eater | -1.0 ±0.1 | -0.09 ±0.03 | 132k |
| Act 3: Donu and Deca | -0.8 ±0.1 | -0.06 ±0.02 | 132k |

</details>
