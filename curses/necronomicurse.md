# Curse: Necronomicurse

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/curses/necronomicurse.html)** · hover for exact numbers, sortable tables

[All curse guides](README.md) · A20 Ironclad · played by an AI, not a human

**Tier F** among the 12 curses, ranked 11 of 12 (1 = the worst). A Necronomicurse that arrives in Act 2 costs 2.28 Heart kills per 100 runs against similar runs with no curse at all. It was in 104k of the 5.0M games and was taken out in 0% of them.

**What the card does:** Unplayable, and it comes back if it is removed or exhausted. It comes with the relic Necronomicon.

## How much it costs

Heart kills per 100 runs against runs that had no curse, matched on floor, HP, deck size and gold when it arrived. [Method](../METHOD.md#curse-guides). ± = 2 standard errors. (Brackets) = that range includes zero.

![How much it costs](charts/necronomicurse-by-arrived-in.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived in | Wins per 100 | n runs |
|---|---:|---:|
| Any act | -2.28 ±0.12 | 104k |
| Act 2 | -2.28 ±0.12 | 104k |

</details>

## Where it comes from

The way it arrives decides what else came with it. Neow's curse options and the events below pay for it; the AI chooses those. Sources under 300 runs are left out; "other" is every arrival with no event on that floor (a card transform, a relic, or an event the data does not tie to it). A Neow curse option comes with a bonus (250 gold or a transform), so those runs start ahead of the no-curse runs, which is why that row is often above zero.

![Where it comes from](charts/necronomicurse-by-source.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Source | n runs | Share | Wins per 100 |
|---|---:|---:|---:|
| [Cursed Tome](../events/cursed-tome.md) | 104k | 100% | -2.28 ±0.12 |

</details>

## Worth taking for what comes with it?

Where an event offers it, runs that took the curse against runs that visited the same event and did not, matched on act, HP, deck size and gold. This is the curse **and** its reward together, and the choice is the AI's.

![Worth taking for what comes with it?](charts/necronomicurse-by-event.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Event | What came with it | Wins per 100 | Took it | Declined |
|---|---:|---:|---:|---:|
| [Cursed Tome](../events/cursed-tome.md) | -21 HP, Necronomicon | -2.89 ±0.13 | 104k | 554k |

</details>

## Getting rid of it

0% of the runs that got it took it out again, on average 6 floors later. Heart kills here are the raw rate of each group, not matched: runs that never remove it include the runs that died first, so a low number there is partly the cost of dying, not of the card.

<details>
<summary title="Show the table">▦ Table</summary>

| Left the deck by | n runs | Share | Heart kills | Floors until removed |
|---|---:|---:|---:|---:|
| Never removed | 104k | 100% | 93.7% | – |

</details>

## Relics that blunt it

Omamori cancels the first two curses a run would get, so a run still gets this card with it only once those charges are spent. Darkstone Periapt, Blue Candle, Medical Kit and Peace Pipe change what a curse costs or how it is removed. Held when it arrived; the first of the five (in that order) is shown.

![Relics that blunt it](charts/necronomicurse-by-held-when-it-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Held when it arrived | Wins per 100 | n runs |
|---|---:|---:|
| None of these | -2.24 ±0.13 | 90k |
| Omamori | -5.67 ±2.05 | 368 |
| Darkstone Periapt | -1.76 ±0.58 | 4,587 |
| Blue Candle | -2.88 ±0.54 | 5,177 |
| Medical Kit | -3.55 ±1.30 | 913 |
| Peace Pipe | -2.49 ±0.81 | 2,526 |

</details>

## What it works with and against

Cards, relics and potions held when the curse arrived (Acts 1 to 3). Each number is how much better runs holding the item did than runs without it, **minus** the same gap in runs with no curse, so an item that is simply good everywhere cancels out. Only items at least 4 standard errors from zero are shown. These are leads, not tests: holding an item is the AI's choice.

### Works with it

![Works with it](charts/necronomicurse-by-item.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Cursed Key | relic | +7.39 ±0.72 |
| Reaper | card | +3.39 ±0.28 |
| Snecko Eye | relic | +2.78 ±0.39 |
| Darkstone Periapt | relic | +2.61 ±0.73 |
| Uppercut | card | +2.46 ±0.32 |
| Whirlwind | card | +2.11 ±0.47 |
| Bludgeon | card | +2.10 ±0.51 |
| Perfected Strike | card | +2.09 ±0.91 |

</details>

### Works against it

![Works against it](charts/necronomicurse-by-item-works-against-it.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Item | Kind | Wins per 100 |
|---|---:|---:|
| Fiend Fire | card | -2.31 ±0.50 |
| Rampage | card | -1.89 ±0.77 |
| Body Slam | card | -1.72 ±0.40 |
| Dark Embrace | card | -1.04 ±0.34 |
| Bloodletting | card | -0.95 ±0.46 |
| Armaments | card | -0.89 ±0.31 |
| Pommel Strike | card | -0.84 ±0.31 |
| Anger | card | -0.71 ±0.34 |

</details>

## Against the bosses

Boss fights fought while holding it, against boss fights in runs that never had a curse. Runs that picked up a curse are not the same runs as those that never did, so read the gap as a flag, not as the curse's own damage.

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Deaths per 100 fights | No curse | HP lost vs no curse | n fights |
|---|---:|---:|---:|---:|
| Slime Boss | 0.0 | 0.8 | -10.3 | 8,866 |
| The Guardian | 0.0 | 0.5 | -9.2 | 8,941 |
| Hexaghost | 0.0 | 1.5 | -10.2 | 8,951 |
| Bronze Automaton | 1.0 | 0.9 | +4.5 | 34k |
| The Champ | 0.8 | 0.5 | +3.8 | 33k |
| The Collector | 1.4 | 1.2 | +4.1 | 35k |
| Awakened One | 0.5 | 0.2 | +6.0 | 67k |
| Time Eater | 0.5 | 0.2 | +5.0 | 67k |
| Donu and Deca | 0.3 | 0.1 | +4.9 | 67k |

</details>

See also: [Necronomicon: who takes it, and what changes](../studies/necronomicon.md)

[All curse guides](README.md)
