# How does the AI think about deck size?

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All studies](README.md) · [Main page](../README.md)

For the Ascension 20 Ironclad AI, from its 5,000,000 published games.

## Short answer

- **It minds bad cards much more than it minds size.** Telling its network the deck is 5 cards bigger barely moves its win estimate (+0.1 points per 100). Adding one real Strike does (-1.6), and three do much more (-5.7).
- **The biggest movers are a few relics and Corruption.** Prayer Wheel (+5.4 cards), Corruption (+3.0), Peace Pipe (-2.9) and Toxic Egg (+2.6) each do more than any ? room event or act boss.
- **A bigger deck does not mean more skipping.** Late in the game, on the same floor, the AI skips *less* with a bigger deck.

## How big is a winning deck?

Final deck size in the 4,684,830 runs that killed the Heart.

![Deck size of winning runs](charts/deck-size-winners.svg)

It shows where winning decks end up, not which size wins most: runs that die early have had less time to add cards.

## What the network thinks

We took real positions from the games, changed the deck, and asked the network again. No new games were played.

| Change | Skips the card | Win estimate |
|---|---|---|
| Nothing | 17.4% | |
| Told 5 cards bigger | 18.6% | +0.1 |
| Told 5 cards smaller | 16.2% | -0.1 |
| One more Strike | 16.7% | -1.6 |
| Three more Strikes | 15.2% | -5.7 |
| One Strike fewer | +0.8 points | +1.5 |

Deck size is one of the things the network is told, and it does use it: told the deck is bigger, it skips a little more. Real Strikes do the opposite. With more of them it skips *less*. Our guess is that it wants new cards to water them down. The rows marked Told change only the number the network sees, not the cards. Win estimates are changes in points per 100. The last row only covers decks that still had a Strike, so it shows the change instead of the chance.

## What it does

**Card rewards skipped**, by deck size, on the same floor:

| Floor | 10-14 cards | 15-19 | 20-24 | 25-29 | 30-34 |
|---|---|---|---|---|---|
| 13 | 7% | 8% | 10% | – | – |
| 27 | – | 18% | 17% | 16% | 19% |
| 45 | – | 42% | 37% | 32% | 29% |

Across a whole run bigger decks skip far more, but mostly because they are later in the game. On one floor the pattern is mixed early and turns around late. A deck that is big at floor 45 is a deck that kept finding cards it wanted.

**Card removal bought**, when the shop visit could afford it:

| Floor | 10-14 cards | 15-19 | 20-24 | 25-29 | 30-34 |
|---|---|---|---|---|---|
| 13 | 59% | 67% | 72% | – | – |
| 27 | – | 58% | 63% | 68% | – |
| 45 | – | 52% | 55% | 56% | 59% |

Up to Act 2 a bigger deck buys removal more often. By floor 45 the difference is small.

## What changes deck size

Which relics, cards and events turn up is mostly luck. So we compare runs that were offered something with runs at the same floor and deck size that were offered something else, then scale by how often the offer ends with the AI getting it. Each bar is the change in the number of cards at floor 50 (the Act 3 boss). Hover on the web page for cards added and removed.

### Relics from elites and chests (Act 1)

![Relics](charts/deck-size-relics.svg)

### Boss relics after Act 1

![Boss relics](charts/deck-size-bosses.svg)

### Cards offered in Act 1, per copy

![Cards](charts/deck-size-cards.svg)

Only cards the AI ends up with at least 4 times in 10 are shown, and boss relics likewise. A card it takes rarely cannot be measured well this way. Decks with Corruption end about 3 cards bigger, far more than the card itself.

### ? room events

![Events](charts/deck-size-events.svg)

### Bosses

Act bosses matter little. The most is the Act 1 boss: with The Guardian the deck ends -0.4 cards, Hexaghost +0.1, Slime Boss +0.3.

## How much to trust this

- The changed positions are questions to the network, not tests of what wins. A deck size that disagrees with the cards never happens in a real game.
- The two tables under "What it does" compare different decks, so they show habits, not cause.
- The charts compare runs by what they were offered. That is close to a fair test for relics and events. For cards, being offered one also means not being offered some other card. A card the AI never takes still shows about +0.05, so allow for an error of roughly 0.15 cards on the card chart.
- Only runs that reached floor 50 are counted. What was offered changed that share by at most 3 points for anything charted.

Code: [deck_size_study.py](../code/deck_size_study.py), with the data passes in [code/deck-size](../code/deck-size/).
