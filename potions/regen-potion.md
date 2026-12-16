# Regen Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/regen-potion.html)** · hover for exact numbers, sortable tables

**Tier B** uncommon potion, ranked 15 of 33. Getting it as a fight drop instead of another potion is worth +0.09 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.18), least in Act 3 (+0.02).
- **In shops:** the AI buys it 7% of the times it can pay (78 gold on average).
- **Drunk most readily at:** The Heart (96% of fights it was carried into).

## Rating

![Rating](charts/regen-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | B | +0.09 ±0.03 | 88% | 1.7M |
| Fight drop | Act 1 | B | +0.18 ±0.06 | 98% | 596k |
| Fight drop | Act 2 | C | (+0.05 ±0.05) | 89% | 542k |
| Fight drop | Act 3 | C | (+0.02 ±0.04) | 76% | 506k |
| Shop | All acts | – | (-0.01 ±0.03) | 7% | 2.0M |
| Shop | Act 1 | – | +0.10 ±0.07 | 2% | 459k |
| Shop | Act 2 | – | -0.07 ±0.05 | 2% | 604k |
| Shop | Act 3 | – | (-0.02 ±0.04) | <1% | 541k |
| Shop | Act 4 | – | (-0.04 ±0.04) | 29% | 394k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/regen-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.09 ±0.04 | 88% | 1.0M |
| Elite | +0.08 ±0.05 | 87% | 474k |
| Boss | (+0.03 ±0.10) | 94% | 137k |
| Event fight | (+0.12 ±0.14) | 85% | 50k |

</details>

![When it is worth most](charts/regen-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.14 ±0.04 | 100% | 1.2M |
| All full | (-0.03 ±0.05) | 59% | 504k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/regen-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 2% | 431k |
| Act 2 | 2% | 576k |
| Act 3 | <1% | 528k |
| Act 4 | 30% | 379k |

</details>

![When the AI buys it](charts/regen-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 8% | 11k |
| 75-149 | 4% | 359k |
| 150-224 | 7% | 490k |
| 225-299 | 7% | 452k |
| 300 or more | 9% | 602k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/regen-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 41% | 1.8M |
| Elite fights | 53% | 813k |
| Act 1 boss | 71% | 116k |
| Act 2 boss | 54% | 108k |
| Act 3 bosses | 20% | 244k |
| Shield and Spear | 35% | 198k |
| The Heart | 96% | 160k |

</details>

- **Turn:** 1: 62%, 2-3: 30%, 4-6: 8%, 7 or later: <1% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP <1%, 30-60% 10%, 60% or more 89%.
- **Most often in:** The Heart (10%), 3 Sentries (6%), Lagavulin (5%), Shield and Spear (4%), Gremlin Nob (4%).
- **Thrown away instead:** 8% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**16 fights stand out** as places the AI turns to it; in 12 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 96% | 21% | +75 ±1 | 160k | +3.38 ±0.10 | -0.332 ±0.052 | Mixed |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 63% | 44% | +19 ±1 | 31k | +7.48 ±0.14 | +0.075 ±0.036 | Yes |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 71% | 52% | +18 ±1 | 72k | +4.35 ±0.12 | (-0.042 ±0.045) | Yes |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 88% | 71% | +18 ±3 | 1,156 | +6.04 ±1.05 | (-0.057 ±0.562) | Yes |
| [3 Sentries](../enemies/3-sentries.md) (Act 1 elite) | 84% | 68% | +17 ±1 | 103k | +8.90 ±0.09 | +0.055 ±0.022 | Yes |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 61% | 44% | +16 ±1 | 22k | +6.64 ±0.18 | (+0.032 ±0.059) | Yes |
| [Shell Parasite](../enemies/shell-parasite.md) (Act 2 hallway) | 66% | 50% | +16 ±1 | 41k | +5.99 ±0.10 | (+0.006 ±0.010) | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 47% | 32% | +15 ±1 | 33k | +0.92 ±0.14 | -0.092 ±0.039 | Mixed |
| [Lots of Slimes](../enemies/lots-of-slimes.md) (Act 1 hallway) | 60% | 45% | +14 ±1 | 20k | +8.10 ±0.14 | +0.025 ±0.025 | Yes |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 62% | 48% | +14 ±1 | 13k | +2.66 ±0.26 | (-0.064 ±0.078) | Yes |
| [3 Sentries (event fight)](../enemies/3-sentries-event.md) (Act 1 event fight) | 86% | 74% | +13 ±2 | 1,672 | +9.81 ±0.68 | (+0.038 ±0.195) | Yes |
| [Large Slime](../enemies/large-slime.md) (Act 1 hallway) | 57% | 45% | +12 ±1 | 36k | +7.94 ±0.10 | +0.020 ±0.018 | Yes |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 62% | 50% | +12 ±1 | 40k | +5.09 ±0.09 | (+0.003 ±0.009) | Yes |
| [Shield and Spear](../enemies/shield-and-spear.md) (Act 4 elite) | 35% | 24% | +12 ±1 | 198k | +0.79 ±0.05 | -0.013 ±0.012 | Mixed |
| [The Guardian](../enemies/the-guardian.md) (Act 1 boss) | 77% | 66% | +11 ±1 | 35k | +8.37 ±0.18 | (+0.034 ±0.068) | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 33% | 24% | +9 ±1 | 101k | +0.72 ±0.08 | -0.135 ±0.028 | Mixed |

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

No card passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/regen-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +6.45 ±0.21 | +0.74 ±0.18 | 23k |
| Act 1: The Guardian | +7.10 ±0.17 | +0.73 ±0.13 | 27k |
| Act 1: Hexaghost | +7.25 ±0.17 | +1.00 ±0.19 | 32k |
| Act 2: Bronze Automaton | +4.80 ±0.24 | +0.64 ±0.20 | 20k |
| Act 2: The Champ | +6.33 ±0.22 | +0.58 ±0.17 | 19k |
| Act 2: The Collector | +4.09 ±0.25 | +0.31 ±0.21 | 21k |
| Act 3: Awakened One | +2.01 ±0.23 | +0.28 ±0.16 | 18k |
| Act 3: Time Eater | +2.78 ±0.23 | +0.48 ±0.17 | 16k |
| Act 3: Donu and Deca | +2.43 ±0.17 | +0.36 ±0.12 | 16k |
| Act 4: Shield and Spear | +2.27 ±0.11 | +0.05 ±0.04 | 70k |
| Act 4: The Heart | +4.41 ±0.11 | +0.29 ±0.06 | 156k |

</details>

## Where it comes from

Of the 1.7M times a run got one: fight drops 88%, bought in shops 8%, events 3%, Neow <1%, Cauldron <1%.
