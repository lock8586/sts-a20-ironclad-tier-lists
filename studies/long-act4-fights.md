# Which combos make the Act 4 fights long?

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Which two cards, two relics, or card and relic go with the longest Act 4 fights, counted in turns? From 4.8M games of the Apotheosis AI that reached Spire Shield and Spear. This is what goes together, not proof that the pair is the cause.

## The short answer

- **[Velvet Choker](../relics/velvet-choker.md) is the big one.** Runs holding it take +3.6 turns across the two fights (it allows only 6 cards a turn). The longest pairs with a relic nearly all include it.
- **Longest two cards:** [Barricade](../cards/barricade.md) + Bite (18.6 turns), [Barricade](../cards/barricade.md) + Hand of Greed (18.6 turns), [Barricade](../cards/barricade.md) + Magnetism (18.0 turns).
- **Most more than the sum of its parts:** [Barricade](../cards/barricade.md) + [Entrench](../cards/entrench.md) (+1.4), [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) (+1.2), [Barricade](../cards/barricade.md) + Bite (+1.0).
- An average win takes 14.5 turns over both fights. **Long** here means 19 or more, about the longest 12% of wins.

## The longest pairs

Turns in both fights together, in runs that beat the Heart. The column on the right is each half without the other: a pair is listed only if it takes at least 1 turn longer than both. Top six of two cards, then of pairs with Velvet Choker, then of other pairs with a relic.

![Longest pairs](charts/long-act4-fights-longest.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Pair | Turns, both | First without second | Second without first | Neither | More than adding up | Shield and Spear | Heart | 19+ turns | Lost in Act 4 | Heart turns when lost | Wins with both |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Barricade](../cards/barricade.md) + Bite | 18.6 ±0.1 | 16.1 | 15.5 | 14.0 | +1.0 ±0.1 | 7.2 | 11.4 | 46% | 3.2% | 6.7 | 9,714 |
| [Barricade](../cards/barricade.md) + Hand of Greed | 18.6 ±0.1 | 16.1 | 15.6 | 14.0 | +0.9 ±0.1 | 7.1 | 11.5 | 49% | 0.8% | 6.2 | 11k |
| [Barricade](../cards/barricade.md) + Magnetism | 18.0 ±0.1 | 16.1 | 15.3 | 14.0 | +0.6 ±0.1 | 6.6 | 11.4 | 43% | 2.2% | 6.2 | 11k |
| [Entrench](../cards/entrench.md) + Hand of Greed | 17.7 ±0.1 | 15.7 | 16.2 | 14.4 | +0.2 ±0.1 | 6.6 | 11.1 | 40% | 1.0% | 7.0 | 5,260 |
| [Barricade](../cards/barricade.md) + [Entrench](../cards/entrench.md) | 17.5 ±0.0 | 15.8 | 14.3 | 14.0 | +1.4 ±0.0 | 5.7 | 11.8 | 39% | 1.5% | 6.2 | 217k |
| Apparition + [Entrench](../cards/entrench.md) | 17.0 ±0.1 | 15.0 | 15.7 | 14.4 | +0.7 ±0.1 | 6.0 | 11.0 | 35% | 2.9% | 6.7 | 12k |
| [Velvet Choker](../relics/velvet-choker.md) + [Nilry's Codex](../relics/nilry-s-codex.md) | 19.7 ±0.1 | 17.9 | 15.8 | 14.3 | +0.3 ±0.1 | 7.8 | 11.9 | 59% | 1.7% | 7.8 | 6,074 |
| [Velvet Choker](../relics/velvet-choker.md) + [Entrench](../cards/entrench.md) | 19.5 ±0.1 | 17.7 | 15.5 | 14.3 | +0.5 ±0.1 | 7.6 | 11.9 | 58% | 3.3% | 7.2 | 22k |
| [Velvet Choker](../relics/velvet-choker.md) + [Dead Branch](../relics/dead-branch.md) | 19.2 ±0.1 | 17.9 | 15.1 | 14.4 | +0.6 ±0.1 | 7.8 | 11.4 | 54% | 2.1% | 7.8 | 8,946 |
| [Velvet Choker](../relics/velvet-choker.md) + [Barricade](../cards/barricade.md) | 19.2 ±0.0 | 17.3 | 16.0 | 13.9 | -0.2 ±0.0 | 7.5 | 11.7 | 55% | 2.7% | 7.0 | 49k |
| [Velvet Choker](../relics/velvet-choker.md) + [Feed](../cards/feed.md) | 18.6 ±0.0 | 17.3 | 15.0 | 13.9 | +0.2 ±0.0 | 7.7 | 10.8 | 47% | 2.3% | 8.0 | 73k |
| [Barricade](../cards/barricade.md) + [Nilry's Codex](../relics/nilry-s-codex.md) | 17.9 ±0.0 | 16.1 | 15.4 | 14.0 | +0.4 ±0.0 | 5.9 | 12.0 | 41% | 0.8% | 6.1 | 42k |
| [Entrench](../cards/entrench.md) + [Nilry's Codex](../relics/nilry-s-codex.md) | 16.8 ±0.1 | 15.7 | 15.8 | 14.3 | -0.3 ±0.1 | 5.4 | 11.4 | 33% | 1.0% | 6.4 | 17k |
| [Calipers](../relics/calipers.md) + [Nilry's Codex](../relics/nilry-s-codex.md) | 16.8 ±0.1 | 15.2 | 15.8 | 14.4 | +0.2 ±0.1 | 5.5 | 11.3 | 32% | 0.6% | 6.1 | 15k |
| [Entrench](../cards/entrench.md) + [Calipers](../relics/calipers.md) | 16.8 ±0.0 | 15.5 | 14.9 | 14.3 | +0.7 ±0.0 | 5.4 | 11.4 | 33% | 1.3% | 6.8 | 74k |
| [Entrench](../cards/entrench.md) + [Ectoplasm](../relics/ectoplasm.md) | 16.8 ±0.1 | 15.7 | 15.3 | 14.4 | +0.2 ±0.1 | 6.0 | 10.7 | 32% | 6.3% | 6.3 | 6,926 |
| [Feed](../cards/feed.md) + [Nilry's Codex](../relics/nilry-s-codex.md) | 16.7 ±0.0 | 15.0 | 15.3 | 13.9 | +0.3 ±0.0 | 6.1 | 10.6 | 30% | 0.5% | 7.4 | 93k |

</details>

## Pairs that add more than their parts

If one card adds 2 turns and another adds 1, you would expect 3 together. These add more than that: the number is the extra. Only pairs that are long overall (15.5+ turns) are listed.

![Pairs that add more than their parts](charts/long-act4-fights-more.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Pair | Turns, both | First without second | Second without first | Neither | More than adding up | Shield and Spear | Heart | 19+ turns | Lost in Act 4 | Heart turns when lost | Wins with both |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Barricade](../cards/barricade.md) + [Entrench](../cards/entrench.md) | 17.5 ±0.0 | 15.8 | 14.3 | 14.0 | +1.4 ±0.0 | 5.7 | 11.8 | 39% | 1.5% | 6.2 | 217k |
| [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) | 16.3 ±0.0 | 15.0 | 14.1 | 14.0 | +1.2 ±0.0 | 5.9 | 10.4 | 28% | 0.4% | 7.3 | 166k |
| [Barricade](../cards/barricade.md) + Bite | 18.6 ±0.1 | 16.1 | 15.5 | 14.0 | +1.0 ±0.1 | 7.2 | 11.4 | 46% | 3.2% | 6.7 | 9,714 |
| [Feel No Pain](../cards/feel-no-pain.md) + [Dead Branch](../relics/dead-branch.md) | 15.7 ±0.0 | 14.7 | 13.8 | 13.8 | +1.0 ±0.0 | 5.0 | 10.7 | 22% | 0.3% | 7.0 | 253k |
| [Velvet Choker](../relics/velvet-choker.md) + [Dark Embrace](../cards/dark-embrace.md) | 17.7 ±0.0 | 18.5 | 13.9 | 15.5 | +0.9 ±0.0 | 7.0 | 10.7 | 37% | 2.8% | 7.2 | 86k |
| [Velvet Choker](../relics/velvet-choker.md) + [Bloodletting](../cards/bloodletting.md) | 18.2 ±0.1 | 18.0 | 14.0 | 14.7 | +0.9 ±0.1 | 7.4 | 10.8 | 43% | 3.5% | 7.4 | 9,428 |
| [Barricade](../cards/barricade.md) + Hand of Greed | 18.6 ±0.1 | 16.1 | 15.6 | 14.0 | +0.9 ±0.1 | 7.1 | 11.5 | 49% | 0.8% | 6.2 | 11k |
| [Velvet Choker](../relics/velvet-choker.md) + [Corruption](../cards/corruption.md) | 17.6 ±0.0 | 18.1 | 13.6 | 14.9 | +0.8 ±0.0 | 7.1 | 10.6 | 35% | 3.2% | 7.3 | 33k |
| [Velvet Choker](../relics/velvet-choker.md) + [Pandora's Box](../relics/pandora-s-box.md) | 18.3 ±0.1 | 18.0 | 14.1 | 14.5 | +0.7 ±0.1 | 7.4 | 10.9 | 45% | 3.4% | 7.3 | 12k |
| [Entrench](../cards/entrench.md) + [Calipers](../relics/calipers.md) | 16.8 ±0.0 | 15.5 | 14.9 | 14.3 | +0.7 ±0.0 | 5.4 | 11.4 | 33% | 1.3% | 6.8 | 74k |

</details>

## Long does not mean losing

- Runs that die in Act 4 have *shorter* Heart fights (6.4 turns against 9.5 in wins), because dying cuts the fight off. That is why the lists above count wins only.
- 1.4% of all runs that reach these fights lose one. Among the pairs under *The longest pairs* it is 0.5% to 6.3% (highest: [Entrench](../cards/entrench.md) + [Ectoplasm](../relics/ectoplasm.md)). The tables show it for every pair.

## The turns, and the single cards and relics

| Fight | Average, wins | Half of wins take at most | 9 in 10 take at most | Average, losses |
|---|---:|---:|---:|---:|
| Spire Shield and Spear | 5.0 | 5 | 8 | 6.5 |
| Corrupt Heart | 9.5 | 9 | 12 | 6.4 |
| Both together | 14.5 | 14 | 19 | 12.9 |

A lost run counts only the fights it got to. Alone, these add the most turns:

| Card or relic | Turns with it | More than without it | Wins with it |
|---|---:|---:|---:|
| [Velvet Choker](../relics/velvet-choker.md) | 18.0 | +3.6 | 138k |
| [Barricade](../cards/barricade.md) | 16.2 | +2.1 | 1.1M |
| Hand of Greed | 16.4 | +1.9 | 43k |
| Bite | 16.1 | +1.6 | 47k |
| [Nilry's Codex](../relics/nilry-s-codex.md) | 15.9 | +1.5 | 201k |
| [Entrench](../cards/entrench.md) | 15.7 | +1.3 | 494k |
| Magnetism | 15.8 | +1.3 | 62k |
| [Feed](../cards/feed.md) | 15.1 | +1.1 | 2.3M |

## How this was counted

- Cards and relics are the ones held on entering Act 4. Upgraded and plain copies count as one card, and a second copy changes nothing.
- A pair needs 5,000 wins with both, and 5,000 with each without the other.
- ± and the whiskers are 2 standard errors, about a 95% range. The extra turns in the second list show up in both halves of the games.
- The AI chose its cards and relics. A deck that wins slowly on purpose and a deck that just hits weakly both show up as long fights, and so does anything the AI picks more often with such decks.
- 25,351 pairs were compared, so the top of a list is partly luck of which pairs happened to come out high.
- Code: [long_act4_study.py](../code/long_act4_study.py).
