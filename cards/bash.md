# Bash

[All card guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/cards/bash.html)** · hover for exact numbers, sortable tables

A starting card. It is never offered as a reward, so it has no tier, pick rate, synergy or boss numbers. What matters is when to upgrade or get rid of it.

## Upgrade

- **Now** (2 energy): Deal 8 damage. Apply 2 Vulnerable.
- **Upgraded** (2 energy): Deal 10 damage. Apply 3 Vulnerable.
- **Changes:** Damage 8 → 10.

**Upgrade tier F**, ranked 65 of 75 in the [upgrade tier list](../tier-lists/upgrades.md). The AI upgrades it about as often in every act.

### How often the AI upgrades it

![How often the AI upgrades it](charts/bash-picked.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Where | Picked | n |
|---|---:|---:|
| Campfire (smith) | 0.4% | 28.4M |
| Events | 0.6% | 894k |
| Neow | 25% | 59k |

</details>

Of the times this card could have been the upgrade, how often it was. Relics that upgrade (War Paint, Whetstone and Tiny House, like the Shining Light event) pick at random, so they are not in this count.

**By act**

At campfires. Shares tend to fall later partly because there is more to choose from.

![By act](charts/bash-picked-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Picked | Upgrade tier | n |
|---|---:|---:|---:|
| Act 1 | 0.8% | D | 11.4M |
| Act 2 | <0.1% | F | 8.9M |
| Act 3 | <0.1% | F | 5.2M |

</details>

**By act boss**

At campfires. The boss is random and shown on the map from the start of the act.

![By act boss](charts/bash-picked-by-act-boss.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Picked | n |
|---|---:|---:|
| Act 1: Slime Boss | 0.2% | 3.7M |
| Act 1: The Guardian | 0.3% | 3.9M |
| Act 1: Hexaghost | 1.9% | 3.8M |
| Act 2: Bronze Automaton | <0.1% | 2.9M |
| Act 2: The Champ | <0.1% | 3.0M |
| Act 2: The Collector | <0.1% | 3.0M |
| Act 3: Awakened One | <0.1% | 1.7M |
| Act 3: Time Eater | <0.1% | 1.7M |
| Act 3: Donu and Deca | <0.1% | 1.7M |

</details>

### What the upgrade is worth

![What the upgrade is worth](charts/bash-by-test.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Test | Wins per 100 | n |
|---|---:|---:|
| A random upgrade hit this card, not another (per copy) | (+0.04 ±0.10) | 308k |
| Offered already upgraded (per offer) | too few runs | – |
| Smithed it, not another card (correlation only) | -5.49 ±0.13 | 105k |

</details>

Extra Heart wins per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

- **Random upgrade:** War Paint, Whetstone, Tiny House and Shining Light choose what they upgrade at random, so runs where they hit this card can be compared fairly with runs where they hit others. It says how good a target this card is compared with the deck's other upgradable cards, not what an upgrade is worth against none: a minus means the upgrade would have done more somewhere else. The cleanest test here, but only runs that got one of those.
- **Offered upgraded:** whether a card reward arrives upgraded is random (Acts 2 and 3; runs holding the matching Egg are left out). It is per offer, so a card the AI rarely takes scores near zero however good the upgrade is.
- **Smithed:** same campfire floor, act and HP, both runs could upgrade this card. The AI chose which, for reasons such as its deck and the fight ahead, so this is a correlation and can point the wrong way.

### What it goes with

Nothing the run holds moves how often it is picked by much (a quarter more or less, and 3 points).

## Events

What events (Neow included) did to copies of this card across all 5M games (Neow includes what the relic it gave did, such as Pandora's Box). Normal card rewards after an event's fight are not counted. "Changed" = removed, transformed or upgraded; over 100 means more than one copy per visit.

<details>
<summary title="Show the table">▦ Table</summary>

| Event | Added | Removed | Transformed | Upgraded | Changed per 100 visits holding it | Visits holding it |
|---|---:|---:|---:|---:|---:|---:|
| [Falling](../events/falling.md) | – | 131k | – | – | 10 | 1.3M |
| [Shining Light](../events/shining-light.md) | – | – | – | 71k | 12 | 608k |
| [Neow](../neow/README.md) | – | – | – | 20k | <1 | 5.0M |
| [Augmenter](../events/augmenter.md) | – | – | 17k | – | 3 | 652k |
| [Designer In-Spire](../events/designer-in-spire.md) | – | 6,624 | – | 6,208 | 5 | 282k |
| [Transmogrifier](../events/transmogrifier.md) | – | – | 9,285 | – | 2 | 520k |
| [Purifier](../events/purifier.md) | – | 6,119 | – | – | 1 | 524k |
| [Ancient Writing](../events/ancient-writing.md) | – | 5,328 | – | – | <1 | 657k |
| [Upgrade Shrine](../events/upgrade-shrine.md) | – | – | – | 4,662 | <1 | 525k |
| [Old Beggar](../events/old-beggar.md) | – | 3,472 | – | – | <1 | 517k |

</details>

Outside events: campfire upgrades 105k (2.1 per 100 runs that had it), shop removals 192k (3.8 per 100). n = 5.0M runs had it.
