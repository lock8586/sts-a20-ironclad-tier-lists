# Curse: Regret

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/regret.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier F** among the 12 curses, ranked 12 of 12 (1 = the worst). A Regret that arrives in Act 2 costs 1.81 Heart kills per 100 runs against similar runs with no curse at all. It was in 216k of the 5.0M games and was taken out in 97% of them.

**What the card does:** Unplayable. At the end of your turn you lose 1 HP for every card in your hand.

> **Why is Regret so mild when it costs HP?** It does cost HP (1 for every card left in your hand at the end of the turn), but in these games it rarely stays long enough to matter. 97% of the runs that got it took it out again, on average 4 floors later, 90% of the time at a shop. Most Regrets come from the Golden Shrine, which paid about 274 gold with it, enough to cover the removal; runs that took it there did only 0.4 Heart kills per 100 worse than runs that visited and declined. The likely reason the turns it sits in hand cost little is that the AI plays out most of its hand, so few cards are left to count, but the data here does not measure hand size, so that part is an explanation, not a result. The group that never removes it does badly, but it includes the runs that died before they could remove it.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/regret-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -0.82 ±0.09 | 216k |
| Act 1 | +0.75 ±0.16 | 90k |
| Act 2 | -1.81 ±0.17 | 52k |
| Act 3 | -2.05 ±0.10 | 74k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/regret-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| [Golden Shrine](../events/golden-shrine.md) | 144k | 67% | -0.53 ±0.11 |
| other | 44k | 20% | -2.00 ±0.13 |
| Neow (a curse option) | 26k | 12% | (+0.13 ±0.31) |
| [Match and Keep!](../events/match-and-keep.md) | 2,001 | 1% | -7.54 ±0.88 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/regret-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Golden Shrine](../events/golden-shrine.md) | +274 gold | -0.45 ±0.14 | 146k | 372k |
| [Match and Keep!](../events/match-and-keep.md) | (a random or untracked reward) | -5.80 ±1.04 | 1,995 | 519k |

</details>

## When Neow gives it

When Neow's drawback is "a curse", **which** curse comes is random. So these runs compare the curses fairly with each other: this curse against the other curses given for the same option.

![When Neow gives it](charts/regret-by-neow-option.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Neow option | Wins per 100 | Heart kills | n runs |
|---|---:|---:|---:|
| 250 gold (a curse) | -0.78 ±0.35 | 94.1% | 18k |
| transform two cards (a curse) | -0.84 ±0.59 | 92.4% | 8,060 |

</details>

## Getting rid of it

97% of the runs that got it took it out again, on average 4 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Shop remove | 195k | 90% | 95.7% | 3.9 |
| An event | 8,092 | 4% | 94.2% | 3.8 |
| A campfire (or a card that removes) | 3,660 | 2% | 96.5% | 4.1 |
| A relic | 243 | 0% | 94.7% | 8.4 |
| Removed (how not recorded) | 1,782 | 1% | 94.3% | 4.5 |
| Never removed | 6,912 | 3% | 72.3% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/regret-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -0.63 ±0.10 | 185k |
| Omamori | -2.24 ±0.55 | 2,681 |
| Darkstone Periapt | -1.77 ±0.30 | 13k |
| Blue Candle | -2.76 ±0.36 | 8,802 |
| Medical Kit | -1.13 ±0.60 | 2,471 |
| Peace Pipe | -1.23 ±0.49 | 4,826 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/regret-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Darkstone Periapt | relic | +1.74 ±0.40 |
| Runic Pyramid | relic | +1.74 ±0.23 |
| Cursed Key | relic | +1.59 ±0.29 |
| Dead Branch | relic | +1.56 ±0.35 |
| Membership Card | relic | +1.43 ±0.29 |
| Dark Embrace | card | +1.32 ±0.24 |
| Pocketwatch | relic | +1.29 ±0.38 |
| Prayer Wheel | relic | +1.19 ±0.45 |

</details>

### Works against it

![Works against it](charts/regret-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Ectoplasm | relic | -11.38 ±3.71 |
| Velvet Choker | relic | -2.38 ±1.09 |
| Tiny Chest | relic | -1.75 ±0.65 |
| Regal Pillow | relic | -1.13 ±0.51 |
| Strike | card | -0.62 ±0.25 |
| Anger | card | -0.49 ±0.24 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.4 | 0.8 | -2.0 | 45k |
| The Guardian | 0.3 | 0.5 | -1.5 | 43k |
| Hexaghost | 0.7 | 1.5 | -1.5 | 44k |
| Bronze Automaton | 1.0 | 0.9 | +1.0 | 47k |
| The Champ | 0.5 | 0.5 | +0.8 | 47k |
| The Collector | 1.2 | 1.2 | +1.1 | 46k |
| Awakened One | 0.4 | 0.2 | +1.7 | 140k |
| Time Eater | 0.5 | 0.2 | +1.6 | 140k |
| Donu and Deca | 0.3 | 0.1 | +1.5 | 140k |

</details>

See also: [Neow: Drawback: a curse](../neow/drawback-a-curse.md)

[All curse guides](README.md)
