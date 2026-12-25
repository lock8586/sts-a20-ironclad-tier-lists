# Curse: Clumsy

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/clumsy.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier D** among the 12 curses, ranked 10 of 12 (1 = the worst). A Clumsy that arrives in Act 2 costs 2.49 Heart kills per 100 runs against similar runs with no curse at all. It was in 77k of the 5.0M games and was taken out in 8% of them.

**What the card does:** Unplayable and Ethereal: it clogs one slot in your hand and vanishes at the end of the turn if you do not play something to exhaust it. It does nothing else.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/clumsy-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | (-0.02 ±0.14) | 77k |
| Act 1 | +1.42 ±0.28 | 30k |
| Act 2 | -2.49 ±0.52 | 5,356 |
| Act 3 | -0.76 ±0.13 | 42k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/clumsy-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| other | 45k | 59% | -0.89 ±0.13 |
| Neow (a curse option) | 30k | 38% | +1.61 ±0.29 |
| [Match and Keep!](../events/match-and-keep.md) | 2,075 | 3% | -3.85 ±0.86 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/clumsy-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -2.02 ±1.02 | 2,041 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/clumsy-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | +0.82 ±0.34 | 95.5% | 19k |
| transform two cards (a curse) | +1.13 ±0.51 | 94.2% | 11k |

</details>

## Getting rid of it

8% of the runs that got it took it out again, on average 23 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 1,520 | 2% | 98.3% | 28.3 |
| An event | 542 | 1% | 97.0% | 16.1 |
| A campfire (or a card that removes) | 186 | 0% | 98.9% | 33.2 |
| Removed (how not recorded) | 3,571 | 5% | 96.8% | 20.5 |
| Never removed | 71k | 92% | 96.0% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/clumsy-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | +0.21 ±0.16 | 64k |
| Omamori | -1.35 ±0.64 | 1,855 |
| Darkstone Periapt | -1.23 ±0.49 | 4,008 |
| Blue Candle | -1.71 ±0.48 | 3,530 |
| Medical Kit | -1.40 ±0.75 | 1,294 |
| Peace Pipe | (-0.03 ±0.61) | 2,150 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/clumsy-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +3.88 ±1.23 |
| Dead Branch | relic | +1.09 ±0.31 |
| Dark Embrace | card | +0.83 ±0.35 |
| Body Slam | card | +0.73 ±0.31 |

</details>

### Works against it

![Works against it](charts/clumsy-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Tiny Chest | relic | -2.60 ±0.97 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.4 | 0.8 | -1.7 | 15k |
| The Guardian | 0.3 | 0.5 | -1.8 | 14k |
| Hexaghost | 0.8 | 1.5 | -1.2 | 14k |
| Bronze Automaton | 0.7 | 0.9 | -0.2 | 12k |
| The Champ | 0.3 | 0.5 | -0.1 | 12k |
| The Collector | 0.9 | 1.2 | -0.2 | 11k |
| Awakened One | 0.3 | 0.2 | +0.8 | 51k |
| Time Eater | 0.4 | 0.2 | +0.7 | 51k |
| Donu and Deca | 0.2 | 0.1 | +0.7 | 51k |

</details>

See also: [Clumsy or a Strike: which should you remove?](../studies/clumsy-or-strike.md)

[All curse guides](README.md)
