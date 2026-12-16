# Strength Potion

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/strength-potion.html)** · hover for exact numbers, sortable tables

**Tier C** common potion, ranked 21 of 33. Getting it as a fight drop instead of another potion is worth -0.04 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.01), least in Act 2 (-0.06).
- **In shops:** the AI buys it 4% of the times it can pay (52 gold on average).
- **Drunk most readily at:** The Heart (90% of fights it was carried into).

## Rating

![Rating](charts/strength-potion-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | C | -0.04 ±0.03 | 77% | 2.3M |
| Fight drop | Act 1 | C | (+0.01 ±0.05) | 93% | 819k |
| Fight drop | Act 2 | C | -0.06 ±0.04 | 80% | 745k |
| Fight drop | Act 3 | C | -0.06 ±0.04 | 59% | 700k |
| Shop | All acts | – | (-0.02 ±0.02) | 4% | 2.7M |
| Shop | Act 1 | – | (-0.03 ±0.06) | 9% | 624k |
| Shop | Act 2 | – | (0.00 ±0.05) | 3% | 824k |
| Shop | Act 3 | – | (-0.01 ±0.04) | <1% | 736k |
| Shop | Act 4 | – | -0.05 ±0.03 | 4% | 538k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/strength-potion-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | (-0.02 ±0.03) | 76% | 1.4M |
| Elite | -0.08 ±0.04 | 77% | 652k |
| Boss | -0.12 ±0.09 | 84% | 189k |
| Event fight | (+0.05 ±0.12) | 75% | 68k |

</details>

![When it is worth most](charts/strength-potion-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | -0.04 ±0.03 | 100% | 1.6M |
| All full | -0.05 ±0.04 | 23% | 695k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/strength-potion-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 9% | 605k |
| Act 2 | 3% | 807k |
| Act 3 | <1% | 729k |
| Act 4 | 4% | 526k |

</details>

![When the AI buys it](charts/strength-potion-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 5% | 54k |
| 75-149 | 5% | 506k |
| 150-224 | 3% | 668k |
| 225-299 | 4% | 618k |
| 300 or more | 4% | 820k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/strength-potion-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 10% | 3.1M |
| Elite fights | 47% | 1.4M |
| Act 1 boss | 62% | 307k |
| Act 2 boss | 65% | 230k |
| Act 3 bosses | 19% | 259k |
| Shield and Spear | 13% | 77k |
| The Heart | 90% | 106k |

</details>

- **Turn:** 1: 81%, 2-3: 14%, 4-6: 4%, 7 or later: <1% (of the times it was drunk in a fight).
- **HP when drunk:** under 30% HP <1%, 30-60% 9%, 60% or more 90%.
- **Most often in:** Gremlin Nob (13%), Slavers (7%), The Heart (7%), Lagavulin (6%), 3 Sentries (6%).
- **Thrown away instead:** 25% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**17 fights stand out** as places the AI turns to it; in 4 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 90% | 19% | +71 ±1 | 106k | -2.55 ±0.12 | -0.356 ±0.071 | No, worse |
| [Lagavulin (event fight)](../enemies/lagavulin-event.md) (Act 1 event fight) | 82% | 36% | +47 ±2 | 2,832 | +1.01 ±0.67 | +0.868 ±0.370 | Yes |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 79% | 40% | +38 ±1 | 232k | +2.04 ±0.08 | +0.032 ±0.020 | Yes |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 57% | 19% | +38 ±1 | 41k | -0.68 ±0.12 | (-0.008 ±0.037) | No, worse |
| [Gremlin Nob (event fight)](../enemies/gremlin-nob-event.md) (Act 1 event fight) | 72% | 35% | +37 ±2 | 3,727 | +1.11 ±0.57 | (+0.081 ±0.191) | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 49% | 16% | +33 ±1 | 113k | -0.73 ±0.07 | -0.080 ±0.029 | No, worse |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 65% | 35% | +30 ±1 | 30k | -0.48 ±0.18 | (-0.050 ±0.057) | No, worse |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 66% | 43% | +23 ±1 | 154k | -1.52 ±0.08 | -0.051 ±0.031 | No, worse |
| [Gremlin Gang](../enemies/gremlin-gang.md) (Act 1 hallway) | 21% | 2% | +19 ±1 | 47k | -0.96 ±0.13 | +0.069 ±0.039 | Mixed |
| [Awakened One](../enemies/awakened-one.md) (Act 3 boss) | 31% | 13% | +18 ±1 | 89k | -0.54 ±0.08 | -0.072 ±0.032 | No, worse |
| [3 Cultists](../enemies/3-cultists.md) (Act 2 hallway) | 27% | 11% | +16 ±1 | 83k | +0.12 ±0.07 | (+0.005 ±0.019) | Yes |
| [The Collector](../enemies/the-collector.md) (Act 2 boss) | 73% | 60% | +13 ±1 | 80k | -0.63 ±0.13 | -0.123 ±0.070 | No, worse |
| [Transient](../enemies/transient.md) (Act 3 hallway) | 19% | 10% | +10 ±1 | 70k | -0.32 ±0.06 | -0.017 ±0.015 | No, worse |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) (Act 3 hallway) | 19% | 10% | +9 ±1 | 69k | -0.25 ±0.05 | -0.016 ±0.010 | No, worse |
| [Spheric Guardian](../enemies/spheric-guardian.md) (Act 2 hallway) | 18% | 10% | +8 ±1 | 81k | -0.56 ±0.07 | (0.000 ±0.005) | No, worse |
| [Exordium Thugs](../enemies/exordium-thugs.md) (Act 1 hallway) | 9% | 2% | +7 ±1 | 68k | -1.47 ±0.10 | (+0.006 ±0.024) | No, worse |
| [Sentry and Sphere](../enemies/sentry-and-sphere.md) (Act 2 hallway) | 17% | 12% | +5 ±1 | 55k | -0.29 ±0.09 | (-0.018 ±0.021) | No, worse |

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

![Against the bosses](charts/strength-potion-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +2.71 ±0.12 | +1.08 ±0.10 | 67k |
| Act 1: The Guardian | -0.54 ±0.13 | +0.49 ±0.09 | 50k |
| Act 1: Hexaghost | -1.14 ±0.11 | +1.51 ±0.12 | 76k |
| Act 2: Bronze Automaton | +0.75 ±0.15 | +0.75 ±0.12 | 54k |
| Act 2: The Champ | -0.37 ±0.16 | +0.49 ±0.12 | 36k |
| Act 2: The Collector | +0.95 ±0.15 | +0.77 ±0.12 | 59k |
| Act 3: Awakened One | +0.32 ±0.19 | +0.18 ±0.12 | 28k |
| Act 3: Time Eater | -1.87 ±0.28 | -0.43 ±0.24 | 11k |
| Act 3: Donu and Deca | (+0.08 ±0.21) | -0.39 ±0.16 | 10k |
| Act 4: Shield and Spear | -2.42 ±0.30 | -0.52 ±0.13 | 9,931 |
| Act 4: The Heart | -4.46 ±0.13 | (+0.08 ±0.09) | 97k |

</details>

## Where it comes from

Of the 2.0M times a run got one: fight drops 92%, bought in shops 5%, events 2%, Neow <1%, Cauldron <1%.
