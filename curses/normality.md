# Curse: Normality

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/normality.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier S** among the 12 curses, ranked 1 of 12 (1 = the worst). A Normality that arrives in Act 2 costs 6.87 Heart kills per 100 runs against similar runs with no curse at all. It was in 78k of the 5.0M games and was taken out in 97% of them.

**What the card does:** Unplayable. While it is in your hand you cannot play more than 3 cards in a turn.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/normality-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -2.80 ±0.13 | 78k |
| Act 1 | +0.91 ±0.31 | 26k |
| Act 2 | -6.87 ±0.52 | 5,387 |
| Act 3 | -4.43 ±0.13 | 47k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/normality-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| other | 45k | 58% | -4.23 ±0.13 |
| Neow (a curse option) | 26k | 33% | +1.19 ±0.31 |
| [Mind Bloom](../events/mind-bloom.md) | 5,146 | 7% | -7.65 ±0.44 |
| [Match and Keep!](../events/match-and-keep.md) | 1,991 | 3% | -8.58 ±0.86 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/normality-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Mind Bloom](../events/mind-bloom.md) | +995 gold | -8.27 ±0.39 | 5,189 | 1.3M |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -6.54 ±1.03 | 1,951 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/normality-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | +0.36 ±0.35 | 95.1% | 18k |
| transform two cards (a curse) | (+0.37 ±0.59) | 93.6% | 7,969 |

</details>

## Getting rid of it

97% of the runs that got it took it out again, on average 5 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 67k | 85% | 95.6% | 5.1 |
| An event | 5,201 | 7% | 95.1% | 3.3 |
| A campfire (or a card that removes) | 2,086 | 3% | 96.5% | 3.9 |
| A relic | 155 | 0% | 87.7% | 8.7 |
| Removed (how not recorded) | 1,729 | 2% | 94.0% | 3.8 |
| Never removed | 2,561 | 3% | 34.8% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/normality-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -2.43 ±0.16 | 62k |
| Omamori | -3.78 ±0.47 | 3,993 |
| Darkstone Periapt | -5.21 ±0.45 | 4,671 |
| Blue Candle | -3.99 ±0.46 | 3,821 |
| Medical Kit | -4.51 ±0.74 | 1,367 |
| Peace Pipe | -3.21 ±0.62 | 2,249 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/normality-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +4.98 ±0.87 |
| Dead Branch | relic | +4.27 ±0.47 |
| Pocketwatch | relic | +3.02 ±0.63 |
| Feel No Pain | card | +2.76 ±0.49 |
| Second Wind | card | +2.57 ±0.45 |
| Prayer Wheel | relic | +2.37 ±0.72 |
| Snecko Eye | relic | +2.27 ±0.66 |
| Burning Pact | card | +2.25 ±0.44 |

</details>

### Works against it

![Works against it](charts/normality-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Tiny Chest | relic | -4.08 ±1.16 |
| Philosopher's Stone | relic | -2.81 ±1.35 |
| Flash of Steel | card | -2.01 ±0.96 |
| Rage | card | -1.71 ±0.69 |
| Anger | card | -1.13 ±0.52 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.4 | 0.8 | -1.2 | 13k |
| The Guardian | 0.3 | 0.5 | -1.5 | 12k |
| Hexaghost | 0.9 | 1.5 | -0.6 | 13k |
| Bronze Automaton | 1.2 | 0.9 | +1.6 | 10k |
| The Champ | 0.6 | 0.5 | +0.8 | 10k |
| The Collector | 1.4 | 1.2 | +1.5 | 10k |
| Awakened One | 1.0 | 0.2 | +3.9 | 51k |
| Time Eater | 0.9 | 0.2 | +3.0 | 51k |
| Donu and Deca | 0.7 | 0.1 | +2.9 | 51k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
