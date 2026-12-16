# Attack Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/attack-potion.html)** · hover for exact numbers, sortable tables

**Tier B** common potion, ranked 5 of 33. Getting it as a fight drop instead of another potion is worth +0.26 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.61), least in Act 3 (+0.05).
- **In shops:** the AI buys it 15% of the times it can pay (52 gold on average).
- **Drunk most readily at:** The Heart (42% of fights it was carried into).
- **Worth less if you already have:** [Tiny House](../relics/tiny-house.md), [Attack Potion](attack-potion.md), [Mark of Pain](../relics/mark-of-pain.md), [Ancient Tea Set](../relics/ancient-tea-set.md).

## Rating

![Rating](charts/attack-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | B | +0.26 ±0.03 | 88% | 2.3M |
| Fight drop | Act 1 | A | +0.61 ±0.05 | 99% | 818k |
| Fight drop | Act 2 | B | +0.10 ±0.04 | 94% | 746k |
| Fight drop | Act 3 | C | +0.05 ±0.04 | 73% | 697k |
| Shop | All acts | – | +0.04 ±0.02 | 14% | 2.7M |
| Shop | Act 1 | – | +0.13 ±0.06 | 27% | 626k |
| Shop | Act 2 | – | +0.08 ±0.05 | 16% | 822k |
| Shop | Act 3 | – | (-0.02 ±0.04) | 4% | 737k |
| Shop | Act 4 | – | -0.04 ±0.03 | 12% | 538k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/attack-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.31 ±0.03 | 89% | 1.4M |
| Elite | +0.17 ±0.04 | 85% | 651k |
| Boss | +0.17 ±0.09 | 96% | 188k |
| Event fight | (+0.09 ±0.12) | 84% | 68k |

</details>

![When it is worth most](charts/attack-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.34 ±0.03 | 100% | 1.6M |
| All full | +0.06 ±0.04 | 61% | 694k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/attack-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 28% | 607k |
| Act 2 | 16% | 805k |
| Act 3 | 4% | 729k |
| Act 4 | 12% | 526k |

</details>

![When the AI buys it](charts/attack-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 15% | 54k |
| 75-149 | 16% | 506k |
| 150-224 | 13% | 669k |
| 225-299 | 14% | 616k |
| 300 or more | 16% | 821k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/attack-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 10% | 5.5M |
| Elite fights | 39% | 2.7M |
| Act 1 boss | 28% | 376k |
| Act 2 boss | 22% | 349k |
| Act 3 bosses | 9% | 619k |
| Shield and Spear | 13% | 275k |
| The Heart | 42% | 261k |

</details>

- **Turn:** 1: 38%, 2-3: 42%, 4-6: 15%, 7 or later: 4% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 2%, 30-60% 10%, 60% or more 88%.
- **Most often in:** Slavers (12%), Gremlin Nob (11%), 3 Sentries (8%), The Heart (6%), Gremlin Leader (6%).
- **Thrown away instead:** 17% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**16 fights stand out** as places the AI turns to it; in 11 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 72% | 30% | +42 ±1 | 334k | +2.66 ±0.06 | +0.186 ±0.023 | Yes |
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 42% | 9% | +33 ±1 | 261k | -0.87 ±0.08 | -0.269 ±0.041 | No, worse |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 57% | 32% | +26 ±1 | 56k | +2.47 ±0.13 | +0.107 ±0.042 | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 35% | 9% | +26 ±1 | 291k | +0.53 ±0.05 | +0.034 ±0.018 | Yes |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 29% | 4% | +26 ±1 | 56k | +2.11 ±0.12 | +0.174 ±0.038 | Yes |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 69% | 44% | +25 ±1 | 308k | +6.86 ±0.07 | +0.153 ±0.019 | Yes |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 60% | 38% | +22 ±2 | 4,757 | +5.50 ±0.51 | +0.202 ±0.183 | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 35% | 14% | +22 ±1 | 102k | +0.27 ±0.08 | (+0.024 ±0.024) | Yes |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 61% | 39% | +22 ±2 | 3,647 | +1.01 ±0.60 | (+0.036 ±0.335) | Yes |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 15% | 4% | +11 ±1 | 80k | +0.24 ±0.09 | +0.084 ±0.024 | Yes |
| [The Collector](../enemies/the-collector.md) (Act 2 boss) | 29% | 18% | +10 ±1 | 124k | -0.43 ±0.11 | -0.143 ±0.057 | No, worse |
| [The Guardian](../enemies/the-guardian.md) (Act 1 boss) | 34% | 25% | +9 ±1 | 102k | +1.42 ±0.11 | +0.119 ±0.042 | Yes |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 20% | 11% | +9 ±1 | 154k | (-0.05 ±0.05) | (+0.003 ±0.004) | Not shown |
| [Transient](../enemies/transient.md) (Act 3 hallway) | 17% | 8% | +9 ±1 | 162k | +0.42 ±0.04 | (+0.001 ±0.008) | Yes |
| [Lots of Slimes](../enemies/lots-of-slimes.md) (Act 1 hallway) | 12% | 4% | +7 ±1 | 51k | -0.25 ±0.09 | +0.028 ±0.016 | Mixed |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) (Act 3 hallway) | 14% | 8% | +6 ±1 | 162k | (-0.02 ±0.04) | (-0.002 ±0.006) | Not shown |

- **Drunk there / Expected:** of the fights entered with it in a slot, the share in which it was drunk, against its share in the other fights of that act and type at the same HP going in. Difference is in percentage points.
- **HP saved** (points of max HP, healing counted) and **deaths avoided:** runs holding it in that fight against runs holding other potions, at the same HP, floor, deck size and number of potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero.
- **Beats other potions there?** Yes = better on HP or deaths and worse on neither; Mixed = better on one and worse on the other; No, worse = the AI reaches for it, yet another potion would have served better. Not shown = neither number can be told from zero. This is not a test against an empty slot.
- **The Heart** is set against the Act 3 bosses. It is the last fight, so there is nothing left to save a potion for.

## Synergies and anti-synergies

### Getting it, given what you already hold

**Does it get better or worse with what you already hold?** Numbers are extra Heart wins per 100 runs whose fight dropped this potion, against a drop of another potion.

- **With it:** what the drop is worth to runs already holding that card, relic or potion.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#potion-guides)).

**Better with**

No card, relic or potion passes the bar.

**Worse with**

![Worse with](charts/attack-potion-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Brutality](../cards/brutality.md) | card | +0.01 ±0.07 | +0.20 | -0.19 ±0.07 | +0.29 ±0.03 | 251k |
| [Flame Barrier](../cards/flame-barrier.md) | card | +0.06 ±0.06 | +0.24 | -0.18 ±0.07 | +0.29 ±0.03 | 313k |
| [True Grit](../cards/true-grit.md) | card | +0.03 ±0.05 | +0.19 | -0.16 ±0.06 | +0.30 ±0.03 | 363k |
| [Fiend Fire](../cards/fiend-fire.md) | card | +0.07 ±0.06 | +0.23 | -0.16 ±0.06 | +0.29 ±0.03 | 370k |
| [Havoc](../cards/havoc.md) | card | +0.08 ±0.06 | +0.24 | -0.16 ±0.06 | +0.29 ±0.03 | 361k |
| [Metallicize](../cards/metallicize.md) | card | +0.12 ±0.06 | +0.27 | -0.15 ±0.07 | +0.28 ±0.03 | 404k |
| [Tiny House](../relics/tiny-house.md) | relic | -0.24 ±0.20 | +0.28 | -0.52 ±0.20 | +0.26 ±0.03 | 39k |
| [Mark of Pain](../relics/mark-of-pain.md) | relic | -0.05 ±0.11 | +0.20 | -0.25 ±0.11 | +0.27 ±0.03 | 102k |
| [Ancient Tea Set](../relics/ancient-tea-set.md) | relic | +0.04 ±0.09 | +0.25 | -0.21 ±0.10 | +0.27 ±0.03 | 158k |
| [Maw Bank](../relics/maw-bank.md) | relic | +0.03 ±0.09 | +0.23 | -0.20 ±0.09 | +0.27 ±0.03 | 161k |
| [Lantern](../relics/lantern.md) | relic | +0.01 ±0.08 | +0.21 | -0.20 ±0.08 | +0.28 ±0.03 | 178k |
| [Omamori](../relics/omamori.md) | relic | +0.03 ±0.09 | +0.22 | -0.19 ±0.09 | +0.27 ±0.03 | 163k |
| [Attack Potion](attack-potion.md) | potion | -0.04 ±0.10 | +0.25 | -0.28 ±0.11 | +0.27 ±0.03 | 128k |

</details>

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

No card passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/attack-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +0.98 ±0.17 | +0.75 ±0.14 | 36k |
| Act 1: The Guardian | +0.64 ±0.15 | +0.21 ±0.11 | 35k |
| Act 1: Hexaghost | -5.28 ±0.17 | -1.09 ±0.20 | 33k |
| Act 2: Bronze Automaton | -5.42 ±0.22 | -1.56 ±0.18 | 25k |
| Act 2: The Champ | -4.20 ±0.24 | -1.18 ±0.20 | 16k |
| Act 2: The Collector | -3.87 ±0.20 | -1.12 ±0.17 | 36k |
| Act 3: Awakened One | -3.05 ±0.20 | -0.59 ±0.14 | 25k |
| Act 3: Time Eater | -3.61 ±0.26 | -1.62 ±0.22 | 13k |
| Act 3: Donu and Deca | -1.96 ±0.17 | -0.73 ±0.13 | 16k |
| Act 4: Shield and Spear | -5.64 ±0.16 | -0.23 ±0.06 | 36k |
| Act 4: The Heart | -7.17 ±0.13 | -1.23 ±0.08 | 111k |

</details>

## Where it comes from

Of the 2.5M times a run got one: fight drops 82%, bought in shops 15%, events 2%, Neow <1%, Cauldron <1%.
