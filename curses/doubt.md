# Curse: Doubt

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/doubt.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier B** among the 12 curses, ranked 4 of 12 (1 = the worst). A Doubt that arrives in Act 2 costs 4.70 Heart kills per 100 runs against similar runs with no curse at all. It was in 264k of the 5.0M games and was taken out in 93% of them.

**What the card does:** Unplayable. At the end of your turn, if it is in your hand, you gain 1 Weak.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/doubt-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -0.69 ±0.09 | 264k |
| Act 1 | -0.49 ±0.11 | 219k |
| Act 2 | -4.70 ±0.53 | 5,100 |
| Act 3 | -1.24 ±0.14 | 40k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/doubt-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| [The Ssssserpent](../events/the-ssssserpent.md) | 188k | 71% | -0.61 ±0.11 |
| other | 43k | 16% | -1.66 ±0.14 |
| Neow (a curse option) | 30k | 11% | +0.43 ±0.29 |
| [Match and Keep!](../events/match-and-keep.md) | 2,057 | 1% | -5.58 ±0.88 |
| [Mind Bloom](../events/mind-bloom.md) | 666 | 0% | +5.33 ±3.22 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/doubt-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [The Ssssserpent](../events/the-ssssserpent.md) | +150 gold | +0.55 ±0.16 | 189k | 417k |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -3.86 ±1.01 | 2,090 | 519k |
| [Mind Bloom](../events/mind-bloom.md) | (a random or untracked reward) | (+0.24 ±3.08) | 710 | 1.3M |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/doubt-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | (-0.21 ±0.34) | 94.6% | 19k |
| transform two cards (a curse) | -0.73 ±0.51 | 92.6% | 11k |

</details>

## Getting rid of it

93% of the runs that got it took it out again, on average 4 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 218k | 82% | 93.9% | 3.9 |
| An event | 23k | 9% | 93.8% | 3.4 |
| A campfire (or a card that removes) | 2,945 | 1% | 96.4% | 6.5 |
| A relic | 412 | 0% | 92.2% | 13.8 |
| Removed (how not recorded) | 2,553 | 1% | 94.8% | 6.4 |
| Never removed | 18k | 7% | 87.7% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/doubt-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -0.59 ±0.10 | 247k |
| Omamori | -2.00 ±0.66 | 1,786 |
| Darkstone Periapt | -2.44 ±0.50 | 6,175 |
| Blue Candle | -2.78 ±0.53 | 4,442 |
| Medical Kit | -1.00 ±0.80 | 1,330 |
| Peace Pipe | -1.62 ±0.68 | 3,080 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/doubt-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +8.07 ±1.44 |
| Darkstone Periapt | relic | +1.88 ±0.62 |
| Dead Branch | relic | +1.19 ±0.40 |
| Runic Pyramid | relic | +1.15 ±0.36 |
| Dark Embrace | card | +1.11 ±0.31 |
| Membership Card | relic | +0.96 ±0.40 |
| Reaper | card | +0.73 ±0.32 |
| Second Wind | card | +0.61 ±0.28 |

</details>

### Works against it

![Works against it](charts/doubt-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Tiny Chest | relic | -1.80 ±0.85 |
| Regal Pillow | relic | -1.40 ±0.69 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.6 | 0.8 | -0.0 | 94k |
| The Guardian | 0.5 | 0.5 | +0.6 | 92k |
| Hexaghost | 1.2 | 1.5 | +0.6 | 92k |
| Bronze Automaton | 1.0 | 0.9 | +0.9 | 72k |
| The Champ | 0.6 | 0.5 | +0.6 | 73k |
| The Collector | 1.3 | 1.2 | +1.0 | 72k |
| Awakened One | 0.4 | 0.2 | +1.3 | 169k |
| Time Eater | 0.4 | 0.2 | +1.2 | 169k |
| Donu and Deca | 0.2 | 0.1 | +1.0 | 169k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
