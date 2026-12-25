# Curse: Shame

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/shame.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier C** among the 12 curses, ranked 7 of 12 (1 = the worst). A Shame that arrives in Act 2 costs 4.20 Heart kills per 100 runs against similar runs with no curse at all. It was in 91k of the 5.0M games and was taken out in 80% of them.

**What the card does:** Unplayable. At the end of your turn, if it is in your hand, you gain 1 Frail.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/shame-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -1.51 ±0.13 | 91k |
| Act 1 | +0.53 ±0.31 | 26k |
| Act 2 | -4.20 ±0.27 | 23k |
| Act 3 | -1.29 ±0.13 | 41k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/shame-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| other | 45k | 50% | -1.61 ±0.13 |
| Neow (a curse option) | 26k | 28% | +0.75 ±0.31 |
| [Pleading Vagrant](../events/pleading-vagrant.md) | 18k | 20% | -4.06 ±0.31 |
| [Match and Keep!](../events/match-and-keep.md) | 1,988 | 2% | -4.42 ±0.86 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/shame-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Pleading Vagrant](../events/pleading-vagrant.md) | +4 max HP | -3.02 ±0.35 | 18k | 638k |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -2.53 ±1.03 | 1,965 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/shame-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | (+0.01 ±0.35) | 94.8% | 18k |
| transform two cards (a curse) | (-0.46 ±0.59) | 92.8% | 7,911 |

</details>

## Getting rid of it

80% of the runs that got it took it out again, on average 7 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 61k | 67% | 96.0% | 7.7 |
| An event | 6,417 | 7% | 95.0% | 4.9 |
| A campfire (or a card that removes) | 3,098 | 3% | 97.0% | 6.8 |
| A relic | 287 | 0% | 93.4% | 11.1 |
| Removed (how not recorded) | 1,699 | 2% | 94.1% | 6.9 |
| Never removed | 18k | 20% | 89.3% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/shame-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -0.92 ±0.15 | 65k |
| Omamori | -2.27 ±0.66 | 1,797 |
| Darkstone Periapt | -3.39 ±0.31 | 16k |
| Blue Candle | -3.68 ±0.49 | 4,102 |
| Medical Kit | -1.63 ±0.75 | 1,445 |
| Peace Pipe | -0.71 ±0.62 | 2,366 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/shame-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +6.18 ±0.77 |
| Darkstone Periapt | relic | +1.64 ±0.54 |
| Dark Embrace | card | +1.61 ±0.35 |
| Dead Branch | relic | +1.53 ±0.37 |
| Pocketwatch | relic | +1.44 ±0.40 |
| Feel No Pain | card | +1.26 ±0.36 |
| Du-Vu Doll | relic | +1.16 ±0.52 |
| Purity | card | +1.14 ±0.52 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.6 | 0.8 | -2.4 | 14k |
| The Guardian | 0.3 | 0.5 | -2.1 | 14k |
| Hexaghost | 0.8 | 1.5 | -1.9 | 14k |
| Bronze Automaton | 1.5 | 0.9 | +3.0 | 16k |
| The Champ | 0.8 | 0.5 | +1.8 | 16k |
| The Collector | 1.8 | 1.2 | +3.0 | 16k |
| Awakened One | 0.5 | 0.2 | +2.2 | 59k |
| Time Eater | 0.4 | 0.2 | +2.1 | 59k |
| Donu and Deca | 0.3 | 0.1 | +1.9 | 59k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
