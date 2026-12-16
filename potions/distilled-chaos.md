# Distilled Chaos

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/distilled-chaos.html)** · hover for exact numbers, sortable tables

**Tier A** uncommon potion, ranked 2 of 33. Getting it as a fight drop instead of another potion is worth +0.48 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.75), least in Act 3 (+0.28).
- **In shops:** the AI buys it 16% of the times it can pay (78 gold on average).
- **Drunk most readily at:** The Heart (44% of fights it was carried into).
- **Worth less if you already have:** [Velvet Choker](../relics/velvet-choker.md), [Distilled Chaos](distilled-chaos.md).

## Rating

![Rating](charts/distilled-chaos-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | A | +0.48 ±0.03 | 97% | 1.7M |
| Fight drop | Act 1 | A | +0.75 ±0.06 | 100% | 594k |
| Fight drop | Act 2 | A | +0.40 ±0.05 | 98% | 541k |
| Fight drop | Act 3 | B | +0.28 ±0.04 | 92% | 508k |
| Shop | All acts | – | +0.04 ±0.03 | 16% | 2.0M |
| Shop | Act 1 | – | +0.09 ±0.07 | 6% | 458k |
| Shop | Act 2 | – | (+0.02 ±0.05) | 9% | 604k |
| Shop | Act 3 | – | (-0.01 ±0.04) | 6% | 540k |
| Shop | Act 4 | – | +0.07 ±0.04 | 49% | 395k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/distilled-chaos-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.54 ±0.04 | 97% | 1.0M |
| Elite | +0.42 ±0.05 | 96% | 474k |
| Boss | +0.30 ±0.10 | 99% | 137k |
| Event fight | +0.34 ±0.14 | 95% | 50k |

</details>

![When it is worth most](charts/distilled-chaos-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.56 ±0.04 | 100% | 1.2M |
| All full | +0.29 ±0.05 | 89% | 504k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/distilled-chaos-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 6% | 431k |
| Act 2 | 10% | 577k |
| Act 3 | 6% | 528k |
| Act 4 | 51% | 379k |

</details>

![When the AI buys it](charts/distilled-chaos-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 19% | 11k |
| 75-149 | 11% | 359k |
| 150-224 | 15% | 490k |
| 225-299 | 17% | 452k |
| 300 or more | 20% | 602k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/distilled-chaos-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 9% | 4.7M |
| Elite fights | 29% | 2.2M |
| Act 1 boss | 25% | 289k |
| Act 2 boss | 21% | 294k |
| Act 3 bosses | 10% | 977k |
| Shield and Spear | 21% | 610k |
| The Heart | 44% | 523k |

</details>

- **Turn:** 1: 28%, 2-3: 51%, 4-6: 16%, 7 or later: 4% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 2%, 30-60% 10%, 60% or more 88%.
- **Most often in:** The Heart (14%), Slavers (9%), Shield and Spear (8%), Gremlin Nob (7%), Book of Stabbing (5%).
- **Thrown away instead:** 4% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**14 fights stand out** as places the AI turns to it; in 11 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 44% | 9% | +34 ±1 | 523k | +1.02 ±0.06 | -0.214 ±0.028 | Mixed |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 65% | 32% | +33 ±1 | 240k | +4.75 ±0.07 | +0.152 ±0.028 | Yes |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 55% | 28% | +28 ±2 | 2,644 | +2.76 ±0.69 | +0.482 ±0.394 | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 30% | 5% | +25 ±1 | 113k | +1.62 ±0.08 | +0.066 ±0.022 | Yes |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 50% | 27% | +22 ±2 | 3,373 | +3.34 ±0.60 | (+0.162 ±0.218) | Yes |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 43% | 26% | +18 ±1 | 41k | +2.08 ±0.15 | +0.078 ±0.048 | Yes |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 56% | 39% | +17 ±1 | 194k | +4.76 ±0.08 | +0.118 ±0.024 | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 21% | 6% | +15 ±1 | 340k | +1.20 ±0.04 | +0.088 ±0.016 | Yes |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 25% | 13% | +12 ±1 | 118k | +1.08 ±0.06 | (+0.005 ±0.005) | Yes |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 14% | 3% | +11 ±1 | 39k | -0.56 ±0.14 | +0.093 ±0.047 | Mixed |
| [Shield and Spear](../enemies/shield-and-spear.md) (Act 4 elite) | 21% | 11% | +10 ±1 | 610k | +1.18 ±0.03 | +0.031 ±0.007 | Yes |
| [The Collector](../enemies/the-collector.md) (Act 2 boss) | 28% | 18% | +10 ±1 | 105k | +0.93 ±0.12 | +0.093 ±0.063 | Yes |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 12% | 3% | +9 ±1 | 56k | -0.26 ±0.10 | +0.084 ±0.030 | Mixed |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) (Act 2 hallway) | 19% | 13% | +6 ±1 | 103k | +0.37 ±0.07 | +0.073 ±0.023 | Yes |

- **Drunk there / Expected:** of the fights entered with it in a slot, the share in which it was drunk, against its share in the other fights of that act and type at the same HP going in. Difference is in percentage points.
- **HP saved** (points of max HP, healing counted) and **deaths avoided:** runs holding it in that fight against runs holding other potions, at the same HP, floor, deck size and number of potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero.
- **Beats other potions there?** Yes = better on HP or deaths and worse on neither; Mixed = better on one and worse on the other; No, worse = the AI reaches for it, yet another potion would have served better. Not shown = neither number can be told from zero. This is not a test against an empty slot.
- **The Heart** is set against the Act 3 bosses. It is the last fight, so there is nothing left to save a potion for.
- **Shield and Spear** is set against the Act 3 elites.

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

![Worse with](charts/distilled-chaos-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Velvet Choker](../relics/velvet-choker.md) | relic | -0.10 ±0.26 | +0.74 | -0.83 ±0.27 | +0.49 ±0.03 | 31k |
| [Distilled Chaos](distilled-chaos.md) | potion | +0.09 ±0.11 | +0.38 | -0.29 ±0.11 | +0.50 ±0.03 | 91k |

</details>

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

![Cards, while it sits in a slot](charts/distilled-chaos-cards-once-held.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|
| [Battle Trance](../cards/battle-trance.md) | +0.41 ±0.07 | +0.62 | -0.21 ±0.07 | +0.84 ±0.02 | 220k |
| [Shockwave](../cards/shockwave.md) | +0.47 ±0.07 | +0.63 | -0.16 ±0.07 | +0.86 ±0.02 | 233k |
| [Shrug It Off](../cards/shrug-it-off.md) | -0.13 ±0.05 | +0.01 | -0.14 ±0.05 | +0.01 ±0.01 | 605k |
| [Pommel Strike](../cards/pommel-strike.md) | +0.05 ±0.05 | +0.17 | -0.12 ±0.05 | +0.23 ±0.01 | 554k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/distilled-chaos-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | (-0.14 ±0.21) | (-0.02 ±0.19) | 22k |
| Act 1: The Guardian | +0.65 ±0.19 | (+0.04 ±0.15) | 20k |
| Act 1: Hexaghost | +1.03 ±0.18 | (+0.10 ±0.20) | 30k |
| Act 2: Bronze Automaton | -1.64 ±0.24 | -1.00 ±0.21 | 20k |
| Act 2: The Champ | -1.34 ±0.26 | -0.36 ±0.21 | 14k |
| Act 2: The Collector | (+0.05 ±0.22) | -0.67 ±0.18 | 29k |
| Act 3: Awakened One | (+0.05 ±0.16) | -0.12 ±0.10 | 39k |
| Act 3: Time Eater | -0.53 ±0.20 | -0.53 ±0.16 | 23k |
| Act 3: Donu and Deca | -0.19 ±0.12 | +0.10 ±0.09 | 32k |
| Act 4: Shield and Spear | +0.19 ±0.08 | +0.05 ±0.03 | 128k |
| Act 4: The Heart | -2.20 ±0.09 | -0.79 ±0.05 | 229k |

</details>

## Where it comes from

Of the 2.0M times a run got one: fight drops 81%, bought in shops 15%, events 3%, Neow <1%, Cauldron <1%.
