# Cultist Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/cultist-potion.html)** · hover for exact numbers, sortable tables

**Tier C** rare potion, ranked 17 of 33. Getting it as a fight drop instead of another potion is worth +0.06 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.26), least in Act 3 (-0.07).
- **In shops:** the AI buys it <1% of the times it can pay (104 gold on average).
- **Drunk most readily at:** The Heart (98% of fights it was carried into).

## Rating

![Rating](charts/cultist-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | C | +0.06 ±0.04 | 80% | 875k |
| Fight drop | Act 1 | B | +0.26 ±0.08 | 95% | 307k |
| Fight drop | Act 2 | C | (-0.02 ±0.07) | 84% | 278k |
| Fight drop | Act 3 | C | -0.07 ±0.06 | 61% | 261k |
| Shop | All acts | – | (-0.01 ±0.04) | <1% | 1.0M |
| Shop | Act 1 | – | +0.15 ±0.10 | 1% | 239k |
| Shop | Act 2 | – | (-0.06 ±0.07) | <1% | 315k |
| Shop | Act 3 | – | (-0.04 ±0.06) | 0% | 282k |
| Shop | Act 4 | – | -0.08 ±0.05 | <1% | 206k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/cultist-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.07 ±0.05 | 80% | 536k |
| Elite | +0.10 ±0.07 | 80% | 243k |
| Boss | -0.18 ±0.14 | 86% | 70k |
| Event fight | (+0.07 ±0.19) | 77% | 25k |

</details>

![When it is worth most](charts/cultist-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.08 ±0.05 | 100% | 615k |
| All full | (+0.01 ±0.07) | 33% | 259k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/cultist-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 2% | 213k |
| Act 2 | <1% | 289k |
| Act 3 | <1% | 270k |
| Act 4 | <1% | 192k |

</details>

![When the AI buys it](charts/cultist-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | <1% | 3,531 |
| 75-149 | <1% | 156k |
| 150-224 | <1% | 255k |
| 225-299 | <1% | 235k |
| 300 or more | <1% | 315k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/cultist-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 5% | 1.6M |
| Elite fights | 26% | 723k |
| Act 1 boss | 66% | 182k |
| Act 2 boss | 82% | 153k |
| Act 3 bosses | 18% | 146k |
| Shield and Spear | 8% | 42k |
| The Heart | 98% | 53k |

</details>

- **Turn:** 1: 95%, 2-3: 4%, 4-6: <1%, 7 or later: <1% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 1%, 30-60% 11%, 60% or more 88%.
- **Most often in:** Hexaghost (9%), The Heart (9%), Lagavulin (8%), The Collector (8%), Bronze Automaton (8%).
- **Thrown away instead:** 24% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**14 fights stand out** as places the AI turns to it; in 4 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 98% | 18% | +80 ±1 | 53k | -1.34 ±0.17 | -0.129 ±0.098 | No, worse |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 63% | 11% | +52 ±2 | 1,525 | (-0.74 ±0.90) | +0.627 ±0.500 | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 36% | 15% | +21 ±1 | 18k | -1.11 ±0.19 | -0.100 ±0.054 | No, worse |
| [Lagavulin](../enemies/lagavulin.md) (Act 1 elite) | 42% | 22% | +20 ±1 | 113k | +0.34 ±0.09 | +0.024 ±0.018 | Yes |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 34% | 16% | +18 ±1 | 15k | -2.67 ±0.24 | -0.091 ±0.073 | No, worse |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 31% | 14% | +17 ±1 | 52k | -1.05 ±0.11 | -0.134 ±0.041 | No, worse |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 30% | 15% | +15 ±2 | 1,956 | -4.14 ±0.78 | -0.272 ±0.251 | No, worse |
| [Hexaghost](../enemies/hexaghost.md) (Act 1 boss) | 73% | 63% | +11 ±1 | 75k | +3.82 ±0.13 | +0.869 ±0.084 | Yes |
| [Awakened One](../enemies/awakened-one.md) (Act 3 boss) | 24% | 14% | +9 ±1 | 50k | -0.49 ±0.10 | (-0.014 ±0.041) | No, worse |
| [3 Cultists](../enemies/3-cultists.md) (Act 2 hallway) | 14% | 5% | +9 ±1 | 47k | -0.51 ±0.10 | (+0.013 ±0.024) | No, worse |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 35% | 26% | +9 ±1 | 108k | -4.82 ±0.11 | -0.102 ±0.028 | No, worse |
| [Bronze Automaton](../enemies/bronze-automaton.md) (Act 2 boss) | 87% | 79% | +7 ±1 | 52k | +0.95 ±0.15 | +0.240 ±0.078 | Yes |
| [Spire Growth](../enemies/spire-growth.md) (Act 3 hallway) | 12% | 6% | +6 ±1 | 33k | -0.12 ±0.07 | (-0.011 ±0.013) | No, worse |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 5% | 0% | +5 ±1 | 25k | -2.66 ±0.17 | -0.223 ±0.055 | No, worse |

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

No card, relic or potion passes the bar.

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

No card passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/cultist-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +3.07 ±0.16 | +0.95 ±0.12 | 38k |
| Act 1: The Guardian | +0.64 ±0.16 | +0.55 ±0.13 | 28k |
| Act 1: Hexaghost | +3.07 ±0.13 | +1.53 ±0.12 | 56k |
| Act 2: Bronze Automaton | +2.57 ±0.16 | +1.07 ±0.12 | 45k |
| Act 2: The Champ | +2.85 ±0.16 | +1.06 ±0.12 | 36k |
| Act 2: The Collector | +2.29 ±0.17 | +1.21 ±0.13 | 45k |
| Act 3: Awakened One | +0.63 ±0.28 | +0.34 ±0.19 | 12k |
| Act 3: Time Eater | (-0.15 ±0.30) | +0.45 ±0.24 | 9,974 |
| Act 3: Donu and Deca | +0.38 ±0.34 | (-0.04 ±0.31) | 3,975 |
| Act 4: Shield and Spear | -2.64 ±0.51 | -0.81 ±0.21 | 3,381 |
| Act 4: The Heart | -1.98 ±0.18 | +0.47 ±0.12 | 53k |

</details>

## Where it comes from

Of the 771k times a run got one: fight drops 91%, bought in shops <1%, events 5%, Neow 2%, Cauldron <1%.
