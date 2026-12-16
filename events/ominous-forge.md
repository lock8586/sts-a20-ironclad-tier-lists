# Ominous Forge

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/ominous-forge.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 12 of 50. Running into it is worth +0.72 ±0.06 Heart wins per 100 runs, against running into another event (510k visits).

**Where:** Any act.

## The short answer

- **Clicks:** **Forge** 63% (322k), **Rummage** 37% (188k), Leave 3 times.
- **Forge upgrades:** Feel No Pain 12%, Pommel Strike 9%, Offering 8%.
- **Rummage brings in:** Pain 100%, Parasite 0%.
- **Does it make sense?** Mostly. It upgrades a card more often than it takes Warped Tongs, and takes the Tongs far more readily with Omamori to block the curse.

## What each button does

A forge with something left in it.

- **Forge:** Upgrade a card.
- **Rummage:** Gain the Warped Tongs relic and the Pain curse.
- **Leave:** Nothing.

On average a visit changes HP by +0.1, max HP by +0.1 and gold by 0 (up to the event's last button), and the deck by +0.31 cards (from arrival to the next floor). 510k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Forge | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 322k |
| Rummage | +0.2 | +0.2 | 0 | +0.83 | 1.00 | – | 188k |

</details>

## What the AI clicks

### Forge / Leave / Rummage

![Forge / Leave / Rummage](charts/ominous-forge-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Forge | 322k | 63.2% |
| Rummage | 188k | 36.8% |
| Leave | 3 | 0.0% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Forge / Leave / Rummage](charts/ominous-forge-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Forge | Rummage | n screens |
|---|---:|---:|---:|
| Act 1 | 29% | 71% | 169k |
| Act 2 | 75% | 25% | 156k |
| Act 3 | 84% | 16% | 185k |
| HP under 35% | 65% | 35% | 5,469 |
| HP 35-59% | 60% | 40% | 30k |
| HP 60-84% | 58% | 42% | 114k |
| HP 85%+ | 65% | 35% | 361k |
| Gold under 75 | 66% | 34% | 109k |
| Gold 75-199 | 58% | 42% | 221k |
| Gold 200+ | 69% | 31% | 180k |

</details>

- **Rummage leans on Omamori**, a relic that blocks curses (here, Pain). The AI presses Rummage in 87.8% of visits once it has picked up Omamori and 33.0% when it has not, so much of what Rummage shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### Forge: the card it upgrades

322k cards over 322k clicks.

![Forge: the card it upgrades](charts/ominous-forge-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Feel No Pain](../cards/feel-no-pain.md) | 40k | 12 |
| [Pommel Strike](../cards/pommel-strike.md) | 29k | 9 |
| [Offering](../cards/offering.md) | 25k | 8 |
| [Dark Embrace](../cards/dark-embrace.md) | 24k | 7 |
| [Armaments](../cards/armaments.md) | 18k | 6 |
| [Second Wind](../cards/second-wind.md) | 16k | 5 |
| [Corruption](../cards/corruption.md) | 12k | 4 |
| [Evolve](../cards/evolve.md) | 12k | 4 |

</details>

### Rummage: the card that comes in

156k cards over 188k clicks.

![Rummage: the card that comes in](charts/ominous-forge-picks-rummage-the-card-that-comes-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Pain | 155k | 83 |
| Parasite | 165 | <1 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Forge / Leave / Rummage

**Forge / Leave / Rummage:** the AI presses Forge 63% of the time. Matched on the state, Forge goes with +1.16 ±0.14 more wins per 100 than the other buttons.

![Forge / Leave / Rummage](charts/ominous-forge-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Forge | +1.16 ±0.14 | 63.2% | 510k | 96.7% |
| Rummage | -1.15 ±0.14 | 36.8% | 510k | 95.3% |
| Leave | – | 0.0% | 510k | – |

</details>

## Running into it

![Running into it](charts/ominous-forge-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +0.72 ±0.06 | 510k |
| Act 1 | – | +1.91 ±0.12 | 169k |
| Act 2 | – | +0.39 ±0.11 | 156k |
| Act 3 | – | -0.09 ±0.07 | 185k |
| First half of the act | – | +0.82 ±0.07 | 347k |
| Second half of the act | – | +0.50 ±0.10 | 163k |
| HP under 35% | – | +3.05 ±1.05 | 5,462 |
| HP 35-59% | – | +1.54 ±0.35 | 30k |
| HP 60-84% | – | +1.02 ±0.15 | 114k |
| HP 85%+ | – | +0.52 ±0.06 | 361k |
| Gold under 35 | – | +0.94 ±0.21 | 48k |
| Gold 35-49 | – | +1.07 ±0.28 | 25k |
| Gold 50-74 | – | +0.64 ±0.23 | 36k |
| Gold 75-149 | – | +1.16 ±0.11 | 147k |
| Gold 150-299 | – | +0.44 ±0.09 | 182k |
| Gold 300+ | – | +0.30 ±0.13 | 72k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/ominous-forge-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +1.70 ±0.19 | 60k | yes |
| [Hexaghost](boss-hexaghost.md) | +2.18 ±0.23 | 54k | yes |
| [Slime Boss](boss-slime-boss.md) | +1.89 ±0.21 | 55k |  |
| [The Champ](boss-the-champ.md) | +0.42 ±0.18 | 53k |  |
| [The Collector](boss-the-collector.md) | +0.41 ±0.19 | 52k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | +0.34 ±0.19 | 52k |  |
| [Awakened One](boss-awakened-one.md) | (-0.02 ±0.13) | 61k |  |
| [Time Eater](boss-time-eater.md) | -0.15 ±0.13 | 62k |  |
| [Donu and Deca](boss-donu-and-deca.md) | (-0.10 ±0.12) | 62k |  |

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

![Worse with](charts/ominous-forge-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Armaments](../cards/armaments.md) | card | +0.16 ±0.09 | +0.89 | -0.73 ±0.11 | +1.07 ±0.08 | 208k |
| [Limit Break](../cards/limit-break.md) | card | -0.07 ±0.26 | +0.60 | -0.67 ±0.26 | +0.73 ±0.06 | 21k |
| [Havoc](../cards/havoc.md) | card | +0.07 ±0.14 | +0.71 | -0.64 ±0.15 | +0.81 ±0.06 | 76k |
| [Immolate](../cards/immolate.md) | card | +0.17 ±0.20 | +0.77 | -0.60 ±0.21 | +0.75 ±0.06 | 42k |
| [Twin Strike](../cards/twin-strike.md) | card | +0.30 ±0.20 | +0.89 | -0.59 ±0.21 | +0.74 ±0.06 | 52k |
| [Brutality](../cards/brutality.md) | card | -0.01 ±0.15 | +0.57 | -0.58 ±0.16 | +0.78 ±0.06 | 55k |
| [Calling Bell](../relics/calling-bell.md) | relic | -0.01 ±0.41 | +0.95 | -0.96 ±0.42 | +0.72 ±0.06 | 13k |
| [Tiny House](../relics/tiny-house.md) | relic | -0.06 ±0.45 | +0.85 | -0.91 ±0.45 | +0.71 ±0.06 | 9,869 |
| [White Beast Statue](../relics/white-beast-statue.md) | relic | -0.30 ±0.20 | +0.48 | -0.78 ±0.21 | +0.75 ±0.06 | 28k |
| [Empty Cage](../relics/empty-cage.md) | relic | -0.09 ±0.32 | +0.61 | -0.71 ±0.32 | +0.72 ±0.06 | 14k |
| [Pantograph](../relics/pantograph.md) | relic | -0.15 ±0.22 | +0.56 | -0.71 ±0.22 | +0.75 ±0.06 | 28k |
| [Sundial](../relics/sundial.md) | relic | -0.07 ±0.26 | +0.63 | -0.70 ±0.26 | +0.73 ±0.06 | 23k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/ominous-forge-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | +1.9 ±0.1 | +0.39 ±0.06 | 60k |
| Act 1: Hexaghost | -0.6 ±0.1 | +0.82 ±0.11 | 53k |
| Act 1: Slime Boss | +0.6 ±0.1 | +0.47 ±0.08 | 55k |
| Act 2: The Champ | -0.1 ±0.1 | +0.12 ±0.07 | 52k |
| Act 2: The Collector | (0.0 ±0.1) | +0.19 ±0.10 | 52k |
| Act 2: Bronze Automaton | -0.2 ±0.1 | +0.19 ±0.09 | 51k |
| Act 3: Awakened One | -0.5 ±0.1 | (-0.03 ±0.03) | 123k |
| Act 3: Time Eater | -0.4 ±0.1 | (+0.02 ±0.03) | 123k |
| Act 3: Donu and Deca | -0.4 ±0.1 | (+0.02 ±0.02) | 123k |

</details>

## Guides that mention it

- **Relics:** [Warped Tongs](../relics/warped-tongs.md).
- **Cards:** 31 guides list it in their Events table ([all cards](../cards/README.md)).
