# Defend

[All card guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/cards/defend.html)** · hover for exact numbers, sortable tables

A starting card. It is never offered as a reward, so it has no tier, pick rate, synergy or boss numbers. What matters is when to upgrade or get rid of it.

## Upgrade

- **Now** (1 energy): Gain 5 Block.
- **Upgraded** (1 energy): Gain 8 Block.
- **Changes:** Block 5 → 8.

**Upgrade tier D**, ranked 60 of 75 in the [upgrade tier list](../tier-lists/upgrades.md). The AI upgrades it about as often in every act.

### How often the AI upgrades it

![How often the AI upgrades it](charts/defend-picked.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Where | Picked | n |
|---|---:|---:|
| Campfire (smith) | 0.6% | 26.7M |
| Events | 1.0% | 830k |
| Neow | 53% | 59k |

</details>

Of the times this card could have been the upgrade, how often it was. Relics that upgrade (War Paint, Whetstone and Tiny House, like the Shining Light event) pick at random, so they are not in this count.

**By act**

At campfires. Shares tend to fall later partly because there is more to choose from.

![By act](charts/defend-picked-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Picked | Upgrade tier | n |
|---|---:|---:|---:|
| Act 1 | 0.4% | D | 11.8M |
| Act 2 | 0.1% | D | 7.9M |
| Act 3 | 0.8% | D | 4.4M |

</details>

**By act boss**

At campfires. The boss is random and shown on the map from the start of the act.

![By act boss](charts/defend-picked-by-act-boss.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Picked | n |
|---|---:|---:|
| Act 1: Slime Boss | 0.3% | 3.8M |
| Act 1: The Guardian | 0.7% | 4.0M |
| Act 1: Hexaghost | 0.2% | 4.0M |
| Act 2: Bronze Automaton | 0.1% | 2.6M |
| Act 2: The Champ | 0.1% | 2.6M |
| Act 2: The Collector | 0.1% | 2.6M |
| Act 3: Awakened One | 0.8% | 1.5M |
| Act 3: Time Eater | 0.8% | 1.5M |
| Act 3: Donu and Deca | 0.8% | 1.5M |

</details>

### What the upgrade is worth

![What the upgrade is worth](charts/defend-by-test.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Test | Wins per 100 | n |
|---|---:|---:|
| A random upgrade hit this card, not another (per copy) | -0.19 ±0.10 | 441k |
| Offered already upgraded (per offer) | too few runs | – |
| Smithed it, not another card (correlation only) | -0.19 ±0.08 | 158k |

</details>

Extra Heart wins per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

- **Random upgrade:** War Paint, Whetstone, Tiny House and Shining Light choose what they upgrade at random, so runs where they hit this card can be compared fairly with runs where they hit others. It says how good a target this card is compared with the deck's other upgradable cards, not what an upgrade is worth against none: a minus means the upgrade would have done more somewhere else. The cleanest test here, but only runs that got one of those.
- **Offered upgraded:** whether a card reward arrives upgraded is random (Acts 2 and 3; runs holding the matching Egg are left out). It is per offer, so a card the AI rarely takes scores near zero however good the upgrade is.
- **Smithed:** same campfire floor, act and HP, both runs could upgrade this card. The AI chose which, for reasons such as its deck and the fight ahead, so this is a correlation and can point the wrong way.

### What it goes with

**Upgraded more often when the run also holds:**

| Also held | Picked with it | Expected | n with it |
|---|---:|---:|---:|
| [Toxic Egg](../relics/toxic-egg.md) | 4% | 0% | 1.6M |

"Expected" = how often it is picked in the same acts without that card or relic. This is what the AI does, not a measured gain. A card that is itself a top upgrade takes picks away just by being there.

## Events

What events (Neow included) did to copies of this card across all 5M games (Neow includes what the relic it gave did, such as Pandora's Box). Normal card rewards after an event's fight are not counted. "Changed" = removed, transformed or upgraded; over 100 means more than one copy per visit.

<details>
<summary title="Show the table">▦ Table</summary>

| Event | Added | Removed | Transformed | Upgraded | Changed per 100 visits holding it | Visits holding it |
|---|---:|---:|---:|---:|---:|---:|
| [Ancient Writing](../events/ancient-writing.md) | – | 26k | – | 228k | 44 | 585k |
| [Shining Light](../events/shining-light.md) | – | – | – | 249k | 41 | 608k |
| [Falling](../events/falling.md) | – | 204k | – | – | 19 | 1.1M |
| [Augmenter](../events/augmenter.md) | – | – | 110k | – | 19 | 580k |
| [Neow](../neow/README.md) | – | – | – | 48k | <1 | 5.0M |
| [Designer In-Spire](../events/designer-in-spire.md) | – | 24k | – | 18k | 17 | 244k |
| [Purifier](../events/purifier.md) | – | 33k | – | – | 7 | 478k |
| [Old Beggar](../events/old-beggar.md) | – | 27k | – | – | 6 | 459k |
| [Transmogrifier](../events/transmogrifier.md) | – | – | 24k | – | 5 | 474k |
| [Wing Statue](../events/wing-statue.md) | – | 13k | – | – | 2 | 607k |

</details>

Outside events: campfire upgrades 158k (3.2 per 100 runs that had it), shop removals 452k (9.0 per 100). n = 5.0M runs had it.
