# Duplication Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/duplication-potion.html)** · hover for exact numbers, sortable tables

**Tier B** uncommon potion, ranked 14 of 33. Getting it as a fight drop instead of another potion is worth +0.10 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.24), least in Act 2 (+0.02).
- **In shops:** the AI buys it 5% of the times it can pay (78 gold on average).
- **Drunk most readily at:** The Heart (91% of fights it was carried into).

## Rating

![Rating](charts/duplication-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | B | +0.10 ±0.03 | 85% | 1.7M |
| Fight drop | Act 1 | B | +0.24 ±0.06 | 96% | 595k |
| Fight drop | Act 2 | C | (+0.02 ±0.05) | 87% | 543k |
| Fight drop | Act 3 | C | (+0.03 ±0.04) | 71% | 507k |
| Shop | All acts | – | -0.03 ±0.03 | 4% | 2.0M |
| Shop | Act 1 | – | (0.00 ±0.07) | <1% | 457k |
| Shop | Act 2 | – | -0.06 ±0.05 | 1% | 605k |
| Shop | Act 3 | – | (-0.04 ±0.04) | <1% | 540k |
| Shop | Act 4 | – | (-0.01 ±0.04) | 19% | 395k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/duplication-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.11 ±0.04 | 85% | 1.0M |
| Elite | +0.11 ±0.05 | 85% | 475k |
| Boss | (+0.06 ±0.10) | 92% | 136k |
| Event fight | (+0.03 ±0.14) | 82% | 49k |

</details>

![When it is worth most](charts/duplication-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.15 ±0.04 | 100% | 1.2M |
| All full | (-0.01 ±0.05) | 50% | 506k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/duplication-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | <1% | 430k |
| Act 2 | 1% | 577k |
| Act 3 | <1% | 528k |
| Act 4 | 19% | 380k |

</details>

![When the AI buys it](charts/duplication-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 5% | 11k |
| 75-149 | 3% | 360k |
| 150-224 | 4% | 489k |
| 225-299 | 5% | 452k |
| 300 or more | 6% | 602k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/duplication-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 14% | 2.8M |
| Elite fights | 39% | 1.3M |
| Act 1 boss | 35% | 222k |
| Act 2 boss | 43% | 180k |
| Act 3 bosses | 20% | 345k |
| Shield and Spear | 35% | 188k |
| The Heart | 91% | 161k |

</details>

- **Turn:** 1: 39%, 2-3: 41%, 4-6: 15%, 7 or later: 4% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP 2%, 30-60% 12%, 60% or more 86%.
- **Most often in:** The Heart (11%), Gremlin Nob (8%), Slavers (6%), Lagavulin (5%), 3 Sentries (5%).
- **Thrown away instead:** 16% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**14 fights stand out** as places the AI turns to it; in 8 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 91% | 20% | +71 ±1 | 161k | +2.29 ±0.10 | -0.132 ±0.049 | Mixed |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 43% | 13% | +30 ±1 | 50k | +0.77 ±0.11 | (-0.006 ±0.032) | Yes |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 65% | 36% | +29 ±2 | 2,217 | (+0.71 ±0.75) | (-0.175 ±0.416) | Not shown |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 63% | 38% | +26 ±1 | 132k | +1.28 ±0.09 | (+0.021 ±0.034) | Yes |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 59% | 35% | +24 ±2 | 2,958 | +2.73 ±0.64 | (-0.074 ±0.227) | Yes |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 63% | 45% | +19 ±1 | 159k | +3.37 ±0.09 | +0.045 ±0.025 | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 32% | 14% | +18 ±1 | 144k | +0.46 ±0.06 | -0.041 ±0.024 | Mixed |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 50% | 33% | +17 ±1 | 26k | +0.65 ±0.19 | (0.000 ±0.060) | Yes |
| [Shield and Spear](../enemies/shield-and-spear.md) (Act 4 elite) | 35% | 19% | +15 ±1 | 188k | +0.51 ±0.05 | -0.019 ±0.012 | Mixed |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 18% | 6% | +12 ±1 | 33k | -0.55 ±0.15 | +0.065 ±0.049 | Mixed |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 17% | 6% | +12 ±1 | 48k | -0.31 ±0.11 | (+0.003 ±0.030) | No, worse |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) (Act 2 hallway) | 32% | 20% | +11 ±1 | 65k | +0.53 ±0.09 | (-0.016 ±0.027) | Yes |
| [2 Thieves](../enemies/2-thieves.md) (Act 2 hallway) | 29% | 19% | +9 ±1 | 81k | +0.32 ±0.07 | (0.000 ±0.005) | Yes |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) (Act 3 hallway) | 19% | 10% | +9 ±1 | 83k | +0.29 ±0.05 | (+0.003 ±0.007) | Yes |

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

![Against the bosses](charts/duplication-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +1.21 ±0.20 | (0.00 ±0.17) | 24k |
| Act 1: The Guardian | (0.00 ±0.18) | -0.15 ±0.14 | 23k |
| Act 1: Hexaghost | -1.58 ±0.17 | (-0.16 ±0.19) | 31k |
| Act 2: Bronze Automaton | (+0.19 ±0.21) | +0.31 ±0.16 | 29k |
| Act 2: The Champ | (-0.01 ±0.22) | +0.27 ±0.17 | 19k |
| Act 2: The Collector | +0.42 ±0.21 | +0.43 ±0.17 | 31k |
| Act 3: Awakened One | -0.26 ±0.21 | (+0.09 ±0.13) | 21k |
| Act 3: Time Eater | +1.44 ±0.18 | +0.50 ±0.13 | 27k |
| Act 3: Donu and Deca | -0.32 ±0.14 | +0.24 ±0.10 | 22k |
| Act 4: Shield and Spear | +0.33 ±0.11 | +0.07 ±0.04 | 65k |
| Act 4: The Heart | +3.68 ±0.11 | +0.37 ±0.06 | 149k |

</details>

## Where it comes from

Of the 1.6M times a run got one: fight drops 90%, bought in shops 5%, events 3%, Neow 1%, Cauldron <1%.
