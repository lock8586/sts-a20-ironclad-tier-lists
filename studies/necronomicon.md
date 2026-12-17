# Necronomicon: who takes it, and what changes

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

Necronomicon plays the first attack costing 2 or more a second time each turn, and puts a curse in your deck that cannot be removed. It comes from the Cursed Tome event, which hands out one of three books **at random**: Necronomicon, Enchiridion or Nilry's Codex. That makes a fair test: the runs offered each book were alike when they got there.

## The short answer

- **It is the weakest of the three books** for this AI.
- **The AI often leaves it behind:** it takes Necronomicon 56% of the time, and the other two books almost always. It skips it mostly when the run is already going well, or when the curse would get in the way.
- **Omamori is its best partner.** It blocks the curse, and then Necronomicon does as well as the other books.

![Win rate by book](charts/necronomicon-books.svg)

About 206,000 runs were offered each book. Runs that took Necronomicon won 93.9% of the time; similar runs that got another book won 95.8%. The biggest share of the extra losses is at the Heart.

## Why does the AI skip it?

![Take rate by big attacks](charts/necronomicon-take-attacks.svg)

"Big attacks" are the ones it can double: Bash, Blood for Blood, Bludgeon, Carnage, Clothesline, Fiend Fire, Hand of Greed, Heavy Blade, Immolate, Mind Blast, Perfected Strike, Reaper, Searing Blow, Sever Soul, Uppercut and Whirlwind.

<details>
<summary title="Show the tables">▦ Tables</summary>

| Big attacks in the deck | Takes it | Runs |
|---|---:|---:|
| 0-1 | 35% | 28,475 |
| 2 | 52% | 66,915 |
| 3 | 61% | 62,849 |
| 4 | 65% | 32,098 |
| 5 | 67% | 11,127 |
| 6+ | 70% | 4,055 |

| HP at the offer | Takes it |
|---|---:|
| under 50% | 78% |
| 50-75% | 67% |
| 75-90% | 58% |
| 90%+ | 43% |

</details>

It also leaves it more often with a strong exhaust or draw deck. How much holding each of these moves the chance it takes the book, in percentage points, with the rest of the run the same:

| Less likely to take it | Points | | More likely to take it | Points |
|---|---:|---|---|---:|
| Runic Pyramid | -27 | | Omamori | +11 |
| Fiend Fire | -22 | | Bludgeon | +10 |
| Dead Branch | -20 | | Reaper | +7 |
| Dark Embrace | -15 | | Uppercut | +7 |
| Offering | -11 | | Snecko Eye | +6 |

These are patterns in its choices, not reasons it gives. A simple model built on them matches 87% of its take-or-skip decisions.

## Relics and decks it works with

Heart win rate by the book offered, among runs already holding the thing. These include the runs that then skipped Necronomicon.

### Relics

| Held at the offer | Takes it | Offered Necronomicon | Offered another book | Difference | Runs |
|---|---:|---:|---:|---:|---:|
| All runs | 56% | 95.7% | 97.0% | -1.3 ±0.1 | 205,519 |
| Omamori | 69% | 96.6% | 96.6% | 0.0 ±0.4 | 15,521 |
| Du-Vu Doll | 55% | 97.7% | 97.8% | -0.1 ±0.5 | 5,378 |
| Darkstone Periapt | 68% | 95.3% | 95.6% | -0.3 ±0.6 | 7,307 |
| Snecko Eye | 86% | 97.2% | 97.7% | -0.5 ±0.3 | 13,795 |

### Cards

| Held at the offer | Takes it | Offered Necronomicon | Offered another book | Difference | Runs |
|---|---:|---:|---:|---:|---:|
| All runs | 56% | 95.7% | 97.0% | -1.3 ±0.1 | 205,519 |
| Reaper | 66% | 97.9% | 98.0% | -0.1 ±0.1 | 54,525 |
| Uppercut | 69% | 96.6% | 97.0% | -0.3 ±0.2 | 43,187 |
| Bludgeon | 72% | 96.3% | 96.6% | -0.3 ±0.4 | 12,376 |
| Whirlwind | 69% | 96.3% | 96.6% | -0.3 ±0.4 | 15,320 |
| Immolate | 69% | 95.8% | 96.3% | -0.5 ±0.3 | 23,467 |

A card being here means decks with it do nearly as well with Necronomicon as with another book. It does not show that the card is the cause.

## What the AI does differently after taking it

Runs that took it, against runs that got another book and looked like runs that would have taken it.

**It drafts more big attacks.** Pick rate when the card is offered:

| Card | Took Necronomicon | Another book |
|---|---:|---:|
| Uppercut | 49% | 28% |
| Sever Soul | 28% | 15% |
| Reaper | 78% | 65% |
| Carnage | 16% | 4% |
| Clothesline | 16% | 6% |
| Whirlwind | 7% | 1% |
| Second Wind | 85% | 80% |
| Pommel Strike | 27% | 32% |
| Body Slam | 28% | 37% |
| Fiend Fire | 16% | 26% |

**It removes different cards.** Removals per 100 runs:

| Removed | Took Necronomicon | Another book |
|---|---:|---:|
| Fiend Fire | 3.3 | 1.3 |
| Bash | 2.7 | 4.2 |
| Bludgeon | 1.4 | 2.8 |

**Fights and campfires:**

- Hallway fights end sooner: 5.0 turns against 5.5. Elites: 5.0 against 5.2.
- Boss fights cost more HP (after healing): 3.7 against 1.7.
- It upgrades a little less at campfires: 312 upgrades per 100 runs against 337. Why was not checked.

## Limits

- Everything is compared with getting a different book. Taking Necronomicon against taking nothing could not be tested: the AI always makes the same choice in the same spot.
- Difference = win rate offered Necronomicon minus offered another book. ± is about a 95% range. Many cards and relics were checked, so small effects can be luck.
- How the AI plays its cards inside a fight (which attack it doubles, whether it saves one) is not covered.
- One AI, playing without search.

Code: [necro_offers.py](../code/necro_offers.py), [necro_analyze.py](../code/necro_analyze.py).
