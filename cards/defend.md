# Defend

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All card guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/cards/defend.html)** · hover for exact numbers, sortable tables

A starting card. It is never offered as a reward, so it has no tier, pick rate, synergy or boss numbers. What matters is when to upgrade or get rid of it.

- **Best against (tested):** [2 Louse](../enemies/2-louse.md) (#27 of 96 cards), [Blue Slaver](../enemies/blue-slaver.md) (#36 of 96 cards), [Small Slimes](../enemies/small-slimes.md) (#46 of 96 cards). Clearly helps in 3 of 57 tested fights, costs HP in 19 (see Tested in each fight). These compare having the card with not having it, not with another card you could have picked.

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
| Random upgrade hit it | -0.19 ±0.10 | 441k |
| Offered upgraded | too few runs | – |
| Smithed it (correlation) | -0.19 ±0.08 | 158k |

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

## Tested in each fight

Real decks from the published games fought each enemy twice: as they were, and with one copy of this card taken out, played by the same AI (1,000 decks for most fights). **HP saved** is how much less HP the fight cost with the card, in points of max HP: above zero it helped, below zero it cost HP. **Deaths avoided** is per 100 fights.

**Place among cards** is what the fights are ranked by: every card was tested the same way, and this is where this one comes on HP saved in that fight (1 = saves the most). Ranking by HP saved alone would put the long, dangerous fights first for nearly every card, because they have the most HP to save.

Out of 57 fights it clearly helps in 3 and clearly costs HP in 19. "Clearly" = at least two standard errors from zero; with this many tests, a few will still be chance, and cards close in HP saved can swap places. This compares a deck with one copy of the card to the same deck without it, in one fight, as this AI plays it. The tier at the top asks something else: when this card is offered instead of another one, does the run kill the Heart more often? So a card can place first in a fight and still have a low tier.

### Best against

![Best against](charts/defend-tested-helps.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight it helps most in | Where | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|---:|
| [2 Louse](../enemies/2-louse.md) | Act 1 hallway | 27 of 96 | +0.84 ±0.28 | 0 | 1,000 |
| [Blue Slaver](../enemies/blue-slaver.md) | Act 1 hallway | 36 of 96 | +0.48 ±0.37 | 0 | 1,000 |
| [Small Slimes](../enemies/small-slimes.md) | Act 1 hallway | 46 of 96 | +0.49 ±0.33 | 0 | 1,000 |

</details>

### Where it hurts

![Where it hurts](charts/defend-tested-hurts.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight it hurts most in | Where | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|---:|
| [Reptomancer](../enemies/reptomancer.md) | Act 3 elite | 108 of 109 | -1.66 ±0.91 | (-0.30 ±0.53) | 1,000 |
| [Slime Boss](../enemies/slime-boss.md) | Act 1 boss | 95 of 96 | -2.13 ±1.27 | (+0.30 ±1.25) | 1,000 |
| [Bronze Automaton](../enemies/bronze-automaton.md) | Act 2 boss | 99 of 102 | -2.01 ±1.03 | (-0.50 ±0.66) | 1,000 |
| [Chosen and Byrds](../enemies/chosen-and-byrds.md) | Act 2 hallway | 101 of 105 | -0.85 ±0.61 | (0.00 ±0.28) | 1,000 |
| [Spheric Guardian](../enemies/spheric-guardian.md) | Act 2 hallway | 95 of 99 | -1.17 ±0.57 | (-0.10 ±0.20) | 1,000 |
| [Gremlin Leader](../enemies/gremlin-leader.md) | Act 2 elite | 97 of 102 | -1.16 ±0.88 | (0.00 ±0.28) | 1,000 |
| [Lagavulin](../enemies/lagavulin.md) | Act 1 elite | 91 of 96 | -1.00 ±0.80 | (-0.20 ±0.28) | 1,000 |
| [Time Eater](../enemies/time-eater.md) | Act 3 boss | 101 of 107 | -1.05 ±0.87 | (+0.40 ±0.56) | 501 |

</details>

### Every fight

Best place first. (Brackets) = cannot be told from zero.

<details>
<summary title="Show the table">▦ Table</summary>

| Every fight | Where | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|---:|
| [2 Louse](../enemies/2-louse.md) | Act 1 hallway | 27 of 96 | +0.84 ±0.28 | 0 | 1,000 |
| [Looter](../enemies/looter.md) | Act 1 hallway | 34 of 96 | (+0.31 ±0.33) | 0 | 1,000 |
| [Blue Slaver](../enemies/blue-slaver.md) | Act 1 hallway | 36 of 96 | +0.48 ±0.37 | 0 | 1,000 |
| [4 Shapes](../enemies/4-shapes.md) | Act 3 hallway | 52 of 111 | (+0.15 ±0.31) | 0 | 1,000 |
| [Sphere and 2 Shapes](../enemies/sphere-and-2-shapes.md) | Act 3 hallway | 52 of 111 | (+0.06 ±0.29) | 0 | 1,000 |
| [Small Slimes](../enemies/small-slimes.md) | Act 1 hallway | 46 of 96 | +0.49 ±0.33 | 0 | 1,000 |
| [3 Louse](../enemies/3-louse.md) | Act 1 hallway | 50 of 96 | (+0.36 ±0.41) | 0 | 1,000 |
| [2 Fungi Beasts](../enemies/2-fungi-beasts.md) | Act 1 hallway | 52 of 96 | (+0.12 ±0.36) | 0 | 1,000 |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) | Act 3 hallway | 63 of 111 | (-0.14 ±0.46) | 0 | 1,000 |
| [Red Slaver](../enemies/red-slaver.md) | Act 1 hallway | 57 of 96 | (+0.17 ±0.47) | 0 | 1,000 |
| [Shell Parasite](../enemies/shell-parasite.md) | Act 2 hallway | 59 of 99 | (-0.07 ±0.60) | (-0.10 ±0.20) | 1,000 |
| [2 Thieves](../enemies/2-thieves.md) | Act 2 hallway | 61 of 99 | (-0.19 ±0.59) | (+0.10 ±0.20) | 1,000 |
| [Donu and Deca](../enemies/donu-and-deca.md) | Act 3 boss | 66 of 107 | (-0.12 ±0.53) | 0 | 501 |
| [Jaw Worm](../enemies/jaw-worm.md) | Act 1 hallway | 60 of 96 | (+0.44 ±0.49) | 0 | 1,000 |
| [Snake Plant](../enemies/snake-plant.md) | Act 2 hallway | 68 of 105 | (-0.34 ±0.57) | (+0.10 ±0.20) | 1,000 |
| [Awakened One](../enemies/awakened-one.md) | Act 3 boss | 70 of 107 | (-0.11 ±0.93) | 0 | 501 |
| [Lots of Slimes](../enemies/lots-of-slimes.md) | Act 1 hallway | 65 of 96 | (+0.13 ±0.53) | (-0.10 ±0.20) | 1,000 |
| [Maw](../enemies/maw.md) | Act 3 hallway | 76 of 111 | (-0.07 ±0.26) | 0 | 1,000 |
| [Writhing Mass](../enemies/writhing-mass.md) | Act 3 hallway | 77 of 111 | (-0.13 ±0.28) | 0 | 1,000 |
| [Orb Walker](../enemies/orb-walker.md) | Act 3 hallway | 75 of 108 | (-0.14 ±0.25) | 0 | 1,000 |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) | Act 2 hallway | 73 of 105 | (-0.44 ±0.65) | (0.00 ±0.28) | 1,000 |
| [Centurion and Healer](../enemies/centurion-and-healer.md) | Act 2 hallway | 74 of 105 | (-0.07 ±0.46) | (+0.10 ±0.20) | 1,000 |
| [Large Slime](../enemies/large-slime.md) | Act 1 hallway | 69 of 96 | (+0.33 ±0.57) | 0 | 1,000 |
| [3 Sentries](../enemies/3-sentries.md) | Act 1 elite | 70 of 96 | (+0.66 ±0.71) | (-0.10 ±0.35) | 1,000 |
| [Exordium Wildlife](../enemies/exordium-wildlife.md) | Act 1 hallway | 71 of 96 | (-0.05 ±0.50) | (-0.20 ±0.28) | 1,000 |
| [Giant Head](../enemies/giant-head.md) | Act 3 elite | 81 of 109 | (-0.01 ±0.40) | (+0.10 ±0.20) | 1,000 |
| [Gremlin Gang](../enemies/gremlin-gang.md) | Act 1 hallway | 73 of 96 | (-0.12 ±0.65) | (+0.20 ±0.49) | 1,000 |
| [3 Darklings](../enemies/3-darklings.md) | Act 3 hallway | 84 of 108 | (-0.26 ±0.44) | 0 | 1,000 |
| [Snecko](../enemies/snecko.md) | Act 2 hallway | 83 of 105 | (-0.32 ±0.55) | (+0.10 ±0.20) | 1,000 |
| [Spire Growth](../enemies/spire-growth.md) | Act 3 hallway | 88 of 111 | -0.40 ±0.37 | 0 | 1,000 |
| [Book of Stabbing](../enemies/book-of-stabbing.md) | Act 2 elite | 81 of 102 | (-0.38 ±0.76) | (-0.10 ±0.20) | 1,000 |
| [Exordium Thugs](../enemies/exordium-thugs.md) | Act 1 hallway | 77 of 96 | (-0.22 ±0.58) | (-0.30 ±0.35) | 1,000 |
| [Cultist](../enemies/cultist.md) | Act 1 hallway | 78 of 96 | -0.57 ±0.30 | 0 | 1,000 |
| [The Heart](../enemies/the-heart.md) | Act 4 | 89 of 108 | (-1.01 ±1.10) | (-0.30 ±0.82) | 1,000 |
| [Nemesis](../enemies/nemesis.md) | Act 3 elite | 92 of 109 | (-0.40 ±0.55) | (0.00 ±0.28) | 1,000 |
| [Transient](../enemies/transient.md) | Act 3 hallway | 94 of 111 | (-0.31 ±0.56) | (+0.20 ±0.28) | 1,000 |
| [Slavers](../enemies/slavers.md) | Act 2 elite | 87 of 102 | (-0.66 ±0.93) | (-0.10 ±0.60) | 1,000 |
| [3 Shapes](../enemies/3-shapes.md) | Act 3 hallway | 93 of 108 | (-0.26 ±0.31) | 0 | 1,000 |
| [Cultist and Chosen](../enemies/cultist-and-chosen.md) | Act 2 hallway | 92 of 105 | -0.78 ±0.61 | (-0.10 ±0.20) | 1,000 |
| [3 Byrds](../enemies/3-byrds.md) | Act 2 hallway | 87 of 99 | -0.73 ±0.64 | (0.00 ±0.40) | 1,000 |
| [The Guardian](../enemies/the-guardian.md) | Act 1 boss | 85 of 96 | (-1.02 ±1.10) | (+0.40 ±0.89) | 1,000 |
| [The Collector](../enemies/the-collector.md) | Act 2 boss | 91 of 102 | -1.13 ±1.10 | (+0.30 ±0.92) | 1,000 |
| [Shield and Spear](../enemies/shield-and-spear.md) | Act 4 | 97 of 108 | -1.14 ±0.82 | (+0.10 ±0.20) | 1,000 |
| [The Champ](../enemies/the-champ.md) | Act 2 boss | 94 of 102 | -1.08 ±0.83 | (0.00 ±0.57) | 1,000 |
| [Gremlin Nob](../enemies/gremlin-nob.md) | Act 1 elite | 89 of 96 | -2.63 ±1.07 | -0.50 ±0.45 | 1,000 |
| [Chosen](../enemies/chosen.md) | Act 2 hallway | 92 of 99 | -0.76 ±0.53 | (+0.10 ±0.20) | 1,000 |
| [3 Cultists](../enemies/3-cultists.md) | Act 2 hallway | 98 of 105 | -0.72 ±0.51 | 0 | 1,000 |
| [Hexaghost](../enemies/hexaghost.md) | Act 1 boss | 90 of 96 | (-1.13 ±1.32) | (-1.00 ±1.65) | 1,000 |
| [Sentry and Sphere](../enemies/sentry-and-sphere.md) | Act 2 hallway | 99 of 105 | -0.91 ±0.57 | 0 | 1,000 |
| [Time Eater](../enemies/time-eater.md) | Act 3 boss | 101 of 107 | -1.05 ±0.87 | (+0.40 ±0.56) | 501 |
| [Lagavulin](../enemies/lagavulin.md) | Act 1 elite | 91 of 96 | -1.00 ±0.80 | (-0.20 ±0.28) | 1,000 |
| [Gremlin Leader](../enemies/gremlin-leader.md) | Act 2 elite | 97 of 102 | -1.16 ±0.88 | (0.00 ±0.28) | 1,000 |
| [Spheric Guardian](../enemies/spheric-guardian.md) | Act 2 hallway | 95 of 99 | -1.17 ±0.57 | (-0.10 ±0.20) | 1,000 |
| [Chosen and Byrds](../enemies/chosen-and-byrds.md) | Act 2 hallway | 101 of 105 | -0.85 ±0.61 | (0.00 ±0.28) | 1,000 |
| [Bronze Automaton](../enemies/bronze-automaton.md) | Act 2 boss | 99 of 102 | -2.01 ±1.03 | (-0.50 ±0.66) | 1,000 |
| [Slime Boss](../enemies/slime-boss.md) | Act 1 boss | 95 of 96 | -2.13 ±1.27 | (+0.30 ±1.25) | 1,000 |
| [Reptomancer](../enemies/reptomancer.md) | Act 3 elite | 108 of 109 | -1.66 ±0.91 | (-0.30 ±0.53) | 1,000 |

</details>

## Against the bosses

The same test for every boss and Act 4 fight, whether the card does well there or not. Act 3 has two boss fights in a row: only the first is tested, and on fewer decks. (Brackets) = cannot be told from zero.

![Against the bosses](charts/defend-tested-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss tested | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|
| Act 1: [Slime Boss](../enemies/slime-boss.md) | 95 of 96 | -2.13 ±1.27 | (+0.30 ±1.25) | 1,000 |
| Act 1: [The Guardian](../enemies/the-guardian.md) | 85 of 96 | (-1.02 ±1.10) | (+0.40 ±0.89) | 1,000 |
| Act 1: [Hexaghost](../enemies/hexaghost.md) | 90 of 96 | (-1.13 ±1.32) | (-1.00 ±1.65) | 1,000 |
| Act 2: [Bronze Automaton](../enemies/bronze-automaton.md) | 99 of 102 | -2.01 ±1.03 | (-0.50 ±0.66) | 1,000 |
| Act 2: [The Champ](../enemies/the-champ.md) | 94 of 102 | -1.08 ±0.83 | (0.00 ±0.57) | 1,000 |
| Act 2: [The Collector](../enemies/the-collector.md) | 91 of 102 | -1.13 ±1.10 | (+0.30 ±0.92) | 1,000 |
| Act 3: [Awakened One](../enemies/awakened-one.md) | 70 of 107 | (-0.11 ±0.93) | 0 | 501 |
| Act 3: [Time Eater](../enemies/time-eater.md) | 101 of 107 | -1.05 ±0.87 | (+0.40 ±0.56) | 501 |
| Act 3: [Donu and Deca](../enemies/donu-and-deca.md) | 66 of 107 | (-0.12 ±0.53) | 0 | 501 |
| Act 4: [Shield and Spear](../enemies/shield-and-spear.md) | 97 of 108 | -1.14 ±0.82 | (+0.10 ±0.20) | 1,000 |
| Act 4: [The Heart](../enemies/the-heart.md) | 89 of 108 | (-1.01 ±1.10) | (-0.30 ±0.82) | 1,000 |

</details>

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
