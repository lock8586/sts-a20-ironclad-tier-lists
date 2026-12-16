# Entropic Brew

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/entropic-brew.html)** · hover for exact numbers, sortable tables

**Tier A** rare potion, ranked 3 of 33. Getting it as a fight drop instead of another potion is worth +0.38 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.67), least in Act 3 (+0.07).
- **In shops:** the AI buys it 6% of the times it can pay (104 gold on average).
- **Drunk most readily at:** The Heart (86% of fights it was carried into).
- **Better if you already have:** [Potion Belt](../relics/potion-belt.md).
- **Worth less if you already have:** [Fairy in a Bottle](fairy-in-a-bottle.md).

## Rating

![Rating](charts/entropic-brew-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | A | +0.38 ±0.04 | 90% | 876k |
| Fight drop | Act 1 | A | +0.67 ±0.08 | 99% | 307k |
| Fight drop | Act 2 | A | +0.35 ±0.07 | 94% | 279k |
| Fight drop | Act 3 | C | +0.07 ±0.06 | 76% | 261k |
| Shop | All acts | – | (+0.03 ±0.04) | 5% | 1.0M |
| Shop | Act 1 | – | +0.20 ±0.10 | 2% | 239k |
| Shop | Act 2 | – | (-0.06 ±0.07) | 4% | 314k |
| Shop | Act 3 | – | (+0.02 ±0.06) | 1% | 282k |
| Shop | Act 4 | – | (0.00 ±0.05) | 17% | 206k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/entropic-brew-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.43 ±0.05 | 90% | 536k |
| Elite | +0.35 ±0.07 | 90% | 244k |
| Boss | (+0.14 ±0.14) | 95% | 70k |
| Event fight | +0.21 ±0.19 | 86% | 26k |

</details>

![When it is worth most](charts/entropic-brew-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.49 ±0.05 | 100% | 617k |
| All full | +0.10 ±0.07 | 67% | 260k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/entropic-brew-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | 2% | 213k |
| Act 2 | 4% | 288k |
| Act 3 | 1% | 270k |
| Act 4 | 18% | 192k |

</details>

![When the AI buys it](charts/entropic-brew-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 6% | 3,505 |
| 75-149 | 3% | 155k |
| 150-224 | 5% | 257k |
| 225-299 | 6% | 235k |
| 300 or more | 8% | 312k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/entropic-brew-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 6% | 547k |
| Elite fights | 45% | 300k |
| Act 1 boss | 60% | 50k |
| Act 2 boss | 60% | 36k |
| Act 3 bosses | 10% | 54k |
| Shield and Spear | 18% | 36k |
| The Heart | 86% | 43k |

</details>

- **Turn:** 1: 64%, 2-3: 26%, 4-6: 8%, 7 or later: 2% (of the times it was drunk in a fight).
- **Outside fights:** 70% of the times it was drunk.
- **HP when drunk:** under 30% HP 1%, 30-60% 9%, 60% or more 89%.
- **Most often in:** The Heart (14%), Slavers (11%), Gremlin Nob (9%), 3 Sentries (7%), Gremlin Leader (7%).
- **Thrown away instead:** <1% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**9 fights stand out** as places the AI turns to it; in 4 of them, runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 86% | 10% | +76 ±1 | 43k | -2.08 ±0.19 | -0.862 ±0.116 | No, worse |
| [2 Orb Walkers](../enemies/2-orb-walkers.md) (Act 3 event fight) | 35% | 8% | +27 ±1 | 7,010 | -1.49 ±0.30 | (-0.063 ±0.096) | No, worse |
| [Slavers](../enemies/slavers.md) (Act 2 elite) | 72% | 45% | +27 ±1 | 42k | +2.41 ±0.16 | +0.144 ±0.067 | Yes |
| [Masked Bandits](../enemies/masked-bandits.md) (Act 2 event fight) | 55% | 35% | +20 ±2 | 7,103 | +1.91 ±0.36 | (+0.056 ±0.111) | Yes |
| [Reptomancer](../enemies/reptomancer.md) (Act 3 elite) | 29% | 10% | +19 ±1 | 23k | -1.26 ±0.17 | (-0.059 ±0.069) | No, worse |
| [Gremlin Nob](../enemies/gremlin-nob.md) (Act 1 elite) | 62% | 45% | +16 ±1 | 40k | +2.74 ±0.18 | +0.059 ±0.045 | Yes |
| [Hexaghost](../enemies/hexaghost.md) (Act 1 boss) | 65% | 54% | +11 ±1 | 26k | +2.55 ±0.22 | +0.348 ±0.134 | Yes |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) (Act 2 hallway) | 13% | 7% | +6 ±1 | 17k | -1.05 ±0.18 | (+0.015 ±0.059) | No, worse |
| [Awakened One](../enemies/awakened-one.md) (Act 3 boss) | 13% | 8% | +5 ±1 | 19k | -3.08 ±0.17 | (-0.046 ±0.076) | No, worse |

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

![Better with](charts/entropic-brew-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Potion Belt](../relics/potion-belt.md) | relic | +0.69 ±0.13 | +0.25 | +0.44 ±0.13 | +0.35 ±0.04 | 61k |

</details>

**Worse with**

![Worse with](charts/entropic-brew-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Fairy in a Bottle](fairy-in-a-bottle.md) | potion | 0.00 ±0.08 | +0.21 | -0.21 ±0.08 | +0.44 ±0.05 | 121k |

</details>

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

No card passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/entropic-brew-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 1: Slime Boss | +4.69 ±0.60 | +4.96 ±0.73 | 6,307 |
| Act 1: The Guardian | +1.22 ±0.50 | +3.63 ±0.58 | 6,596 |
| Act 1: Hexaghost | +3.95 ±0.34 | +5.78 ±0.48 | 17k |
| Act 2: Bronze Automaton | +4.05 ±0.54 | +3.60 ±0.55 | 7,533 |
| Act 2: The Champ | +3.41 ±0.66 | +4.00 ±0.68 | 4,627 |
| Act 2: The Collector | +4.06 ±0.49 | +3.55 ±0.50 | 9,285 |
| Act 3: Awakened One | -2.58 ±0.87 | +2.97 ±0.84 | 2,426 |
| Act 3: Time Eater | -5.43 ±1.11 | +3.68 ±1.31 | 1,612 |
| Act 3: Donu and Deca | -4.52 ±0.88 | +2.98 ±0.97 | 1,241 |
| Act 4: Shield and Spear | -5.15 ±0.45 | (-0.08 ±0.25) | 6,660 |
| Act 4: The Heart | -3.06 ±0.23 | (-0.05 ±0.17) | 37k |

</details>

## Where it comes from

Of the 910k times a run got one: fight drops 87%, bought in shops 6%, events 6%, Neow <1%, Cauldron <1%.
