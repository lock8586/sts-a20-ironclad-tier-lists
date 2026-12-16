# Heart of Iron

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/heart-of-iron.html)** · hover for exact numbers, sortable tables

**Tier A** rare potion, ranked 4 of 33. Getting it as a fight drop instead of another potion is worth +0.33 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.70), least in Act 3 (+0.10).
- **In shops:** the AI buys it 3% of the times it can pay (104 gold on average).
- **Drunk most readily at:** The Heart (92% of fights it was carried into).
- **Worth less if you already have:** [Battle Trance](../cards/battle-trance.md).

## Rating

![Rating](charts/heart-of-iron-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | A | +0.33 ±0.04 | 90% | 875k |
| Fight drop | Act 1 | A | +0.70 ±0.08 | 99% | 306k |
| Fight drop | Act 2 | B | +0.18 ±0.07 | 93% | 279k |
| Fight drop | Act 3 | B | +0.10 ±0.06 | 78% | 261k |
| Shop | All acts | – | (-0.01 ±0.04) | 3% | 1.0M |
| Shop | Act 1 | – | (+0.05 ±0.10) | 1% | 239k |
| Shop | Act 2 | – | (-0.05 ±0.07) | <1% | 315k |
| Shop | Act 3 | – | (0.00 ±0.06) | <1% | 282k |
| Shop | Act 4 | – | (-0.03 ±0.05) | 11% | 206k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/heart-of-iron-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.37 ±0.05 | 90% | 536k |
| Elite | +0.32 ±0.07 | 90% | 244k |
| Boss | +0.15 ±0.14 | 95% | 70k |
| Event fight | (+0.08 ±0.19) | 86% | 25k |

</details>

![When it is worth most](charts/heart-of-iron-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.41 ±0.05 | 100% | 615k |
| All full | +0.15 ±0.07 | 68% | 260k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/heart-of-iron-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 1% | 213k |
| Act 2 | <1% | 289k |
| Act 3 | <1% | 270k |
| Act 4 | 11% | 192k |

</details>

![When the AI buys it](charts/heart-of-iron-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 4% | 3,593 |
| 75-149 | 2% | 156k |
| 150-224 | 2% | 255k |
| 225-299 | 3% | 236k |
| 300 or more | 4% | 313k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/heart-of-iron-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 11% | 2.0M |
| Elite fights | 32% | 924k |
| Act 1 boss | 38% | 149k |
| Act 2 boss | 44% | 134k |
| Act 3 bosses | 14% | 349k |
| Shield and Spear | 13% | 163k |
| The Heart | 92% | 161k |

</details>

- **Turn:** 1: 74%, 2-3: 22%, 4-6: 4%, 7 or later: <1% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 1%, 30-60% 7%, 60% or more 92%.
- **Most often in:** The Heart (18%), 3 Sentries (6%), Slavers (6%), Lagavulin (5%), Gremlin Nob (5%).
- **Thrown away instead:** 5% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**15 fights stand out** as places the AI turns to it; in 13 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 92% | 14% | +78 ±1 | 161k | +0.81 ±0.10 | (-0.036 ±0.051) | Yes |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 68% | 35% | +33 ±3 | 1,467 | +3.19 ±0.91 | (+0.080 ±0.518) | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 36% | 10% | +26 ±1 | 40k | +0.68 ±0.13 | (+0.017 ±0.035) | Yes |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 56% | 34% | +22 ±1 | 95k | +1.55 ±0.11 | +0.077 ±0.040 | Yes |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 45% | 25% | +20 ±1 | 17k | +0.64 ±0.23 | +0.082 ±0.069 | Yes |
| [Shell Parasite](../enemies/shell-parasite.md) (Act 2 hallway) | 33% | 16% | +18 ±1 | 52k | +2.29 ±0.09 | (+0.006 ±0.007) | Yes |
| [Hexaghost](../enemies/hexaghost.md) (Act 1 boss) | 49% | 31% | +18 ±1 | 61k | +3.14 ±0.15 | +0.680 ±0.092 | Yes |
| [3 Sentries (event fight)](../enemies/3-sentries-event.md) (Act 1 event fight) | 53% | 36% | +17 ±2 | 1,871 | +4.99 ±0.64 | (+0.143 ±0.203) | Yes |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 19% | 3% | +16 ±1 | 20k | (+0.04 ±0.19) | +0.148 ±0.064 | Yes |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) (Act 2 hallway) | 31% | 16% | +14 ±1 | 45k | +1.45 ±0.11 | +0.088 ±0.030 | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 21% | 9% | +12 ±1 | 121k | -0.14 ±0.07 | (+0.003 ±0.025) | No, worse |
| [3 Sentries](../enemies/3-sentries.md) (Act 1 elite) | 54% | 42% | +12 ±1 | 100k | +6.59 ±0.09 | +0.145 ±0.024 | Yes |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 14% | 3% | +11 ±1 | 29k | (+0.01 ±0.14) | +0.095 ±0.040 | Yes |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 25% | 16% | +9 ±1 | 51k | +0.35 ±0.08 | (+0.003 ±0.007) | Yes |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) (Act 3 hallway) | 12% | 6% | +6 ±1 | 71k | -0.09 ±0.05 | (-0.005 ±0.008) | No, worse |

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

![Worse with](charts/heart-of-iron-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Battle Trance](../cards/battle-trance.md) | card | +0.10 ±0.06 | +0.24 | -0.14 ±0.06 | +0.47 ±0.05 | 299k |

</details>

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

No card passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/heart-of-iron-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | -3.76 ±0.28 | +0.28 ±0.25 | 12k |
| Act 1: The Guardian | +3.65 ±0.22 | +0.91 ±0.18 | 15k |
| Act 1: Hexaghost | +4.04 ±0.17 | +1.35 ±0.18 | 30k |
| Act 2: Bronze Automaton | +0.91 ±0.24 | +0.56 ±0.19 | 21k |
| Act 2: The Champ | +1.03 ±0.23 | +0.28 ±0.18 | 17k |
| Act 2: The Collector | +0.58 ±0.25 | +0.86 ±0.20 | 22k |
| Act 3: Awakened One | +1.86 ±0.21 | +0.39 ±0.14 | 20k |
| Act 3: Time Eater | +0.92 ±0.25 | +0.37 ±0.19 | 14k |
| Act 3: Donu and Deca | +1.10 ±0.17 | +0.39 ±0.13 | 14k |
| Act 4: Shield and Spear | -4.44 ±0.20 | -0.23 ±0.08 | 21k |
| Act 4: The Heart | +2.14 ±0.11 | +0.52 ±0.07 | 149k |

</details>

## Where it comes from

Of the 883k times a run got one: fight drops 90%, bought in shops 3%, events 6%, Neow <1%, Cauldron <1%.
