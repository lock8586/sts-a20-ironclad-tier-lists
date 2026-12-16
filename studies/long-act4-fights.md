# Which combos make the Act 4 fights long?

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Which two cards, two relics, or card and relic go with the longest Act 4 fights? Length is counted two ways: **cards played** and **turns**, over Spire Shield and Spear plus the Corrupt Heart. From 4.8M games of the Apotheosis AI that reached these fights. This is what goes together, not proof that the pair is the cause.

## Summary

- **It depends on what you count.** [Velvet Choker](../relics/velvet-choker.md) (6 cards a turn) means +3.6 turns but 12 fewer cards played: more turns, with less done in each.
- **Long both ways:** [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) adds +10.8 cards and +1.2 turns beyond the two on their own.
- **Most cards played:** runs with Bite (from the Vampires event) play 18 more, and it is in the longest pairs of cards.

|  | Cards played | Turns |
|---|---:|---:|
| Average win | 86.6 | 14.5 |
| "Long" means | 110+ (longest 11%) | 19+ (longest 12%) |
| Single item adding the most | Bite (+18.4) | [Velvet Choker](../relics/velvet-choker.md) (+3.6) |
| Single item taking the most away | [Velvet Choker](../relics/velvet-choker.md) (-11.9) | [Brimstone](../relics/brimstone.md) (-2.6) |
| Longest two cards | Bite + [Bloodletting](../cards/bloodletting.md) (110.5) | [Barricade](../cards/barricade.md) + Bite (18.6) |
| Longest card and relic | Blind + [Medical Kit](../relics/medical-kit.md) (103.7) | [Velvet Choker](../relics/velvet-choker.md) + [Entrench](../cards/entrench.md) (19.5) |
| Longest two relics | [Dead Branch](../relics/dead-branch.md) + [Ectoplasm](../relics/ectoplasm.md) (101.1) | [Velvet Choker](../relics/velvet-choker.md) + [Nilry's Codex](../relics/nilry-s-codex.md) (19.7) |
| Adds the most beyond its parts | [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) (+10.8) | [Barricade](../cards/barricade.md) + [Entrench](../cards/entrench.md) (+1.4) |

In brackets, over both fights: for a single item, how much longer than without it; for a longest pair, the length with both; in the last row, the extra beyond the two halves.

## Length in cards played

Cards played from hand in both fights together. Cards the game plays by itself are not counted.

### Longest pairs, in cards

Runs that beat the Heart. The column on the right is each half without the other: a pair is listed only if it takes at least 6 cards more than both. In order: two cards, then a card and a relic, then two relics.

![Longest pairs in cards](charts/long-act4-fights-cards-longest.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Pair | Cards, both | First without second | Second without first | Neither | More than adding up | Shield and Spear | Heart | 110+ cards | Lost in Act 4 | Heart cards when lost | Wins with both |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bite + [Bloodletting](../cards/bloodletting.md) | 110.5 ±0.4 | 101.6 | 90.0 | 84.4 | +3.2 ±0.5 | 43.7 | 66.8 | 45% | 2.6% | 43.0 | 17k |
| Bite + [Reckless Charge](../cards/reckless-charge.md) | 110.2 ±0.5 | 103.3 | 90.4 | 85.0 | +1.6 ±0.6 | 45.3 | 64.9 | 44% | 2.6% | 41.0 | 10k |
| Bite + [Rage](../cards/rage.md) | 110.1 ±0.5 | 103.5 | 91.5 | 85.2 | +0.3 ±0.6 | 44.5 | 65.6 | 44% | 3.5% | 39.9 | 9,261 |
| Bite + [Feed](../cards/feed.md) | 108.5 ±0.3 | 100.4 | 89.6 | 83.4 | +2.0 ±0.5 | 46.3 | 62.3 | 41% | 2.4% | 45.4 | 26k |
| [Feed](../cards/feed.md) + Jack of All Trades | 101.9 ±0.4 | 89.7 | 93.9 | 83.5 | +1.8 ±0.5 | 42.6 | 59.3 | 31% | 2.4% | 42.6 | 11k |
| Flash of Steel + Magnetism | 101.8 ±0.6 | 92.6 | 94.6 | 85.8 | +0.5 ±0.6 | 40.6 | 61.2 | 30% | 2.9% | 44.7 | 6,803 |
| Blind + [Medical Kit](../relics/medical-kit.md) | 103.7 ±0.7 | 94.0 | 94.4 | 86.0 | +1.3 ±0.7 | 41.5 | 62.2 | 35% | 1.9% | 45.3 | 5,434 |
| [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) | 103.0 ±0.1 | 88.7 | 86.8 | 83.3 | +10.8 ±0.1 | 44.8 | 58.1 | 34% | 0.4% | 46.1 | 166k |
| Flash of Steel + [Medical Kit](../relics/medical-kit.md) | 102.1 ±0.4 | 92.4 | 93.9 | 85.6 | +1.4 ±0.4 | 40.2 | 62.0 | 32% | 1.7% | 44.1 | 18k |
| [Rage](../cards/rage.md) + [Medical Kit](../relics/medical-kit.md) | 100.5 ±0.3 | 91.4 | 93.5 | 85.0 | +0.5 ±0.3 | 39.0 | 61.4 | 29% | 1.7% | 44.6 | 33k |
| [Feed](../cards/feed.md) + [Medical Kit](../relics/medical-kit.md) | 100.1 ±0.2 | 89.4 | 91.2 | 83.2 | +2.7 ±0.2 | 41.7 | 58.5 | 29% | 1.2% | 49.7 | 79k |
| [Reckless Charge](../cards/reckless-charge.md) + [Medical Kit](../relics/medical-kit.md) | 100.0 ±0.2 | 90.2 | 92.8 | 84.9 | +1.9 ±0.2 | 39.6 | 60.4 | 29% | 1.2% | 45.3 | 52k |
| [Dead Branch](../relics/dead-branch.md) + [Ectoplasm](../relics/ectoplasm.md) | 101.1 ±0.6 | 94.4 | 93.1 | 85.9 | -0.6 ±0.6 | 42.3 | 58.8 | 31% | 1.8% | 42.5 | 5,341 |
| [Fusion Hammer](../relics/fusion-hammer.md) + [Sozu](../relics/sozu.md) | 97.6 ±0.3 | 89.8 | 90.0 | 85.5 | +3.3 ±0.3 | 39.2 | 58.4 | 25% | 2.7% | 37.6 | 22k |
| [Cursed Key](../relics/cursed-key.md) + [Sozu](../relics/sozu.md) | 96.4 ±0.3 | 88.9 | 90.2 | 85.8 | +3.2 ±0.3 | 39.0 | 57.5 | 23% | 2.7% | 35.6 | 18k |

</details>

### Pairs that add more than their parts, in cards

The number is what the pair adds on top of the two halves added up. Only pairs that are long overall (92.6+ cards) are listed.

![Extra cards](charts/long-act4-fights-cards-more.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Pair | Cards, both | First without second | Second without first | Neither | More than adding up | Shield and Spear | Heart | 110+ cards | Lost in Act 4 | Heart cards when lost | Wins with both |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Feed](../cards/feed.md) + [Dead Branch](../relics/dead-branch.md) | 103.0 ±0.1 | 88.7 | 86.8 | 83.3 | +10.8 ±0.1 | 44.8 | 58.1 | 34% | 0.4% | 46.1 | 166k |
| [Body Slam](../cards/body-slam.md) + [Dead Branch](../relics/dead-branch.md) | 93.1 ±0.1 | 82.6 | 95.5 | 91.4 | +6.4 ±0.1 | 38.4 | 54.8 | 20% | 0.5% | 44.6 | 143k |
| [Power Through](../cards/power-through.md) + [Medical Kit](../relics/medical-kit.md) | 94.5 ±0.1 | 83.4 | 94.8 | 88.1 | +4.4 ±0.2 | 37.7 | 56.8 | 21% | 1.3% | 43.9 | 139k |
| [Busted Crown](../relics/busted-crown.md) + [Coffee Dripper](../relics/coffee-dripper.md) | 94.1 ±0.6 | 88.7 | 87.6 | 86.2 | +4.0 ±0.6 | 36.6 | 57.5 | 22% | 3.1% | 41.9 | 6,744 |
| [Second Wind](../cards/second-wind.md) + [Dead Branch](../relics/dead-branch.md) | 92.9 ±0.1 | 83.0 | 96.8 | 90.5 | +3.7 ±0.1 | 38.6 | 54.3 | 19% | 0.4% | 43.5 | 204k |
| [Barricade](../cards/barricade.md) + Bite | 104.2 ±0.5 | 83.0 | 104.9 | 87.4 | +3.7 ±0.6 | 44.7 | 59.5 | 36% | 3.2% | 37.7 | 9,714 |
| [Corruption](../cards/corruption.md) + [Dead Branch](../relics/dead-branch.md) | 94.2 ±0.1 | 83.3 | 94.8 | 87.5 | +3.6 ±0.1 | 39.7 | 54.5 | 20% | 0.2% | 43.3 | 180k |
| [Power Through](../cards/power-through.md) + [Dead Branch](../relics/dead-branch.md) | 94.1 ±0.1 | 83.5 | 94.8 | 87.7 | +3.4 ±0.1 | 39.1 | 55.0 | 21% | 0.6% | 43.9 | 123k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) + [Dead Branch](../relics/dead-branch.md) | 97.7 ±0.2 | 86.1 | 94.2 | 85.9 | +3.4 ±0.3 | 41.3 | 56.5 | 27% | 0.4% | 44.4 | 29k |
| [Barricade](../cards/barricade.md) + Magnetism | 94.5 ±0.5 | 83.0 | 95.6 | 87.5 | +3.3 ±0.5 | 39.8 | 54.7 | 22% | 2.2% | 33.9 | 11k |

</details>

## Length in turns

Turns in both fights together.

### Longest pairs, in turns

Runs that beat the Heart. The column on the right is each half without the other: a pair is listed only if it takes at least 1 turn more than both. In order: two cards, then pairs with Velvet Choker, then other pairs with a relic.

![Longest pairs in turns](charts/long-act4-fights-turns-longest.svg)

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

### Pairs that add more than their parts, in turns

The number is what the pair adds on top of the two halves added up. Only pairs that are long overall (15.5+ turns) are listed.

![Extra turns](charts/long-act4-fights-turns-more.svg)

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

- Runs that die in Act 4 have *shorter* Heart fights than wins (38 cards against 53, 6.4 turns against 9.5), because dying cuts the fight off. That is why the lists count wins only.
- 1.4% of all runs that reach these fights lose one. Among the longest pairs above it is 0.4% to 6.3%. The tables show it for every pair.

## The fights, and the single cards and relics

### In cards

| Fight | Average, wins | Half of wins take at most | 9 in 10 take at most | Average, losses |
|---|---:|---:|---:|---:|
| Spire Shield and Spear | 34.1 | 33 | 47 | 37.3 |
| Corrupt Heart | 52.5 | 51 | 69 | 37.9 |
| Both together | 86.6 | 84 | 111 | 72.9 |

A lost run counts only the fights it got to. Alone, these add the most:

| Card or relic | Cards with it | More than without it | Wins with it |
|---|---:|---:|---:|
| Bite | 104.8 | +18.4 | 47k |
| Jack of All Trades | 97.2 | +10.7 | 28k |
| Panacea | 96.5 | +9.9 | 16k |
| Magnetism | 95.4 | +8.9 | 62k |
| [Dead Branch](../relics/dead-branch.md) | 94.5 | +8.6 | 347k |
| [Medical Kit](../relics/medical-kit.md) | 94.6 | +8.4 | 207k |
| Deep Breath | 95.0 | +8.4 | 14k |
| Blind | 94.5 | +8.1 | 114k |

### In turns

| Fight | Average, wins | Half of wins take at most | 9 in 10 take at most | Average, losses |
|---|---:|---:|---:|---:|
| Spire Shield and Spear | 5.0 | 5 | 8 | 6.5 |
| Corrupt Heart | 9.5 | 9 | 12 | 6.4 |
| Both together | 14.5 | 14 | 19 | 12.5 |

A lost run counts only the fights it got to. Alone, these add the most:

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
- ± and the whiskers are 2 standard errors, about a 95% range. The extra cards or turns in the second lists show up in both halves of the games.
- The AI chose its cards and relics. A deck that wins slowly on purpose and a deck that just hits weakly both show up as long fights, and so does anything the AI picks more often with such decks. A deck that makes or draws many cheap cards plays more cards without the fight taking longer.
- 25,351 pairs were compared, so the top of a list is partly luck of which pairs happened to come out high.
- Code: [long_act4_study.py](../code/long_act4_study.py).
