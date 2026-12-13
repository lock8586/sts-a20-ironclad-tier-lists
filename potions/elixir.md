# Elixir

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/elixir.html)** · hover for exact numbers, sortable tables

**Tier C** uncommon potion, ranked 25 of 33. Getting it as a fight drop instead of another potion is worth -0.12 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 3 (+0.17), least in Act 1 (-0.50).
- **In shops:** the AI buys it 7% of the times it can pay (78 gold on average).
- **Drunk most readily at:** The Heart (69% of fights it was carried into).
- **Better if you already have:** [Unceasing Top](../relics/unceasing-top.md), [Cursed Key](../relics/cursed-key.md), [Mark of Pain](../relics/mark-of-pain.md), [Juzu Bracelet](../relics/juzu-bracelet.md).

## Rating

![Rating](charts/elixir-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | C | -0.12 ±0.03 | 87% | 1.7M |
| Fight drop | Act 1 | D | -0.50 ±0.06 | 90% | 596k |
| Fight drop | Act 2 | C | (-0.01 ±0.05) | 89% | 543k |
| Fight drop | Act 3 | B | +0.17 ±0.04 | 83% | 507k |
| Shop | All acts | – | (0.00 ±0.03) | 7% | 2.0M |
| Shop | Act 1 | – | (+0.02 ±0.07) | <1% | 457k |
| Shop | Act 2 | – | (-0.04 ±0.05) | 1% | 604k |
| Shop | Act 3 | – | (0.00 ±0.04) | 2% | 540k |
| Shop | Act 4 | – | +0.04 ±0.04 | 30% | 395k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/elixir-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | -0.16 ±0.04 | 86% | 1.0M |
| Elite | -0.09 ±0.05 | 89% | 474k |
| Boss | (0.00 ±0.10) | 90% | 137k |
| Event fight | (+0.13 ±0.14) | 88% | 50k |

</details>

![When it is worth most](charts/elixir-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | -0.17 ±0.04 | 100% | 1.2M |
| All full | (0.00 ±0.05) | 57% | 504k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/elixir-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | <1% | 430k |
| Act 2 | 1% | 577k |
| Act 3 | 2% | 528k |
| Act 4 | 32% | 379k |

</details>

![When the AI buys it](charts/elixir-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 10% | 11k |
| 75-149 | 5% | 358k |
| 150-224 | 7% | 489k |
| 225-299 | 8% | 453k |
| 300 or more | 8% | 602k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/elixir-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 6% | 3.9M |
| Elite fights | 19% | 1.7M |
| Act 1 boss | 22% | 229k |
| Act 2 boss | 33% | 286k |
| Act 3 bosses | 12% | 742k |
| Shield and Spear | 22% | 419k |
| The Heart | 69% | 355k |

</details>

- **Turn:** 1: 17%, 2-3: 55%, 4-6: 23%, 7 or later: 6% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 3%, 30-60% 10%, 60% or more 88%.
- **Most often in:** The Heart (22%), Shield and Spear (8%), Lagavulin (6%), Gremlin Nob (5%), Book of Stabbing (4%).
- **Thrown away instead:** 30% of the times it left a slot by drinking or discarding.

## Synergies and anti-synergies

### Getting it, given what you already hold

**Does it get better or worse with what you already hold?** Numbers are extra Heart wins per 100 runs whose fight dropped this potion, against a drop of another potion.

- **With it:** what the drop is worth to runs already holding that card, relic or potion.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#potion-guides)).

**Better with**

![Better with](charts/elixir-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Dark Embrace](../cards/dark-embrace.md) | card | +0.16 ±0.04 | -0.12 | +0.28 ±0.04 | -0.27 ±0.04 | 607k |
| [Havoc](../cards/havoc.md) | card | +0.13 ±0.07 | -0.14 | +0.26 ±0.07 | -0.17 ±0.03 | 264k |
| [Feel No Pain](../cards/feel-no-pain.md) | card | +0.13 ±0.04 | -0.13 | +0.26 ±0.04 | -0.29 ±0.04 | 697k |
| [Immolate](../cards/immolate.md) | card | +0.09 ±0.10 | -0.14 | +0.23 ±0.11 | -0.14 ±0.03 | 144k |
| [Impervious](../cards/impervious.md) | card | +0.11 ±0.05 | -0.11 | +0.23 ±0.06 | -0.18 ±0.03 | 341k |
| [Warcry](../cards/warcry.md) | card | +0.11 ±0.05 | -0.10 | +0.21 ±0.06 | -0.17 ±0.03 | 326k |
| [Unceasing Top](../relics/unceasing-top.md) | relic | +0.36 ±0.17 | -0.12 | +0.48 ±0.17 | -0.13 ±0.03 | 49k |
| [Cursed Key](../relics/cursed-key.md) | relic | +0.20 ±0.11 | -0.12 | +0.33 ±0.11 | -0.14 ±0.03 | 109k |
| [Mark of Pain](../relics/mark-of-pain.md) | relic | +0.21 ±0.12 | -0.10 | +0.32 ±0.13 | -0.14 ±0.03 | 74k |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | relic | +0.15 ±0.15 | -0.15 | +0.31 ±0.15 | -0.13 ±0.03 | 76k |
| [Potion Belt](../relics/potion-belt.md) | relic | +0.20 ±0.09 | -0.10 | +0.30 ±0.10 | -0.14 ±0.03 | 120k |
| [Toy Ornithopter](../relics/toy-ornithopter.md) | relic | +0.18 ±0.10 | -0.11 | +0.29 ±0.10 | -0.14 ±0.03 | 123k |

</details>

**Worse with**

No card, relic or potion passes the bar.

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

![Cards, while it sits in a slot](charts/elixir-cards-once-held.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|
| [Feel No Pain](../cards/feel-no-pain.md) | +0.93 ±0.08 | +0.71 | +0.23 ±0.08 | +0.82 ±0.02 | 199k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

A drop of this potion against a drop of another, followed to the next act boss (for Shield and Spear and the Heart: drops in Act 3). Positive is good. It is measured per drop, so it counts the runs that drank it earlier or never drank it, and is much smaller than what drinking it in that fight does. ± = 2 standard errors. (Brackets) = cannot be told from zero.

![Against the bosses](charts/elixir-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n offered |
|---|---:|---:|---:|
| Act 1: Slime Boss | -0.70 ±0.07 | -0.17 ±0.04 | 176k |
| Act 1: The Guardian | -0.41 ±0.06 | -0.04 ±0.03 | 172k |
| Act 1: Hexaghost | -0.35 ±0.07 | -0.18 ±0.05 | 176k |
| Act 2: Bronze Automaton | +0.74 ±0.07 | +0.11 ±0.04 | 157k |
| Act 2: The Champ | +0.37 ±0.06 | +0.07 ±0.03 | 157k |
| Act 2: The Collector | +0.58 ±0.08 | +0.07 ±0.05 | 158k |
| Act 3: Awakened One | +0.19 ±0.04 | (+0.02 ±0.02) | 337k |
| Act 3: Time Eater | +0.13 ±0.04 | (0.00 ±0.02) | 337k |
| Act 3: Donu and Deca | +0.08 ±0.03 | (+0.01 ±0.01) | 337k |
| Act 4: Shield and Spear | +0.18 ±0.03 | +0.01 ±0.01 | 503k |
| Act 4: The Heart | +0.41 ±0.06 | +0.11 ±0.03 | 502k |

</details>

## Where it comes from

Of the 1.7M times a run got one: fight drops 89%, bought in shops 8%, events 2%, Neow <1%, Cauldron <1%.
