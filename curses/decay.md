# Curse: Decay

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/decay.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier S** among the 12 curses, ranked 2 of 12 (1 = the worst). A Decay that arrives in Act 2 costs 6.46 Heart kills per 100 runs against similar runs with no curse at all. It was in 205k of the 5.0M games and was taken out in 73% of them.

**What the card does:** Unplayable. At the end of your turn, if it is in your hand, you take 2 damage.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/decay-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -4.15 ±0.09 | 205k |
| Act 1 | -3.75 ±0.21 | 52k |
| Act 2 | -6.46 ±0.17 | 84k |
| Act 3 | -1.64 ±0.10 | 69k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/decay-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| [Wheel of Change](../events/wheel-of-change.md) | 79k | 39% | -4.94 ±0.14 |
| [Forgotten Altar](../events/forgotten-altar.md) | 54k | 26% | -7.47 ±0.23 |
| other | 44k | 22% | -1.52 ±0.13 |
| Neow (a curse option) | 25k | 12% | +0.92 ±0.31 |
| [Match and Keep!](../events/match-and-keep.md) | 2,011 | 1% | -5.15 ±0.87 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/decay-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Wheel of Change](../events/wheel-of-change.md) | (a random or untracked reward) | -4.36 ±0.17 | 81k | 439k |
| [Forgotten Altar](../events/forgotten-altar.md) | (a random or untracked reward) | -4.55 ±0.29 | 55k | 601k |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -3.65 ±1.02 | 2,014 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/decay-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | (-0.06 ±0.35) | 94.7% | 17k |
| transform two cards (a curse) | (+0.43 ±0.59) | 93.6% | 7,941 |

</details>

## Getting rid of it

73% of the runs that got it took it out again, on average 8 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 126k | 61% | 93.4% | 8.1 |
| An event | 12k | 6% | 91.5% | 6.1 |
| A campfire (or a card that removes) | 5,893 | 3% | 95.6% | 7.7 |
| A relic | 1,341 | 1% | 90.1% | 10.1 |
| Removed (how not recorded) | 4,179 | 2% | 91.5% | 8.7 |
| Never removed | 56k | 27% | 84.9% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/decay-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -4.08 ±0.10 | 172k |
| Omamori | -2.03 ±0.57 | 2,605 |
| Darkstone Periapt | -5.73 ±0.37 | 12k |
| Blue Candle | -4.59 ±0.40 | 10k |
| Medical Kit | -2.28 ±0.65 | 2,696 |
| Peace Pipe | -3.78 ±0.52 | 5,445 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/decay-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Dead Branch | relic | +2.34 ±0.31 |
| Dark Embrace | card | +2.16 ±0.26 |
| Pocketwatch | relic | +2.05 ±0.34 |
| Nilry's Codex | relic | +2.00 ±0.45 |
| Cursed Key | relic | +1.99 ±0.29 |
| Second Wind | card | +1.83 ±0.24 |
| Runic Pyramid | relic | +1.80 ±0.25 |
| Du-Vu Doll | relic | +1.70 ±0.47 |

</details>

### Works against it

![Works against it](charts/decay-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Ectoplasm | relic | -6.63 ±2.09 |
| Clash | card | -3.91 ±1.59 |
| Velvet Choker | relic | -2.60 ±1.24 |
| Calling Bell | relic | -2.34 ±0.88 |
| Tiny House | relic | -2.28 ±0.96 |
| Philosopher's Stone | relic | -1.58 ±0.61 |
| Tiny Chest | relic | -1.40 ±0.65 |
| Thunderclap | card | -1.36 ±0.61 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.8 | 0.8 | -1.9 | 30k |
| The Guardian | 0.7 | 0.5 | -1.1 | 30k |
| Hexaghost | 1.5 | 1.5 | -2.0 | 30k |
| Bronze Automaton | 2.8 | 0.9 | +3.7 | 43k |
| The Champ | 1.5 | 0.5 | +2.7 | 44k |
| The Collector | 3.7 | 1.2 | +4.1 | 42k |
| Awakened One | 0.6 | 0.2 | +2.7 | 129k |
| Time Eater | 0.7 | 0.2 | +2.8 | 129k |
| Donu and Deca | 0.3 | 0.1 | +2.3 | 129k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
