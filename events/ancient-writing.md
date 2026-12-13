# Ancient Writing

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/ancient-writing.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 3 of 50. Running into it is worth +1.24 ±0.05 Heart wins per 100 runs, against running into another event (660k visits).

**Where:** Act 2.

- **Elegance / Simplicity:** the AI presses Elegance 65% of the time. Matched on the state, Elegance goes with +3.25 ±0.10 more wins per 100 than the other buttons.

## What each button does

Writing on a wall.

- **Elegance:** Remove a card.
- **Simplicity:** Upgrade every Strike and Defend.

On average a visit changes HP by 0.0, max HP by 0.0 and gold by 0 (up to the event's last button), and the deck by -0.65 cards (from arrival to the next floor). 660k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Elegance | 0.0 | 0.0 | 0 | -1.00 | 0.00 | – | 431k |
| Simplicity | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 229k |

</details>

## Which button, and when

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Elegance / Simplicity

**Elegance / Simplicity:** the AI presses Elegance 65% of the time. Matched on the state, Elegance goes with +3.25 ±0.10 more wins per 100 than the other buttons.

![Elegance / Simplicity](charts/ancient-writing-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Elegance | +3.25 ±0.10 | 65.3% | 660k | 97.6% |
| Simplicity | -3.25 ±0.10 | 34.7% | 660k | 94.0% |

</details>

How often the AI presses each, by the state it arrived in:

<details>
<summary title="Show the table">▦ Table</summary>

| State | Elegance | Simplicity | n screens |
|---|---:|---:|---:|
| Act 2 | 65% | 35% | 660k |
| HP under 35% | 47% | 53% | 8,575 |
| HP 35-59% | 54% | 46% | 49k |
| HP 60-84% | 59% | 41% | 195k |
| HP 85%+ | 70% | 30% | 407k |
| Gold under 75 | 66% | 34% | 149k |
| Gold 75-199 | 70% | 30% | 257k |
| Gold 200+ | 60% | 40% | 253k |

</details>

## Running into it

![Running into it](charts/ancient-writing-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +1.24 ±0.05 | 660k |
| First half of the act | – | +1.49 ±0.07 | 465k |
| Second half of the act | – | +0.64 ±0.09 | 195k |
| HP under 35% | – | +4.80 ±0.92 | 8,567 |
| HP 35-59% | – | +2.90 ±0.29 | 49k |
| HP 60-84% | – | +1.71 ±0.11 | 195k |
| HP 85%+ | – | +0.74 ±0.06 | 407k |
| Gold under 35 | – | +1.43 ±0.19 | 61k |
| Gold 35-49 | – | +1.13 ±0.25 | 33k |
| Gold 50-74 | – | +1.20 ±0.19 | 55k |
| Gold 75-149 | – | +1.22 ±0.11 | 156k |
| Gold 150-299 | – | +1.21 ±0.09 | 254k |
| Gold 300+ | – | +1.27 ±0.13 | 101k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/ancient-writing-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | +1.09 ±0.09 | 221k | yes |
| [The Collector](boss-the-collector.md) | +1.32 ±0.10 | 219k | yes |
| [Bronze Automaton](boss-bronze-automaton.md) | +1.30 ±0.09 | 220k |  |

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

![Worse with](charts/ancient-writing-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Armaments](../cards/armaments.md) | card | +1.08 ±0.08 | +1.45 | -0.37 ±0.11 | +1.39 ±0.07 | 302k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/ancient-writing-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | +0.7 ±0.1 | +0.12 ±0.03 | 219k |
| Act 2: The Collector | +1.1 ±0.1 | +0.40 ±0.05 | 218k |
| Act 2: Bronze Automaton | +0.8 ±0.1 | +0.35 ±0.04 | 219k |

</details>

## Guides that mention it

- **Cards:** [Anger](../cards/anger.md), [Bash](../cards/bash.md), [Berserk](../cards/berserk.md), [Bludgeon](../cards/bludgeon.md), [Clash](../cards/clash.md), [Cleave](../cards/cleave.md), [Clothesline](../cards/clothesline.md), [Combust](../cards/combust.md), [Defend](../cards/defend.md), [Double Tap](../cards/double-tap.md), [Dual Wield](../cards/dual-wield.md), [Entrench](../cards/entrench.md), [Fiend Fire](../cards/fiend-fire.md), [Flex](../cards/flex.md), [Headbutt](../cards/headbutt.md), [Heavy Blade](../cards/heavy-blade.md), [Hemokinesis](../cards/hemokinesis.md), [Immolate](../cards/immolate.md), [Juggernaut](../cards/juggernaut.md), [Perfected Strike](../cards/perfected-strike.md), [Rampage](../cards/rampage.md), [Rupture](../cards/rupture.md), [Searing Blow](../cards/searing-blow.md), [Sever Soul](../cards/sever-soul.md), [Strike](../cards/strike.md), [Sword Boomerang](../cards/sword-boomerang.md), [Thunderclap](../cards/thunderclap.md), [Twin Strike](../cards/twin-strike.md), [Whirlwind](../cards/whirlwind.md), [Wild Strike](../cards/wild-strike.md).
