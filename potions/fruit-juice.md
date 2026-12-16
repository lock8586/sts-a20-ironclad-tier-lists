# Fruit Juice

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All potion guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/potions/fruit-juice.html)** · hover for exact numbers, sortable tables

**Tier B** rare potion, ranked 8 of 33. Getting it as a fight drop instead of another potion is worth +0.16 Heart wins per 100 runs.

- **Timing:** worth most when dropped in Act 1 (+0.39), least in Act 3 (+0.03).
- **In shops:** the AI buys it 3% of the times it can pay (104 gold on average).
- **Drunk most readily at:** the Act 1 boss (100% of fights it was carried into).
- **Worth less if you already have:** [Feed](../cards/feed.md), [Body Slam](../cards/body-slam.md).

## Rating

![Rating](charts/fruit-juice-rating.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Offered as | Act | Tier | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|---:|---:|
| Fight drop | All acts | B | +0.16 ±0.04 | 95% | 877k |
| Fight drop | Act 1 | B | +0.39 ±0.08 | 99% | 307k |
| Fight drop | Act 2 | C | (+0.06 ±0.07) | 98% | 280k |
| Fight drop | Act 3 | C | (+0.03 ±0.06) | 90% | 260k |
| Shop | All acts | – | (+0.01 ±0.04) | 3% | 1.0M |
| Shop | Act 1 | – | +0.20 ±0.10 | <1% | 238k |
| Shop | Act 2 | – | -0.10 ±0.07 | 2% | 315k |
| Shop | Act 3 | – | (+0.05 ±0.06) | 3% | 282k |
| Shop | Act 4 | – | -0.08 ±0.05 | 6% | 207k |

</details>

- **Fight drop:** against runs whose drop in the same spot was a different potion. The tiers come from these rows. Taken = the share that ended up in a slot (the rest dropped onto full slots and were left).
- **Shop:** being shown it on a shop shelf, against another potion there, as in the [images](../tier-lists/README.md#shop-potions). Most shelves are not bought from, so these numbers are far smaller. Taken = bought.
- Wins per 100 = extra Heart kills per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## When it is worth most

![When it is worth most](charts/fruit-juice-by-dropped-after.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Dropped after | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| Normal fight | +0.17 ±0.05 | 96% | 537k |
| Elite | +0.13 ±0.07 | 93% | 244k |
| Boss | +0.16 ±0.14 | 99% | 71k |
| Event fight | (+0.09 ±0.19) | 94% | 25k |

</details>

![When it is worth most](charts/fruit-juice-by-potion-slots.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Potion slots | Wins per 100 | Taken | n offered |
|---|---:|---:|---:|
| A slot free | +0.20 ±0.05 | 100% | 617k |
| All full | (+0.06 ±0.07) | 84% | 260k |

</details>

## When the AI buys it

Shop shelves that had it, where the run could pay.

![When the AI buys it](charts/fruit-juice-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Bought it | n |
|---|---:|---:|
| Act 1 | <1% | 212k |
| Act 2 | 2% | 289k |
| Act 3 | 3% | 270k |
| Act 4 | 7% | 193k |

</details>

![When the AI buys it](charts/fruit-juice-by-gold-on-entering-the-shop.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Gold on entering the shop | Bought it | n |
|---|---:|---:|
| under 75 | 1% | 3,415 |
| 75-149 | <1% | 155k |
| 150-224 | <1% | 255k |
| 225-299 | 2% | 235k |
| 300 or more | 6% | 315k |

</details>

## When the AI drinks it

How often a fight entered with it in a slot saw it drunk:

![When the AI drinks it](charts/fruit-juice-drunk.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight | Used it | n |
|---|---:|---:|
| Normal fights | 96% | 14k |
| Elite fights | 98% | 2,632 |
| Act 1 boss | 100% | 2 |
| Act 2 boss | 100% | 145 |
| Act 3 bosses | 74% | 846 |
| Shield and Spear | 78% | 64 |
| The Heart | 100% | 10k |

</details>

- **Turn:** 1: 97%, 2-3: 2%, 4-6: <1%, 7 or later: <1% (of the times it was drunk in a fight).
- **Outside fights:** 97% of the times it was drunk.
- **HP when drunk:** under 30% HP 1%, 30-60% 10%, 60% or more 88%.
- **Most often in:** The Heart (37%), 3 Darklings (4%), Snake Plant (4%), Centurion and Healer (4%), Snecko (3%).
- **Thrown away instead:** <1% of the times it left a slot by drinking or discarding.

### Fights where it stands out

**1 fight stands out** as a place the AI turns to it; runs holding it also did better there than runs holding other potions.

| Fight | Drunk there | Expected | Difference | n | HP saved | Deaths avoided per 100 | Beats other potions there? |
|---|---:|---:|---:|---:|---:|---:|---:|
| [The Heart](../enemies/the-heart.md) (Act 4 boss) | 100% | 74% | +26 ±3 | 10k | +3.09 ±0.38 | +0.440 ±0.191 | Yes |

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

![Worse with](charts/fruit-juice-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Feed](../cards/feed.md) | card | -0.04 ±0.06 | +0.10 | -0.14 ±0.06 | +0.23 ±0.05 | 230k |
| [Body Slam](../cards/body-slam.md) | card | -0.03 ±0.06 | +0.11 | -0.14 ±0.06 | +0.23 ±0.05 | 254k |

</details>

### Cards, while it sits in a slot

The other direction, from the [card guides](../cards/README.md): what being offered a card is worth to runs carrying this potion at the time, against runs that are not.

No card passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan). Potions get used up and replaced, so read potion rows with more caution.

## Against the bosses

Boss fights where the AI drank this potion, against fights with the same boss where it drank a different one, starting at similar HP and drinking as many potions. Positive is good. ± = 2 standard errors. (Brackets) = cannot be told from zero. The AI chose what to drink and when, so this is weaker evidence than the rating.

![Against the bosses](charts/fruit-juice-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n fights |
|---|---:|---:|---:|
| Act 4: The Heart | +1.41 ±0.41 | +0.72 ±0.22 | 10k |

</details>

## Where it comes from

Of the 932k times a run got one: fight drops 89%, bought in shops 3%, events 6%, Neow 1%, Cauldron <1%.
