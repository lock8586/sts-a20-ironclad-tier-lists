# How the AI picks its path: A20 Ironclad

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[Main page](../README.md) · A20 Ironclad · played by an AI, not a human

What the Apotheosis network does at every fork in the map, from 500,000 of its games (9,904,989 forks, Acts 1 to 3). It shows what a strong AI **prefers**, not which route wins more.

## The short answer

- **It reads the whole route, not just the next room.** Knowing only the next room, its pick can be named 56% of the time; with everything the routes hold beyond it, 73%.
- **It hunts elites early and cools on them later:** an elite over a hallway fight 82% in Act 1, 66% in Act 2, 56% in Act 3.
- **? rooms turn around after Act 1:** a ? over a hallway fight 40% in Act 1, 57% in Act 2, 57% in Act 3.
- **A short points system names its pick 68% of the time** ([below](#a-points-system)).

## Contents

1. [The next room](#the-next-room)
2. [HP and gold](#hp-and-gold)
3. [Looking further ahead](#looking-further-ahead)
4. [Three rooms at once](#three-rooms-at-once)
5. [The act boss](#the-act-boss)
6. [What you are holding](#what-you-are-holding)
7. [? rooms and events](#-rooms-and-events)
8. [A points system](#a-points-system)
9. [How this was counted](#how-this-was-counted)

## The next room

When both are one step away, how strongly does it lean to the first? 50% is no preference. The burning elite holds the emerald key, which it needs to reach Act 4: by Act 3 it takes it every time it can.

![First choice over second](charts/next-room.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fork | Act 1 | Act 2 | Act 3 |
|---|---:|---:|---:|
| Elite over hallway fight | 82% | 66% | 56% |
| Elite over ? | 86% | 65% | 54% |
| Elite over campfire | 48% | 43% | 46% |
| Elite over shop | 69% | 47% | 44% |
| ? over hallway fight | 40% | 57% | 57% |
| ? over campfire | 21% | 39% | 45% |
| ? over shop | 32% | 26% | 32% |
| Hallway fight over campfire | 28% | 38% | 42% |
| Hallway fight over shop | 37% | 24% | 30% |
| Campfire over shop | 57% | 42% | 44% |
| Burning elite over hallway fight | 79% | 71% | 100% |
| Burning elite over ? | 82% | 70% | 100% |
| Burning elite over campfire | 42% | 46% | 100% |
| Burning elite over shop | 69% | 58% | 100% |

</details>

## HP and gold

HP is what you have when you choose: low is under 40%, high is 70% or more.

![Elites by HP, Act 1](charts/elite-hp-act1.svg)

![Elites by HP, Act 2](charts/elite-hp-act2.svg)

![Elites by HP, Act 3](charts/elite-hp-act3.svg)

![Campfires by HP, Act 1](charts/campfire-hp-act1.svg)

![Campfires by HP, Act 2](charts/campfire-hp-act2.svg)

![Campfires by HP, Act 3](charts/campfire-hp-act3.svg)

![Shops by gold, Act 1](charts/shop-gold-act1.svg)

![Shops by gold, Act 2](charts/shop-gold-act2.svg)

![Shops by gold, Act 3](charts/shop-gold-act3.svg)

## Looking further ahead

Two choices start with the **same** room. What makes it take one road over the other? Here both start with a hallway fight:

![Share going to the road with…](charts/ahead.svg)

Across every fork, how often its pick can be named, adding one kind of information at a time (a small model, tested on games it never saw):

![What it takes to name its pick](charts/what-matters.svg)

## Three rooms at once

Every run of the next three rooms, ranked by how it fares against every other run it was offered beside. A score of 80 means it gets 80% against a typical run. The full list is in [three-rooms.csv](three-rooms.csv). Act 3 leaves out the burning elite, which it goes to for the key.

**Act 1**

| Most wanted | Score |
|---|---:|
| Campfire → Burning elite → Campfire | 95 |
| Campfire → Elite → Campfire | 95 |
| Elite → Shop → Campfire | 92 |
| Elite → Campfire → Elite | 92 |
| Burning elite → Hallway → Campfire | 91 |
| Campfire → Elite → Hallway | 90 |
| Treasure → Campfire → Elite | 89 |
| Shop → Campfire → Elite | 88 |

| Least wanted | Score |
|---|---:|
| ? → ? → Treasure | 9 |
| ? → Campfire | 10 |
| ? → Hallway → Treasure | 10 |
| ? → ? → ? | 11 |
| ? → Treasure → ? | 12 |
| Hallway → ? → Treasure | 12 |
| ? → Treasure → Hallway | 13 |
| Hallway → ? → ? | 14 |

**Act 2**

| Most wanted | Score |
|---|---:|
| Treasure → Campfire → Elite | 81 |
| Shop → Campfire → Elite | 77 |
| Treasure → Elite → Campfire | 72 |
| Burning elite → Hallway → Campfire | 71 |
| Treasure → Shop → Hallway | 71 |
| Shop → Elite → Campfire | 70 |
| Treasure → Elite → ? | 67 |
| Elite → Shop → Campfire | 67 |

| Least wanted | Score |
|---|---:|
| Hallway → Hallway → Hallway | 12 |
| Hallway → Campfire | 17 |
| Hallway → Hallway → ? | 19 |
| Hallway → ? → Hallway | 21 |
| Hallway → Hallway → Elite | 21 |
| Hallway → ? → Elite | 22 |
| ? → Hallway → Hallway | 22 |
| ? → Campfire | 22 |

**Act 3**

| Most wanted | Score |
|---|---:|
| Shop → Campfire → Elite | 74 |
| Shop → Elite → Campfire | 72 |
| Shop → ? → ? | 71 |
| Shop → Elite → ? | 70 |
| Elite → ? → Elite | 69 |
| Shop → Elite → Hallway | 69 |
| Shop → Hallway → ? | 67 |
| Elite → Hallway → Elite | 67 |

| Least wanted | Score |
|---|---:|
| Hallway → Hallway → Hallway | 23 |
| Hallway → Hallway → ? | 31 |
| Treasure → Hallway → Hallway | 32 |
| Hallway → ? → Hallway | 33 |
| Hallway → Hallway → Campfire | 34 |
| Hallway → Hallway → Treasure | 34 |
| ? → Hallway → Hallway | 35 |
| Hallway → Treasure → Hallway | 36 |

## The act boss

The boss changes little. No fork between these rooms moves by more than 5 points from one boss to another. The widest gaps:

![Act 1 by boss](charts/boss-act1.svg)

![Act 2 by boss](charts/boss-act2.svg)

![Act 3 by boss](charts/boss-act3.svg)

## What you are holding

How far each relic, card or potion goes with leaning toward a room, compared with forks without it at the same act, HP and height. These go together; they do not show that one causes the other.

**Elites**

| Goes toward them with | Percentage points |
|---|---:|
| Brimstone | +13.6 |
| Ectoplasm | +13.0 |
| Necronomicurse | +12.8 |
| Necronomicon | +12.7 |
| Jack of All Trades | +11.2 |
| Fusion Hammer | +11.1 |
| Busted Crown | +10.7 |
| Medical Kit | +10.7 |

| Goes away from them with | Percentage points |
|---|---:|
| Prayer Wheel | -16.1 |
| Regret | -13.4 |
| Runic Pyramid | -12.1 |
| Doubt | -9.4 |
| Second Wind | -9.3 |
| Smoke Bomb | -8.7 |
| Feed | -8.6 |
| Feel No Pain | -8.2 |

**Campfires**

| Goes toward them with | Percentage points |
|---|---:|
| Peace Pipe | +11.7 |
| Pandora's Box | +9.0 |
| Runic Cube | +7.1 |
| Second Wind | +6.7 |
| Shovel | +6.5 |
| Feel No Pain | +5.8 |
| Body Slam | +5.2 |
| Bloodletting | +5.0 |

| Goes away from them with | Percentage points |
|---|---:|
| Fusion Hammer | -23.1 |
| Snecko Eye | -11.0 |
| Wing Boots | -10.3 |
| Brimstone | -9.3 |
| Bite | -9.0 |
| Necronomicon | -7.5 |
| Necronomicurse | -7.4 |
| Pain | -6.7 |

**Shops**

| Goes toward them with | Percentage points |
|---|---:|
| Doubt | +30.8 |
| Regret | +30.6 |
| Pain | +17.5 |
| Old Coin | +11.9 |
| Hand of Greed | +10.0 |
| Injury | +9.8 |
| Smiling Mask | +9.6 |
| Writhe | +9.4 |

| Goes away from them with | Percentage points |
|---|---:|
| Ectoplasm | -29.9 |
| Wing Boots | -13.0 |
| Dolly's Mirror | -7.7 |
| Orrery | -7.1 |
| Clockwork Souvenir | -6.9 |
| Medical Kit | -6.8 |
| Toolbox | -6.1 |
| The Abacus | -6.1 |

## ? rooms and events

Where it leans to a ? over the other room is in the [next room](#the-next-room) grid above. When it took one, this is what was inside:

| Inside the ? | Act 1 | Act 2 | Act 3 |
|---|---:|---:|---:|
| An event | 74% | 70% | 70% |
| A fight | 17% | 18% | 18% |
| A shop | 5% | 6% | 6% |
| Treasure | 4% | 5% | 6% |

Which events turned up, as a share of the events in that act. What it presses in each is in the [event guides](../events/README.md).

<details>
<summary>Act 1 events</summary>

| Event | Share |
|---|---:|
| Golden Idol | 8.4% |
| Living Wall | 8.4% |
| Scrap Ooze | 7.6% |
| Wing Statue | 7.6% |
| Big Fish | 7.6% |
| Shining Light | 7.6% |
| World of Goop | 7.6% |
| The Ssssserpent | 7.5% |
| The Cleric | 6.8% |
| Dead Adventurer | 2.9% |
| Mushrooms | 2.9% |
| Match and Keep! | 2.3% |
| Face Trader | 2.2% |
| Upgrade Shrine | 2.2% |
| Bonfire Spirits | 2.2% |
| Purifier | 2.1% |
| Transmogrifier | 2.1% |
| Ominous Forge | 2.1% |
| We Meet Again! | 2.0% |
| Wheel of Change | 2.0% |
| Golden Shrine | 1.9% |
| Lab | 1.9% |
| The Woman in Blue | 1.9% |
| The Divine Fountain | 0.1% |

</details>

<details>
<summary>Act 2 events</summary>

| Event | Share |
|---|---:|
| Cursed Tome | 6.3% |
| Augmenter | 6.2% |
| Forgotten Altar | 6.2% |
| Vampires(?) | 6.2% |
| Pleading Vagrant | 6.2% |
| Ancient Writing | 6.2% |
| Masked Bandits | 6.2% |
| The Nest | 6.2% |
| The Library | 6.1% |
| Council of Ghosts | 6.1% |
| The Mausoleum | 6.1% |
| Old Beggar | 4.9% |
| The Colosseum | 2.1% |
| Wheel of Change | 1.6% |
| Duplicator | 1.6% |
| Match and Keep! | 1.6% |
| N'loth | 1.5% |
| Upgrade Shrine | 1.5% |
| Golden Shrine | 1.5% |
| Purifier | 1.5% |
| Bonfire Spirits | 1.5% |
| Transmogrifier | 1.5% |
| Ominous Forge | 1.5% |
| Knowing Skull | 1.5% |
| Face Trader | 1.5% |
| We Meet Again! | 1.5% |
| Lab | 1.5% |
| The Joust | 1.3% |
| The Woman in Blue | 1.2% |
| Designer In-Spire | 1.2% |
| The Divine Fountain | 0.0% |

</details>

<details>
<summary>Act 3 events</summary>

| Event | Share |
|---|---:|
| Winding Halls | 12.5% |
| Tomb of Lord Red Mask | 12.5% |
| Falling | 12.5% |
| Sensory Stone | 12.5% |
| Mind Bloom | 12.4% |
| Mysterious Sphere | 12.3% |
| Wheel of Change | 1.9% |
| Golden Shrine | 1.9% |
| Transmogrifier | 1.9% |
| Match and Keep! | 1.9% |
| Secret Portal | 1.8% |
| Purifier | 1.8% |
| Upgrade Shrine | 1.8% |
| Duplicator | 1.8% |
| Bonfire Spirits | 1.8% |
| Lab | 1.7% |
| Ominous Forge | 1.7% |
| We Meet Again! | 1.7% |
| The Woman in Blue | 1.6% |
| Designer In-Spire | 1.5% |
| The Moai Head | 0.2% |
| The Divine Fountain | 0.1% |

</details>

## A points system

At a fork, score each choice and take the highest: points for its first room, plus points for what the routes from that room to the boss hold.

| Points for | Act 1 | Act 2 | Act 3 |
|---|---:|---:|---:|
| Next room: hallway fight | 0 | 0 | 0 |
| Next room: elite | +0.5 | +0.25 | -0.5 |
| Next room: burning elite | +0.25 | +0.5 | +5.25 |
| Next room: campfire | +0.75 | +0.25 | +0.25 |
| Next room: shop | 0 | +0.25 | +0.25 |
| Next room: treasure | +0.25 | +0.25 | +0.75 |
| Next room: ? | -0.5 | 0 | 0 |
| Per elite on the route with the most elites | +1 | +0.5 | +0.75 |
| Per elite on the route with the fewest (unavoidable) | 0 | -0.5 | 0 |
| Per campfire on the route with the most campfires | +0.25 | 0 | 0 |
| Per shop on the route with the most shops | +0.75 | +1 | +0.75 |
| Per unavoidable hallway fight | 0 | -0.25 | -0.25 |
| Per campfire on the best route that also has an elite | +0.75 | +0.25 | 0 |

It names the AI's pick 68% of the time. A coin flip gets 45%, the best fixed order of rooms 58%, and the small model with everything 77%.

## How this was counted

- 500,000 of the 5,000,000 published games, replayed so that the whole map and the roads not taken are known.
- "Over" is the network's own probability on one choice against the other, when a fork offered both. The games were played by taking its top choice, with no search.
- Roads follow the drawn lines. Wing Boots jumps count as choices but not further ahead. Act 4 has no forks.
- No win rates: stronger runs take more elites, and a game never tries both roads from the same spot.
