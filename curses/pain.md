# Curse: Pain

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/pain.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier D** among the 12 curses, ranked 9 of 12 (1 = the worst). A Pain that arrives in Act 2 costs 2.80 Heart kills per 100 runs against similar runs with no curse at all. It was in 230k of the 5.0M games and was taken out in 93% of them.

**What the card does:** Unplayable. While it is in your hand you lose 1 HP every time you play another card.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/pain-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | (-0.07 ±0.09) | 230k |
| Act 1 | +1.28 ±0.13 | 146k |
| Act 2 | -2.80 ±0.21 | 33k |
| Act 3 | -2.18 ±0.12 | 51k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/pain-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| [Ominous Forge](../events/ominous-forge.md) | 154k | 67% | +0.49 ±0.12 |
| other | 43k | 19% | -1.92 ±0.14 |
| Neow (a curse option) | 30k | 13% | (+0.19 ±0.29) |
| [Match and Keep!](../events/match-and-keep.md) | 2,068 | 1% | -6.11 ±0.86 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/pain-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Ominous Forge](../events/ominous-forge.md) | Warped Tongs | -1.75 ±0.16 | 155k | 354k |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -4.35 ±1.01 | 2,065 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/pain-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | -0.35 ±0.34 | 94.5% | 19k |
| transform two cards (a curse) | -1.21 ±0.51 | 92.1% | 11k |

</details>

## Getting rid of it

93% of the runs that got it took it out again, on average 7 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 189k | 82% | 95.8% | 6.8 |
| An event | 16k | 7% | 95.5% | 6.4 |
| A campfire (or a card that removes) | 4,776 | 2% | 96.6% | 5.6 |
| A relic | 1,388 | 1% | 94.5% | 10.2 |
| Removed (how not recorded) | 3,147 | 1% | 95.6% | 8.8 |
| Never removed | 15k | 7% | 82.2% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/pain-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | +0.22 ±0.10 | 204k |
| Omamori | -3.05 ±0.62 | 2,073 |
| Darkstone Periapt | -2.55 ±0.35 | 10k |
| Blue Candle | -2.59 ±0.41 | 7,423 |
| Medical Kit | -1.82 ±0.71 | 1,762 |
| Peace Pipe | -1.42 ±0.55 | 4,000 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/pain-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +3.78 ±0.43 |
| Dead Branch | relic | +2.02 ±0.40 |
| Snecko Eye | relic | +1.45 ±0.44 |
| Pocketwatch | relic | +1.38 ±0.48 |
| Reaper | card | +1.17 ±0.27 |
| Darkstone Periapt | relic | +1.16 ±0.49 |
| Prayer Wheel | relic | +1.13 ±0.51 |
| Apotheosis | card | +1.12 ±0.49 |

</details>

### Works against it

![Works against it](charts/pain-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Calling Bell | relic | -2.46 ±1.06 |
| Tiny Chest | relic | -1.52 ±0.72 |
| Rage | card | -0.91 ±0.44 |
| Anger | card | -0.76 ±0.26 |
| Armaments | card | -0.72 ±0.26 |
| Pommel Strike | card | -0.47 ±0.22 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.4 | 0.8 | -0.6 | 65k |
| The Guardian | 0.2 | 0.5 | -1.5 | 67k |
| Hexaghost | 0.7 | 1.5 | +0.1 | 63k |
| Bronze Automaton | 0.8 | 0.9 | +1.6 | 58k |
| The Champ | 0.5 | 0.5 | +0.7 | 59k |
| The Collector | 1.1 | 1.2 | +1.9 | 58k |
| Awakened One | 0.4 | 0.2 | +2.1 | 149k |
| Time Eater | 0.4 | 0.2 | +1.6 | 149k |
| Donu and Deca | 0.2 | 0.1 | +1.9 | 149k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
