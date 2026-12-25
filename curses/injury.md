# Curse: Injury

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/injury.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier C** among the 12 curses, ranked 8 of 12 (1 = the worst). A Injury that arrives in Act 2 costs 3.68 Heart kills per 100 runs against similar runs with no curse at all. It was in 78k of the 5.0M games and was taken out in 55% of them.

**What the card does:** Unplayable. It does nothing else: a dead card in the draw pile.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/injury-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -0.52 ±0.14 | 78k |
| Act 1 | +1.03 ±0.28 | 31k |
| Act 2 | -3.68 ±0.52 | 5,341 |
| Act 3 | -1.26 ±0.13 | 41k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/injury-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| other | 45k | 59% | -1.49 ±0.13 |
| Neow (a curse option) | 30k | 39% | +1.26 ±0.29 |
| [Match and Keep!](../events/match-and-keep.md) | 2,048 | 3% | -4.44 ±0.86 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/injury-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -2.67 ±1.02 | 2,018 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/injury-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | +0.40 ±0.34 | 95.1% | 19k |
| transform two cards (a curse) | +0.77 ±0.51 | 93.9% | 11k |

</details>

## Getting rid of it

55% of the runs that got it took it out again, on average 8 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 34k | 43% | 96.2% | 8.3 |
| An event | 5,431 | 7% | 94.9% | 6.0 |
| A campfire (or a card that removes) | 2,055 | 3% | 98.8% | 9.5 |
| A relic | 135 | 0% | 92.6% | 19.9 |
| Removed (how not recorded) | 1,508 | 2% | 96.0% | 11.0 |
| Never removed | 35k | 45% | 94.9% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/injury-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -0.27 ±0.16 | 65k |
| Omamori | -1.39 ±0.65 | 1,735 |
| Darkstone Periapt | -2.37 ±0.50 | 3,988 |
| Blue Candle | -1.70 ±0.48 | 3,577 |
| Medical Kit | -1.19 ±0.78 | 1,333 |
| Peace Pipe | -1.31 ±0.62 | 2,216 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/injury-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +4.74 ±1.38 |
| Dark Embrace | card | +1.28 ±0.38 |
| Snecko Eye | relic | +1.13 ±0.53 |
| Dead Branch | relic | +1.12 ±0.41 |
| Old Coin | relic | +1.07 ±0.53 |
| Toxic Egg | relic | +0.90 ±0.42 |
| Second Wind | card | +0.86 ±0.35 |
| Body Slam | card | +0.70 ±0.34 |

</details>

### Works against it

![Works against it](charts/injury-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Tiny Chest | relic | -3.32 ±1.03 |
| Anger | card | -0.94 ±0.42 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.5 | 0.8 | -1.4 | 15k |
| The Guardian | 0.3 | 0.5 | -1.0 | 14k |
| Hexaghost | 0.9 | 1.5 | -1.0 | 14k |
| Bronze Automaton | 0.9 | 0.9 | +0.8 | 12k |
| The Champ | 0.4 | 0.5 | +0.2 | 12k |
| The Collector | 1.2 | 1.2 | +0.7 | 11k |
| Awakened One | 0.4 | 0.2 | +1.6 | 51k |
| Time Eater | 0.4 | 0.2 | +1.5 | 50k |
| Donu and Deca | 0.2 | 0.1 | +1.2 | 51k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
