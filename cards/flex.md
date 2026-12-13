# Flex

[All card guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/cards/flex.html)** · hover for exact numbers, sortable tables

**Tier C** card reward, ranked 38 of 72. Being offered it is worth -0.11 Heart wins per 100 runs (worse than an average offer). The AI takes it only 1% of the time, so this mostly reflects a wasted offer slot, not how bad taking it is.

- **How many to take:** **do not go looking for it.** Even the first copy is worse than an average offer, and the AI takes it only 1% of the time.
- **Pairs well with:** [Ancient Tea Set](../relics/ancient-tea-set.md), [Frozen Egg](../relics/frozen-egg.md), [Fiend Fire](fiend-fire.md), [True Grit](true-grit.md).

## By act

![By act](charts/flex-by-offered-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered in | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|
| All acts | C | -0.11 ±0.01 | 1% | 7.3M |
| Act 1 | D | -0.25 ±0.03 | 0% | 2.8M |
| Act 2 | C | -0.07 ±0.03 | 2% | 2.0M |
| Act 3 | B | +0.03 ±0.02 | 1% | 2.3M |
| Act 4 | C | (-0.04 ±0.06) | 2% | 190k |
| Shop (all acts) | Skip | -0.10 ±0.02 | 0% bought | 4.4M |

</details>

Tier letters rank cards within one row's list only; compare the numbers across rows. Skip (shop row) = the AI buys it under 10% of the time, so it gets no tier.

## When to take it

![When to take it](charts/flex-by-deck-size.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck size | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| 14 cards or fewer | -0.32 ±0.04 | 0% | 1.6M |
| 15-19 | -0.15 ±0.04 | 1% | 1.7M |
| 20-24 | -0.05 ±0.03 | 2% | 1.7M |
| 25-29 | +0.03 ±0.02 | 2% | 1.4M |
| 30 or more | (+0.01 ±0.03) | 1% | 974k |

</details>

![When to take it](charts/flex-by-hp.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| under 50% | -0.49 ±0.11 | 1% | 365k |
| 50-74% | -0.21 ±0.05 | 1% | 1.2M |
| 75% or more | -0.06 ±0.01 | 1% | 5.8M |

</details>

![When to take it](charts/flex-by-offered-as.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Plain | -0.22 ±0.02 | 1% | 6.0M |
| Upgraded | +0.44 ±0.03 | 5% | 1.3M |

</details>

## How many copies

**How many to take:** **do not go looking for it.** Even the first copy is worse than an average offer, and the AI takes it only 1% of the time.

Each row compares runs offered the card with runs offered something else at the same floor, both already holding that many copies (upgraded ones count). A plus means the copy is worth more than an average offer. A minus means worse than an average offer, not that taking it loses games: the comparison is with the other card you could have had, not with taking nothing. Runs holding many copies are ones that lived long enough to be offered them, so compare across rows with care. The one-line answer counts a copy less than 0.05 above an average offer as average.

![How many copies](charts/flex-by-copies.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Copies | Wins per 100 | Taken | n offered | Taking it, against the first copy |
|---|---:|---:|---:|---:|
| First | -0.11 ±0.01 | 1% | 7.1M | – |
| Second | (-0.01 ±0.08) | 2% | 193k | too few runs |
| Third | (+0.11 ±0.44) | 3% | 5,229 | too few runs |
| Fourth | too few runs | – | 144 | too few runs |
| Fifth or later | too few runs | – | 2 | too few runs |

</details>

The table's last column, "against the first copy", is taken against passed (another card or none) at the same floor, minus the same number for a first copy. A minus means that taking one more goes worse than taking the first did. The AI chooses when to take, so this is weaker evidence than the first number.

**By act** (wins per 100):

<details>
<summary title="Show the table">▦ Table</summary>

| Copy | Act 1 | Act 2 | Act 3 |
|---|---:|---:|---:|
| First | -0.25 ±0.03 | -0.07 ±0.03 | +0.03 ±0.02 |
| Second | (-0.20 ±0.36) | (-0.03 ±0.15) | (+0.08 ±0.09) |
| Third | too few runs | too few runs | (+0.16 ±0.48) |
| Fourth | too few runs | too few runs | too few runs |
| Fifth or later | too few runs | too few runs | too few runs |

</details>

None of the build-around cards and relics checked clearly changes this.

## Synergies and anti-synergies

**Does it get better or worse with what you already hold?** Numbers are extra Heart wins per 100 runs offered this card.

- **With it:** what being offered this card is worth to runs already holding that card, relic or potion.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#card-guides)).

A potion counts as held if it was in a slot when the card was offered. Potions get used up and replaced, and which ones a run still has depends on how the AI has been playing, so read potion rows with more caution.

### Better with

![Better with](charts/flex-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | Taken with / without | n with it |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Fiend Fire](fiend-fire.md) | card | +0.01 ±0.03 | -0.09 | +0.10 ±0.04 | -0.12 ±0.02 | 1% / 1% | 1.1M |
| [True Grit](true-grit.md) | card | +0.02 ±0.03 | -0.07 | +0.10 ±0.03 | -0.12 ±0.02 | 2% / 1% | 1.1M |
| [Sentinel](sentinel.md) | card | +0.04 ±0.04 | -0.06 | +0.09 ±0.04 | -0.11 ±0.02 | 2% / 1% | 493k |
| [Shrug It Off](shrug-it-off.md) | card | -0.02 ±0.02 | -0.11 | +0.09 ±0.02 | -0.18 ±0.02 | 1% / 1% | 3.8M |
| [Pommel Strike](pommel-strike.md) | card | -0.02 ±0.02 | -0.11 | +0.09 ±0.02 | -0.18 ±0.02 | 2% / 1% | 3.7M |
| [Warcry](warcry.md) | card | +0.01 ±0.03 | -0.07 | +0.08 ±0.03 | -0.12 ±0.02 | 2% / 1% | 1.3M |
| [Ancient Tea Set](../relics/ancient-tea-set.md) | relic | +0.04 ±0.06 | -0.09 | +0.14 ±0.06 | -0.11 ±0.02 | 2% / 1% | 451k |
| [Frozen Egg](../relics/frozen-egg.md) | relic | +0.04 ±0.05 | -0.07 | +0.11 ±0.05 | -0.11 ±0.02 | 1% / 1% | 384k |
| [Preserved Insect](../relics/preserved-insect.md) | relic | +0.04 ±0.04 | -0.07 | +0.11 ±0.04 | -0.11 ±0.02 | 1% / 1% | 572k |
| [Fusion Hammer](../relics/fusion-hammer.md) | relic | +0.04 ±0.04 | -0.07 | +0.11 ±0.04 | -0.11 ±0.02 | 1% / 1% | 573k |
| [Astrolabe](../relics/astrolabe.md) | relic | +0.04 ±0.05 | -0.07 | +0.11 ±0.05 | -0.11 ±0.02 | 2% / 1% | 454k |
| [Nunchaku](../relics/nunchaku.md) | relic | +0.03 ±0.05 | -0.08 | +0.10 ±0.05 | -0.11 ±0.02 | 1% / 1% | 500k |

</details>

### Worse with

No card, relic or potion passes the bar.

Potions are not covered: the tables these guides are built from do not record which potions a run was holding.

## Against the bosses

What one taken copy is worth in that fight: runs offered the card earlier (in that act; any act for Act 4) against runs offered something else. Which boss a run meets is random too. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. – = taken under 5% of the time.

![Against the bosses](charts/flex-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | Taken | n offered |
|---|---:|---:|---:|---:|
| Act 1: Slime Boss | – | – | 1% | 943k |
| Act 1: The Guardian | – | – | 0% | 897k |
| Act 1: Hexaghost | – | – | 1% | 929k |
| Act 2: Bronze Automaton | – | – | 2% | 679k |
| Act 2: The Champ | – | – | 2% | 665k |
| Act 2: The Collector | – | – | 2% | 673k |
| Act 3: Awakened One | – | – | 1% | 1.5M |
| Act 3: Time Eater | – | – | 1% | 1.5M |
| Act 3: Donu and Deca | – | – | 1% | 1.5M |
| Act 4: Shield and Spear | – | – | 1% | 6.9M |
| Act 4: The Heart | – | – | 1% | 6.9M |

</details>

This assumes that seeing the card without taking it changes nothing. It only counts runs that reached the fight.

## Events

What events (Neow included) did to copies of this card across all 5M games (Neow includes what the relic it gave did, such as Pandora's Box). Normal card rewards after an event's fight are not counted. "Changed" = removed, transformed or upgraded; over 100 means more than one copy per visit.

<details>
<summary title="Show the table">▦ Table</summary>

| Event | Added | Removed | Transformed | Upgraded | Changed per 100 visits holding it | Visits holding it |
|---|---:|---:|---:|---:|---:|---:|
| [Neow](../neow/README.md) | 29k | – | – | – | – | – |
| [Augmenter](../events/augmenter.md) | 18k | – | 3,822 | 1 | 20 | 19k |
| [Transmogrifier](../events/transmogrifier.md) | 7,238 | – | 1,227 | – | 8 | 15k |
| [Living Wall](../events/living-wall.md) | 6,518 | 42 | 283 | 71 | 9 | 4,580 |
| [Designer In-Spire](../events/designer-in-spire.md) | 3,199 | 975 | – | 182 | 10 | 11k |
| [Falling](../events/falling.md) | – | 2,493 | – | – | 4 | 60k |
| [Ancient Writing](../events/ancient-writing.md) | – | 1,707 | – | – | 9 | 20k |
| [Old Beggar](../events/old-beggar.md) | – | 1,546 | – | – | 10 | 15k |
| [Purifier](../events/purifier.md) | – | 1,535 | – | – | 10 | 15k |
| [We Meet Again!](../events/we-meet-again.md) | – | 946 | – | 34 | 7 | 14k |

</details>

Outside events: campfire upgrades 23k (8.1 per 100 runs that had it), shop removals 35k (12.5 per 100). n = 281k runs had it.
