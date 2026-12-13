# Cursed Tome

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/cursed-tome.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 7 of 50. Running into it is worth +1.08 ±0.05 Heart wins per 100 runs, against running into another event (658k visits).

**Where:** Act 2.

## The short answer

- **Clicks:** **Read** 94% (619k), **Leave** 6% (39k).
- **Clicks:** **Take** 100% (619k), Stop 3 times.
- **Read brings in:** Necronomicurse 100%.
- **Take brings in:** Necronomicurse 100%.
- **Does it make sense?** Yes. It reads when healthy and walks away when low, and once it starts it always takes the book.

## What each button does

A book that hurts to read.

- **Read:** Lose HP page by page, then choose.
- **Take:** Take more damage and keep a book relic.
- **Stop:** Close the book for a little damage.
- **Leave:** Nothing.

On average a visit changes HP by -19.4, max HP by 0.0 and gold by 0 (up to the event's last button), and the deck by +0.16 cards (from arrival to the next floor). 658k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Read | 0.0 | 0.0 | 0 | +0.17 | 0.85 | – | 619k |
| Take | -14.9 | 0.0 | 0 | +0.17 | 0.85 | – | 619k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 39k |

</details>

## What the AI clicks

### Leave / Read

![Leave / Read](charts/cursed-tome-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Times clicked | Share |
|---|---:|---:|
| Read | 619k | 94.1% |
| Leave | 39k | 5.9% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Leave / Read](charts/cursed-tome-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Read | Leave | n screens |
|---|---:|---:|---:|
| Act 2 | 94% | 6% | 658k |
| HP under 35% | 32% | 68% | 7,624 |
| HP 35-59% | 73% | 27% | 44k |
| HP 60-84% | 92% | 8% | 190k |
| HP 85%+ | 99% | 1% | 416k |
| Gold under 75 | 93% | 7% | 149k |
| Gold 75-199 | 95% | 5% | 255k |
| Gold 200+ | 94% | 6% | 254k |

</details>

### Stop / Take

![Stop / Take](charts/cursed-tome-clicks-stop-take.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Times clicked | Share |
|---|---:|---:|
| Take | 619k | 100.0% |
| Stop | 3 | 0.0% |

</details>

## What it does with the click

### Read: the card that comes in

104k cards over 618k clicks.

![Read: the card that comes in](charts/cursed-tome-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Necronomicurse | 104k | 17 |

</details>

### Take: the card that comes in

104k cards over 618k clicks.

![Take: the card that comes in](charts/cursed-tome-picks-take-the-card-that-comes-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Necronomicurse | 104k | 17 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Leave / Read

**Leave / Read:** the AI presses Read 94% of the time. Matched on the state, Leave goes with +0.99 ±0.29 more wins per 100 than the other buttons.

![Leave / Read](charts/cursed-tome-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Read | -0.99 ±0.29 | 94.1% | 658k | 96.5% |
| Leave | +0.99 ±0.29 | 5.9% | 658k | 91.6% |

</details>

### Stop / Take

**Stop / Take:** the AI presses Take 100% of the time. The other buttons are too rare to compare.

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Take | – | 100.0% | 619k | 96.5% |
| Stop | – | 0.0% | 619k | – |

</details>

## Running into it

![Running into it](charts/cursed-tome-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +1.08 ±0.05 | 658k |
| First half of the act | – | +1.26 ±0.07 | 463k |
| Second half of the act | – | +0.67 ±0.09 | 194k |
| HP under 35% | – | -1.56 ±1.00 | 7,613 |
| HP 35-59% | – | +1.05 ±0.32 | 44k |
| HP 60-84% | – | +1.64 ±0.12 | 190k |
| HP 85%+ | – | +0.88 ±0.05 | 416k |
| Gold under 35 | – | +1.27 ±0.19 | 60k |
| Gold 35-49 | – | +1.04 ±0.25 | 33k |
| Gold 50-74 | – | +1.18 ±0.19 | 55k |
| Gold 75-149 | – | +0.89 ±0.11 | 154k |
| Gold 150-299 | – | +1.17 ±0.09 | 253k |
| Gold 300+ | – | +1.03 ±0.13 | 102k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/cursed-tome-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | +1.02 ±0.09 | 220k |  |
| [The Collector](boss-the-collector.md) | +1.15 ±0.10 | 218k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | +1.09 ±0.09 | 219k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/cursed-tome-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Bludgeon](../cards/bludgeon.md) | card | +1.78 ±0.24 | +1.18 | +0.60 ±0.25 | +1.02 ±0.06 | 39k |
| [Reaper](../cards/reaper.md) | card | +1.24 ±0.09 | +0.67 | +0.57 ±0.10 | +1.01 ±0.07 | 168k |
| [Carnage](../cards/carnage.md) | card | +1.41 ±0.14 | +1.04 | +0.38 ±0.15 | +1.00 ±0.06 | 108k |
| [Clothesline](../cards/clothesline.md) | card | +1.68 ±0.15 | +1.31 | +0.37 ±0.17 | +0.95 ±0.06 | 106k |
| [Uppercut](../cards/uppercut.md) | card | +1.35 ±0.12 | +0.99 | +0.36 ±0.13 | +0.99 ±0.06 | 136k |
| [Flame Barrier](../cards/flame-barrier.md) | card | +1.44 ±0.16 | +1.10 | +0.34 ±0.17 | +1.01 ±0.06 | 85k |
| [Snecko Eye](../relics/snecko-eye.md) | relic | +1.47 ±0.20 | +0.88 | +0.59 ±0.21 | +1.04 ±0.06 | 42k |

</details>

**Worse with**

![Worse with](charts/cursed-tome-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Rupture](../cards/rupture.md) | card | +0.39 ±0.28 | +0.97 | -0.58 ±0.28 | +1.09 ±0.06 | 23k |
| [Evolve](../cards/evolve.md) | card | +0.67 ±0.10 | +0.97 | -0.30 ±0.12 | +1.20 ±0.06 | 160k |
| [Offering](../cards/offering.md) | card | +0.46 ±0.08 | +0.73 | -0.27 ±0.09 | +1.33 ±0.07 | 200k |
| [Coffee Dripper](../relics/coffee-dripper.md) | relic | +0.50 ±0.16 | +0.96 | -0.45 ±0.17 | +1.13 ±0.06 | 65k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/cursed-tome-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | +1.2 ±0.1 | +0.23 ±0.03 | 218k |
| Act 2: The Collector | +1.7 ±0.1 | +0.44 ±0.05 | 216k |
| Act 2: Bronze Automaton | +1.7 ±0.1 | +0.35 ±0.04 | 217k |

</details>

## Guides that mention it

- **Relics:** [Enchiridion](../relics/enchiridion.md), [Necronomicon](../relics/necronomicon.md), [Nilry's Codex](../relics/nilry-s-codex.md).
