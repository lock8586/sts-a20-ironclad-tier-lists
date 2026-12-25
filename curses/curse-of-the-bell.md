# Curse: Curse of the Bell

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/curse-of-the-bell.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier C** among the 12 curses, ranked 5 of 12 (1 = the worst). A Curse of the Bell that arrives in Act 2 costs 4.26 Heart kills per 100 runs against similar runs with no curse at all. It was in 213k of the 5.0M games and was taken out in 0% of them.

**What the card does:** Unplayable, and it cannot be removed. It comes with the boss relic Calling Bell, which also gives three relics.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/curse-of-the-bell-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -3.44 ±0.08 | 213k |
| Act 2 | -4.26 ±0.13 | 106k |
| Act 3 | -2.63 ±0.09 | 107k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/curse-of-the-bell-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| Calling Bell | 213k | 100% | -3.44 ±0.08 |

</details>

## Getting rid of it

0% of the runs that got it took it out again. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Never removed | 213k | 100% | 93.2% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/curse-of-the-bell-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -3.40 ±0.09 | 178k |
| Omamori | -4.90 ±0.91 | 1,208 |
| Darkstone Periapt | -4.22 ±0.33 | 12k |
| Blue Candle | -3.56 ±0.30 | 14k |
| Medical Kit | -2.04 ±0.81 | 1,674 |
| Peace Pipe | -2.92 ±0.48 | 5,381 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/curse-of-the-bell-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Smoke Bomb | potion | +4.20 ±1.78 |
| Dead Branch | relic | +3.09 ±0.30 |
| Pocketwatch | relic | +2.79 ±0.34 |
| Offering | card | +2.09 ±0.21 |
| Prayer Wheel | relic | +2.06 ±0.45 |
| Runic Pyramid | relic | +1.96 ±0.29 |
| Captain's Wheel | relic | +1.89 ±0.45 |
| Thread and Needle | relic | +1.86 ±0.46 |

</details>

### Works against it

![Works against it](charts/curse-of-the-bell-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Busted Crown | relic | -8.92 ±2.92 |
| Ectoplasm | relic | -4.69 ±1.87 |
| Tiny House | relic | -4.36 ±1.79 |
| Apparition | card | -3.83 ±1.48 |
| Sozu | relic | -3.75 ±0.97 |
| Velvet Choker | relic | -3.16 ±1.37 |
| Golden Idol | relic | -2.53 ±1.18 |
| Bottled Flame | relic | -2.35 ±0.85 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.0 | 0.8 | -10.2 | 18k |
| The Guardian | 0.0 | 0.5 | -9.9 | 19k |
| Hexaghost | 0.0 | 1.5 | -11.0 | 18k |
| Bronze Automaton | 2.1 | 0.9 | +5.4 | 34k |
| The Champ | 1.1 | 0.5 | +3.7 | 34k |
| The Collector | 2.5 | 1.2 | +4.7 | 35k |
| Awakened One | 0.6 | 0.2 | +3.2 | 137k |
| Time Eater | 0.7 | 0.2 | +2.7 | 137k |
| Donu and Deca | 0.3 | 0.1 | +1.9 | 137k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
