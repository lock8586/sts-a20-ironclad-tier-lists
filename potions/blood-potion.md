# Blood Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/blood-potion.html)** · hover for exact numbers, sortable tables

**Tier B** common potion, ranked 11 of 33. Getting it as a fight drop instead of another potion is worth +0.13 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.16), least in Act 3 (+0.10).
- **In shops:** the AI buys it 22% of the times it can pay (52 gold on average).
- **Drunk most readily at:** The Heart (80% of fights it was carried into).

## Rating

![Rating](charts/blood-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | B | +0.13 ±0.03 | 91% | 2.3M |
| Fight drop | Act 1 | B | +0.16 ±0.05 | 99% | 819k |
| Fight drop | Act 2 | B | +0.13 ±0.04 | 92% | 747k |
| Fight drop | Act 3 | B | +0.10 ±0.04 | 83% | 698k |
| Shop | All acts | – | +0.04 ±0.02 | 22% | 2.7M |
| Shop | Act 1 | – | (-0.04 ±0.06) | 19% | 624k |
| Shop | Act 2 | – | +0.09 ±0.05 | 14% | 823k |
| Shop | Act 3 | – | (+0.02 ±0.04) | 7% | 735k |
| Shop | Act 4 | – | +0.09 ±0.03 | 55% | 538k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/blood-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.15 ±0.03 | 91% | 1.4M |
| Elite | +0.13 ±0.04 | 91% | 654k |
| Boss | (0.00 ±0.09) | 96% | 189k |
| Event fight | (+0.10 ±0.12) | 88% | 68k |

</details>

![When it is worth most](charts/blood-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.17 ±0.03 | 100% | 1.6M |
| All full | +0.04 ±0.04 | 70% | 695k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/blood-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 19% | 605k |
| Act 2 | 14% | 806k |
| Act 3 | 7% | 728k |
| Act 4 | 56% | 527k |

</details>

![When the AI buys it](charts/blood-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 22% | 54k |
| 75-149 | 19% | 505k |
| 150-224 | 21% | 669k |
| 225-299 | 22% | 617k |
| 300 or more | 24% | 821k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/blood-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 24% | 2.0M |
| Elite fights | 41% | 957k |
| Act 1 boss | 60% | 75k |
| Act 2 boss | 48% | 88k |
| Act 3 bosses | 16% | 507k |
| Shield and Spear | 30% | 426k |
| The Heart | 80% | 343k |

</details>

- **Turn:** 1: 11%, 2-3: 45%, 4-6: 36%, 7 or later: 8% (of the times it was drunk in a fight).
- **Outside fights:** 47% of the times it was drunk.
- **HP when drunk:** under 30% HP 2%, 30-60% 17%, 60% or more 81%.
- **Most often in:** The Heart (19%), Shield and Spear (9%), 3 Sentries (5%), Lagavulin (5%), Gremlin Nob (4%).
- **Thrown away instead:** <1% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**14 fights stand out** as places the AI turns to it; in 11 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 80% | 16% | +64 ±1 | 343k | +3.96 ±0.07 | -0.300 ±0.033 | Mixed |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 54% | 29% | +25 ±1 | 17k | +5.31 ±0.22 | (-0.005 ±0.043) | Yes |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 53% | 28% | +25 ±1 | 24k | +6.29 ±0.16 | (+0.012 ±0.016) | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 35% | 10% | +25 ±1 | 46k | +1.20 ±0.12 | (-0.017 ±0.031) | Yes |
| [Lots of Slimes](../enemies/lots-of-slimes.md) (Act 1 hallway) | 50% | 29% | +21 ±1 | 14k | +6.41 ±0.16 | (+0.004 ±0.011) | Yes |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 64% | 44% | +20 ±1 | 78k | +4.01 ±0.11 | -0.066 ±0.035 | Mixed |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 53% | 34% | +19 ±1 | 14k | +3.58 ±0.24 | (+0.008 ±0.054) | Yes |
| [Shell Parasite](../enemies/shell-parasite.md) (Act 2 hallway) | 54% | 36% | +17 ±1 | 44k | +6.05 ±0.09 | (+0.002 ±0.005) | Yes |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 54% | 36% | +17 ±1 | 44k | +5.89 ±0.09 | (+0.002 ±0.004) | Yes |
| [Large Slime](../enemies/large-slime.md) (Act 1 hallway) | 45% | 29% | +16 ±1 | 27k | +5.84 ±0.12 | (+0.003 ±0.007) | Yes |
| [Shield and Spear](../enemies/shield-and-spear.md) (Act 4 elite) | 30% | 16% | +15 ±1 | 426k | +1.30 ±0.04 | (-0.004 ±0.008) | Yes |
| [Hexaghost](../enemies/hexaghost.md) (Act 1 boss) | 68% | 55% | +13 ±1 | 35k | +6.24 ±0.21 | +0.315 ±0.106 | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 25% | 14% | +11 ±1 | 157k | +0.60 ±0.06 | -0.095 ±0.020 | Mixed |
| [Exordium Wildlife](../enemies/exordium-wildlife.md) (Act 1 hallway) | 40% | 29% | +11 ±1 | 24k | +4.97 ±0.13 | (+0.006 ±0.010) | Yes |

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

![Against the bosses](charts/blood-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +2.93 ±0.33 | +0.44 ±0.22 | 10k |
| Act 1: The Guardian | +4.37 ±0.26 | +0.51 ±0.15 | 12k |
| Act 1: Hexaghost | +6.87 ±0.20 | +1.37 ±0.19 | 25k |
| Act 2: Bronze Automaton | +4.29 ±0.28 | +0.48 ±0.21 | 15k |
| Act 2: The Champ | +4.71 ±0.28 | +0.36 ±0.21 | 11k |
| Act 2: The Collector | +4.38 ±0.28 | +0.60 ±0.21 | 17k |
| Act 3: Awakened One | +2.01 ±0.17 | +0.14 ±0.11 | 30k |
| Act 3: Time Eater | +2.73 ±0.17 | +0.31 ±0.12 | 28k |
| Act 3: Donu and Deca | +2.93 ±0.13 | +0.26 ±0.08 | 24k |
| Act 4: Shield and Spear | +2.89 ±0.08 | +0.05 ±0.03 | 129k |
| Act 4: The Heart | +4.52 ±0.08 | +0.11 ±0.05 | 278k |

</details>

## Where it comes from

Of the 2.8M times a run got one: fight drops 76%, bought in shops 21%, events 2%, Neow <1%, Cauldron <1%.
