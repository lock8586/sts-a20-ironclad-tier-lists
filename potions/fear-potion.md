# Fear Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/fear-potion.html)** · hover for exact numbers, sortable tables

**Tier D** common potion, ranked 27 of 33. Getting it as a fight drop instead of another potion is worth -0.18 Heart wins per 100 runs.

- **Timing:** hurts least when dropped in Act 3 (-0.10), most in Act 1 (-0.22).
- **In shops:** the AI buys it 2% of the times it can pay (52 gold on average).
- **Drunk most readily at:** The Heart (73% of fights it was carried into).

## Rating

![Rating](charts/fear-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | D | -0.18 ±0.03 | 75% | 2.3M |
| Fight drop | Act 1 | C | -0.22 ±0.05 | 89% | 820k |
| Fight drop | Act 2 | D | -0.21 ±0.04 | 77% | 746k |
| Fight drop | Act 3 | C | -0.10 ±0.04 | 58% | 698k |
| Shop | All acts | – | -0.05 ±0.02 | 2% | 2.7M |
| Shop | Act 1 | – | -0.22 ±0.06 | 2% | 624k |
| Shop | Act 2 | – | (+0.02 ±0.05) | 1% | 826k |
| Shop | Act 3 | – | (0.00 ±0.04) | <1% | 736k |
| Shop | Act 4 | – | -0.04 ±0.03 | 4% | 538k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/fear-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | -0.20 ±0.03 | 73% | 1.4M |
| Elite | -0.17 ±0.04 | 76% | 653k |
| Boss | -0.15 ±0.09 | 81% | 188k |
| Event fight | (-0.04 ±0.12) | 74% | 68k |

</details>

![When it is worth most](charts/fear-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | -0.20 ±0.03 | 100% | 1.6M |
| All full | -0.13 ±0.04 | 15% | 694k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/fear-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 3% | 605k |
| Act 2 | 1% | 809k |
| Act 3 | <1% | 728k |
| Act 4 | 5% | 527k |

</details>

![When the AI buys it](charts/fear-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 3% | 54k |
| 75-149 | 2% | 507k |
| 150-224 | 2% | 669k |
| 225-299 | 2% | 619k |
| 300 or more | 2% | 820k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/fear-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 14% | 3.1M |
| Elite fights | 40% | 1.3M |
| Act 1 boss | 49% | 236k |
| Act 2 boss | 30% | 210k |
| Act 3 bosses | 13% | 316k |
| Shield and Spear | 16% | 104k |
| The Heart | 73% | 121k |

</details>

- **Turn:** 1: 54%, 2-3: 29%, 4-6: 12%, 7 or later: 4% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 2%, 30-60% 11%, 60% or more 87%.
- **Most often in:** Gremlin Nob (13%), Lagavulin (8%), The Heart (7%), Slavers (6%), Book of Stabbing (4%).
- **Thrown away instead:** 30% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**14 fights stand out** as places the AI turns to it; in 2 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 73% | 13% | +60 ±1 | 121k | -2.33 ±0.11 | -0.322 ±0.064 | No, worse |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 84% | 36% | +48 ±1 | 191k | +4.02 ±0.08 | +0.080 ±0.022 | Yes |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 79% | 37% | +42 ±2 | 3,268 | +3.69 ±0.61 | (+0.092 ±0.197) | Yes |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 81% | 39% | +42 ±2 | 2,365 | (-0.17 ±0.73) | (-0.151 ±0.403) | Not shown |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 44% | 18% | +26 ±1 | 49k | -0.51 ±0.11 | (-0.004 ±0.034) | No, worse |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 59% | 35% | +25 ±1 | 137k | -1.31 ±0.09 | -0.050 ±0.033 | No, worse |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 29% | 9% | +20 ±1 | 41k | -0.97 ±0.13 | (-0.020 ±0.044) | No, worse |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 26% | 8% | +17 ±1 | 58k | -0.12 ±0.10 | -0.049 ±0.027 | No, worse |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 56% | 39% | +17 ±1 | 27k | -1.20 ±0.19 | (-0.049 ±0.058) | No, worse |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 28% | 12% | +16 ±1 | 128k | -1.00 ±0.07 | -0.142 ±0.027 | No, worse |
| [Transient](../enemies/transient.md) (Act 3 hallway) | 23% | 12% | +11 ±1 | 82k | (+0.01 ±0.05) | (-0.012 ±0.013) | Not shown |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 26% | 15% | +11 ±1 | 78k | -0.61 ±0.07 | -0.011 ±0.006 | No, worse |
| [Bronze Automaton](../enemies/bronze-automaton.md) (Act 2 boss) | 36% | 27% | +9 ±1 | 71k | -0.69 ±0.13 | -0.223 ±0.065 | No, worse |
| [Awakened One](../enemies/awakened-one.md) (Act 3 boss) | 16% | 11% | +6 ±1 | 107k | -0.37 ±0.07 | -0.058 ±0.028 | No, worse |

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

![Against the bosses](charts/fear-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +1.10 ±0.16 | +0.45 ±0.13 | 41k |
| Act 1: The Guardian | -0.39 ±0.14 | +0.17 ±0.11 | 37k |
| Act 1: Hexaghost | -3.70 ±0.16 | +0.39 ±0.17 | 39k |
| Act 2: Bronze Automaton | -1.94 ±0.22 | -0.47 ±0.17 | 26k |
| Act 2: The Champ | -3.03 ±0.26 | -0.70 ±0.21 | 14k |
| Act 2: The Collector | -2.46 ±0.23 | -0.88 ±0.19 | 25k |
| Act 3: Awakened One | -1.77 ±0.23 | -0.28 ±0.16 | 18k |
| Act 3: Time Eater | -3.24 ±0.29 | -0.40 ±0.25 | 11k |
| Act 3: Donu and Deca | -0.44 ±0.19 | -0.43 ±0.14 | 12k |
| Act 4: Shield and Spear | -3.35 ±0.23 | -0.16 ±0.09 | 17k |
| Act 4: The Heart | -5.06 ±0.14 | -0.19 ±0.09 | 91k |

</details>

## Where it comes from

Of the 1.9M times a run got one: fight drops 95%, bought in shops 3%, events 2%, Neow <1%, Cauldron <1%.
