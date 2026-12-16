# Liquid Memories

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/liquid-memories.html)** · hover for exact numbers, sortable tables

**Tier B** uncommon potion, ranked 6 of 33. Getting it as a fight drop instead of another potion is worth +0.24 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.38), least in Act 2 (+0.15).
- **In shops:** the AI buys it 10% of the times it can pay (78 gold on average).
- **Drunk most readily at:** The Heart (60% of fights it was carried into).

## Rating

![Rating](charts/liquid-memories-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | B | +0.24 ±0.03 | 96% | 1.7M |
| Fight drop | Act 1 | B | +0.38 ±0.06 | 99% | 597k |
| Fight drop | Act 2 | B | +0.15 ±0.05 | 98% | 543k |
| Fight drop | Act 3 | B | +0.18 ±0.04 | 92% | 506k |
| Shop | All acts | – | -0.03 ±0.03 | 9% | 2.0M |
| Shop | Act 1 | – | (-0.04 ±0.07) | 2% | 458k |
| Shop | Act 2 | – | -0.11 ±0.05 | 4% | 604k |
| Shop | Act 3 | – | (0.00 ±0.04) | 4% | 540k |
| Shop | Act 4 | – | +0.05 ±0.04 | 35% | 394k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/liquid-memories-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.23 ±0.04 | 97% | 1.0M |
| Elite | +0.27 ±0.05 | 95% | 473k |
| Boss | +0.20 ±0.10 | 99% | 137k |
| Event fight | +0.19 ±0.14 | 95% | 49k |

</details>

![When it is worth most](charts/liquid-memories-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.29 ±0.04 | 100% | 1.2M |
| All full | +0.10 ±0.05 | 88% | 504k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/liquid-memories-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 2% | 431k |
| Act 2 | 4% | 577k |
| Act 3 | 4% | 528k |
| Act 4 | 36% | 379k |

</details>

![When the AI buys it](charts/liquid-memories-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 13% | 11k |
| 75-149 | 6% | 360k |
| 150-224 | 9% | 490k |
| 225-299 | 10% | 452k |
| 300 or more | 12% | 601k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/liquid-memories-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 9% | 4.5M |
| Elite fights | 27% | 2.1M |
| Act 1 boss | 27% | 269k |
| Act 2 boss | 25% | 304k |
| Act 3 bosses | 10% | 899k |
| Shield and Spear | 19% | 517k |
| The Heart | 60% | 461k |

</details>

- **Turn:** 1: 13%, 2-3: 66%, 4-6: 18%, 7 or later: 4% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 2%, 30-60% 10%, 60% or more 87%.
- **Most often in:** The Heart (18%), Slavers (7%), Gremlin Nob (6%), Shield and Spear (6%), Reptomancer (4%).
- **Thrown away instead:** 7% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**12 fights stand out** as places the AI turns to it; in 9 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 60% | 10% | +50 ±1 | 461k | +1.63 ±0.06 | -0.116 ±0.030 | Mixed |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 58% | 33% | +25 ±2 | 2,311 | +0.75 ±0.74 | (+0.101 ±0.416) | Yes |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 53% | 32% | +21 ±2 | 3,172 | +3.72 ±0.61 | (+0.112 ±0.216) | Yes |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 48% | 27% | +21 ±1 | 218k | +0.58 ±0.07 | +0.045 ±0.028 | Yes |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 57% | 38% | +19 ±1 | 177k | +3.97 ±0.09 | +0.092 ±0.024 | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 26% | 9% | +17 ±1 | 105k | +0.62 ±0.08 | +0.036 ±0.023 | Yes |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 39% | 23% | +16 ±1 | 38k | +0.55 ±0.16 | (+0.019 ±0.048) | Yes |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 18% | 5% | +13 ±1 | 38k | -0.35 ±0.14 | +0.065 ±0.047 | Mixed |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 21% | 8% | +13 ±1 | 323k | +0.69 ±0.04 | +0.059 ±0.016 | Yes |
| [The Collector](../enemies/the-collector.md) (Act 2 boss) | 30% | 22% | +8 ±1 | 108k | +0.60 ±0.12 | (+0.003 ±0.061) | Yes |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 13% | 5% | +8 ±1 | 54k | -0.66 ±0.11 | (-0.011 ±0.029) | No, worse |
| [Shield and Spear](../enemies/shield-and-spear.md) (Act 4 elite) | 19% | 11% | +7 ±1 | 517k | +0.59 ±0.03 | +0.016 ±0.008 | Yes |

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

No card, relic or potion passes the bar.

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

![Cards, while it sits in a slot](charts/liquid-memories-cards-once-held.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|
| [Battle Trance](../cards/battle-trance.md) | +0.49 ±0.08 | +0.66 | -0.16 ±0.08 | +0.84 ±0.02 | 209k |
| [Pommel Strike](../cards/pommel-strike.md) | +0.07 ±0.05 | +0.18 | -0.11 ±0.05 | +0.23 ±0.01 | 523k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/liquid-memories-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +1.92 ±0.20 | +0.27 ±0.18 | 23k |
| Act 1: The Guardian | +0.74 ±0.20 | (-0.06 ±0.16) | 19k |
| Act 1: Hexaghost | -0.72 ±0.18 | -0.31 ±0.19 | 30k |
| Act 2: Bronze Automaton | -1.76 ±0.22 | -0.66 ±0.18 | 25k |
| Act 2: The Champ | -0.77 ±0.23 | -0.49 ±0.19 | 17k |
| Act 2: The Collector | -0.59 ±0.21 | -0.68 ±0.17 | 32k |
| Act 3: Awakened One | +0.17 ±0.16 | -0.16 ±0.10 | 37k |
| Act 3: Time Eater | -0.25 ±0.19 | -0.47 ±0.14 | 26k |
| Act 3: Donu and Deca | (-0.05 ±0.12) | (-0.05 ±0.09) | 30k |
| Act 4: Shield and Spear | -1.25 ±0.09 | (0.00 ±0.03) | 97k |
| Act 4: The Heart | +0.28 ±0.08 | -0.11 ±0.05 | 278k |

</details>

## Where it comes from

Of the 1.9M times a run got one: fight drops 86%, bought in shops 10%, events 3%, Neow <1%, Cauldron <1%.
