# Curse: Writhe

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/writhe.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier A** among the 12 curses, ranked 3 of 12 (1 = the worst). A Writhe that arrives in Act 2 costs 5.85 Heart kills per 100 runs against similar runs with no curse at all. It was in 126k of the 5.0M games and was taken out in 76% of them.

**What the card does:** Unplayable and Innate: it is in your opening hand every fight until you remove it.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/writhe-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -2.85 ±0.11 | 126k |
| Act 1 | +0.83 ±0.31 | 26k |
| Act 2 | -5.85 ±0.20 | 42k |
| Act 3 | -2.34 ±0.15 | 58k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/writhe-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| other | 45k | 36% | -1.59 ±0.13 |
| [The Mausoleum](../events/the-mausoleum.md) | 36k | 29% | -6.03 ±0.22 |
| Neow (a curse option) | 26k | 20% | +1.10 ±0.31 |
| [Winding Halls](../events/winding-halls.md) | 17k | 13% | -4.92 ±0.40 |
| [Match and Keep!](../events/match-and-keep.md) | 2,025 | 2% | -5.94 ±0.85 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/writhe-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [The Mausoleum](../events/the-mausoleum.md) | +3 max HP | -5.04 ±0.25 | 37k | 616k |
| [Winding Halls](../events/winding-halls.md) | +3 max HP | -3.34 ±0.42 | 18k | 1.3M |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -4.37 ±1.01 | 2,009 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/writhe-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | (+0.10 ±0.35) | 94.9% | 18k |
| transform two cards (a curse) | +0.64 ±0.59 | 93.8% | 8,026 |

</details>

## Getting rid of it

76% of the runs that got it took it out again, on average 8 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 81k | 64% | 94.9% | 8.0 |
| An event | 8,033 | 6% | 93.9% | 5.3 |
| A campfire (or a card that removes) | 4,437 | 4% | 95.4% | 6.9 |
| A relic | 465 | 0% | 92.9% | 10.9 |
| Removed (how not recorded) | 2,591 | 2% | 94.2% | 7.1 |
| Never removed | 30k | 24% | 85.6% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/writhe-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -2.24 ±0.15 | 83k |
| Omamori | -3.75 ±0.68 | 2,478 |
| Darkstone Periapt | -3.81 ±0.22 | 30k |
| Blue Candle | -6.07 ±0.49 | 6,423 |
| Medical Kit | -1.15 ±0.87 | 1,700 |
| Peace Pipe | -3.43 ±0.69 | 3,205 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/writhe-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +9.23 ±0.46 |
| Dead Branch | relic | +3.56 ±0.45 |
| Runic Pyramid | relic | +3.21 ±0.37 |
| Dark Embrace | card | +3.16 ±0.35 |
| Reaper | card | +2.90 ±0.32 |
| Pocketwatch | relic | +2.80 ±0.54 |
| Gambling Chip | relic | +2.42 ±0.60 |
| Darkstone Periapt | relic | +2.36 ±0.42 |

</details>

### Works against it

![Works against it](charts/writhe-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Ectoplasm | relic | -6.07 ±2.97 |
| Busted Crown | relic | -5.39 ±2.34 |
| Velvet Choker | relic | -4.91 ±1.31 |
| Clash | card | -4.19 ±2.04 |
| Tiny House | relic | -3.44 ±1.28 |
| Calling Bell | relic | -3.39 ±0.99 |
| Sozu | relic | -3.02 ±1.03 |
| Heavy Blade | card | -2.87 ±1.11 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.4 | 0.8 | -3.2 | 16k |
| The Guardian | 0.3 | 0.5 | -3.4 | 15k |
| Hexaghost | 0.7 | 1.5 | -2.9 | 16k |
| Bronze Automaton | 2.0 | 0.9 | +3.8 | 22k |
| The Champ | 1.0 | 0.5 | +2.6 | 22k |
| The Collector | 2.3 | 1.2 | +4.3 | 22k |
| Awakened One | 0.9 | 0.2 | +3.5 | 81k |
| Time Eater | 0.9 | 0.2 | +3.1 | 82k |
| Donu and Deca | 0.5 | 0.1 | +2.7 | 81k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
