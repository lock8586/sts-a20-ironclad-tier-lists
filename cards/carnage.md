# Carnage

[All card guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/cards/carnage.html)** · hover for exact numbers, sortable tables

**Tier C** card reward, ranked 27 of 72. Being offered it makes no measurable difference. The AI takes it 25% of the time.

- **Timing:** picked most in Act 1 (51%), least in Act 3 (3%).
- **How many to take:** **do not go looking for it.** Even the first copy is only about an average offer.
- **Loses value with:** [Hemokinesis](hemokinesis.md), [Art of War](../relics/art-of-war.md), [Anger](anger.md), [Metallicize](metallicize.md).

## By act

![By act](charts/carnage-by-offered-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered in | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|
| All acts | C | (-0.01 ±0.02) | 25% | 2.9M |
| Act 1 | B | +0.15 ±0.04 | 51% | 1.2M |
| Act 2 | D | -0.26 ±0.04 | 14% | 788k |
| Act 3 | C | (-0.01 ±0.03) | 3% | 860k |
| Act 4 | D | -0.09 ±0.09 | 6% | 87k |
| Shop (all acts) | Skip | (+0.01 ±0.03) | 5% bought | 1.7M |

</details>

Tier letters rank cards within one row's list only; compare the numbers across rows. Skip (shop row) = the AI buys it under 10% of the time, so it gets no tier.

## When to take it

![When to take it](charts/carnage-by-deck-size.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Deck size | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| 14 cards or fewer | +0.49 ±0.06 | 67% | 649k |
| 15-19 | -0.30 ±0.05 | 28% | 711k |
| 20-24 | -0.21 ±0.04 | 11% | 645k |
| 25-29 | -0.04 ±0.04 | 4% | 539k |
| 30 or more | (+0.02 ±0.04) | 4% | 380k |

</details>

![When to take it](charts/carnage-by-hp.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| under 50% | -0.44 ±0.16 | 30% | 161k |
| 50-74% | -0.16 ±0.07 | 32% | 505k |
| 75% or more | +0.05 ±0.02 | 23% | 2.3M |

</details>

![When to take it](charts/carnage-by-offered-as.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Plain | (-0.02 ±0.03) | 27% | 2.4M |
| Upgraded | (0.00 ±0.05) | 16% | 498k |

</details>

## How many copies

**How many to take:** **do not go looking for it.** Even the first copy is only about an average offer.

Each row compares runs offered the card with runs offered something else at the same floor, both already holding that many copies (upgraded ones count). A plus means the copy is worth more than an average offer. A minus means worse than an average offer, not that taking it loses games: the comparison is with the other card you could have had, not with taking nothing. Runs holding many copies are ones that lived long enough to be offered them, so compare across rows with care. The one-line answer counts a copy less than 0.05 above an average offer as average.

![How many copies](charts/carnage-by-copies.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Copies | Wins per 100 | Taken | n offered | Taking it, against the first copy |
|---|---:|---:|---:|---:|
| First | (+0.01 ±0.02) | 28% | 2.5M | – |
| Second | -0.14 ±0.06 | 11% | 389k | (-0.19 ±0.24) |
| Third | (-0.18 ±0.23) | 8% | 22k | too few runs |
| Fourth | too few runs | – | 854 | too few runs |
| Fifth or later | too few runs | – | 19 | too few runs |

</details>

The table's last column, "against the first copy", is taken against passed (another card or none) at the same floor, minus the same number for a first copy. A minus means that taking one more goes worse than taking the first did. The AI chooses when to take, so this is weaker evidence than the first number.

**By act** (wins per 100):

<details>
<summary title="Show the table">▦ Table</summary>

| Copy | Act 1 | Act 2 | Act 3 |
|---|---:|---:|---:|
| First | +0.19 ±0.05 | -0.27 ±0.05 | (-0.01 ±0.03) |
| Second | -0.18 ±0.14 | -0.23 ±0.11 | (-0.02 ±0.07) |
| Third | too few runs | (-0.42 ±0.44) | (+0.02 ±0.28) |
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

No card, relic or potion passes the bar.

### Worse with

![Worse with](charts/carnage-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | Taken with / without | n with it |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Hemokinesis](hemokinesis.md) | card | -0.21 ±0.10 | 0.00 | -0.21 ±0.10 | 0.00 ±0.02 | 17% / 26% | 174k |
| [Anger](anger.md) | card | -0.15 ±0.05 | +0.03 | -0.18 ±0.05 | +0.03 ±0.03 | 17% / 28% | 700k |
| [Metallicize](metallicize.md) | card | -0.17 ±0.06 | +0.01 | -0.18 ±0.06 | +0.01 ±0.03 | 15% / 27% | 462k |
| [Infernal Blade](infernal-blade.md) | card | -0.17 ±0.07 | 0.00 | -0.17 ±0.07 | 0.00 ±0.02 | 14% / 27% | 314k |
| [Pommel Strike](pommel-strike.md) | card | -0.12 ±0.03 | +0.06 | -0.17 ±0.04 | +0.10 ±0.04 | 11% / 39% | 1.5M |
| [Headbutt](headbutt.md) | card | -0.12 ±0.04 | +0.04 | -0.16 ±0.04 | +0.04 ±0.03 | 15% / 31% | 1.0M |
| [Art of War](../relics/art-of-war.md) | relic | -0.19 ±0.08 | 0.00 | -0.18 ±0.08 | 0.00 ±0.02 | 9% / 27% | 201k |

</details>

Potions are not covered: the tables these guides are built from do not record which potions a run was holding.

## Against the bosses

What one taken copy is worth in that fight: runs offered the card earlier (in that act; any act for Act 4) against runs offered something else. Which boss a run meets is random too. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. – = taken under 5% of the time.

![Against the bosses](charts/carnage-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | Taken | n offered |
|---|---:|---:|---:|---:|
| Act 1: Slime Boss | +0.7 ±0.1 | +0.10 ±0.05 | 54% | 402k |
| Act 1: The Guardian | +0.1 ±0.1 | (+0.04 ±0.04) | 52% | 388k |
| Act 1: Hexaghost | -1.9 ±0.1 | (+0.02 ±0.08) | 46% | 394k |
| Act 2: Bronze Automaton | -2.3 ±0.4 | -0.36 ±0.26 | 13% | 264k |
| Act 2: The Champ | -2.3 ±0.3 | -0.35 ±0.20 | 13% | 257k |
| Act 2: The Collector | -2.5 ±0.4 | -0.87 ±0.29 | 14% | 262k |
| Act 3: Awakened One | – | – | 3% | 572k |
| Act 3: Time Eater | – | – | 3% | 572k |
| Act 3: Donu and Deca | – | – | 3% | 571k |
| Act 4: Shield and Spear | -0.2 ±0.1 | (0.00 ±0.01) | 25% | 2.8M |
| Act 4: The Heart | -0.4 ±0.1 | -0.07 ±0.05 | 25% | 2.8M |

</details>

This assumes that seeing the card without taking it changes nothing. It only counts runs that reached the fight.

## Events

What events (Neow included) did to copies of this card across all 5M games (Neow includes what the relic it gave did, such as Pandora's Box). Normal card rewards after an event's fight are not counted. "Changed" = removed, transformed or upgraded; over 100 means more than one copy per visit.

<details>
<summary title="Show the table">▦ Table</summary>

| Event | Added | Removed | Transformed | Upgraded | Changed per 100 visits holding it | Visits holding it |
|---|---:|---:|---:|---:|---:|---:|
| [Neow](../neow/README.md) | 29k | – | – | – | – | – |
| [Falling](../events/falling.md) | – | 23k | – | – | 9 | 249k |
| [Augmenter](../events/augmenter.md) | 18k | – | 702 | 1 | <1 | 107k |
| [Living Wall](../events/living-wall.md) | 6,545 | – | – | 6,689 | 12 | 54k |
| [Transmogrifier](../events/transmogrifier.md) | 7,373 | – | 990 | – | 1 | 78k |
| [Upgrade Shrine](../events/upgrade-shrine.md) | – | – | – | 6,289 | 8 | 78k |
| [Designer In-Spire](../events/designer-in-spire.md) | 3,166 | 439 | – | 643 | 2 | 51k |
| [Shining Light](../events/shining-light.md) | – | – | – | 4,205 | 8 | 52k |
| [We Meet Again!](../events/we-meet-again.md) | – | 3,892 | – | – | 5 | 75k |
| [Ominous Forge](../events/ominous-forge.md) | – | – | – | 1,205 | 2 | 79k |

</details>

Outside events: campfire upgrades 343k (36.3 per 100 runs that had it), shop removals 20k (2.1 per 100). n = 945k runs had it.
