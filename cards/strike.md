# Strike

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All card guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/cards/strike.html)** · hover for exact numbers, sortable tables

A starting card. It is never offered as a reward, so it has no tier, pick rate, synergy or boss numbers. What matters is when to upgrade or get rid of it.

- **Best against (tested):** [Cultist](../enemies/cultist.md) (#58 of 96 cards). Clearly helps in 1 of 57 tested fights, costs HP in 45 (see Tested in each fight). These compare having the card with not having it, not with another card you could have picked.

## Upgrade

- **Now** (1 energy): Deal 6 damage.
- **Upgraded** (1 energy): Deal 9 damage.
- **Changes:** Damage 6 → 9.

**Upgrade tier F**, ranked 72 of 75 in the [upgrade tier list](../tier-lists/upgrades.md). The AI upgrades it about as often in every act.

### How often the AI upgrades it

![How often the AI upgrades it](charts/strike-picked.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Where | Picked | n |
|---|---:|---:|
| Campfire (smith) | <0.1% | 21.7M |
| Events | 0.5% | 683k |
| Neow | 22% | 59k |

</details>

Of the times this card could have been the upgrade, how often it was. Relics that upgrade (War Paint, Whetstone and Tiny House, like the Shining Light event) pick at random, so they are not in this count.

**By act**

At campfires. Shares tend to fall later partly because there is more to choose from.

![By act](charts/strike-picked-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act | Picked | Upgrade tier | n |
|---|---:|---:|---:|
| Act 1 | <0.1% | F | 11.8M |
| Act 2 | <0.1% | F | 6.4M |
| Act 3 | <0.1% | F | 2.3M |

</details>

**By act boss**

At campfires. The boss is random and shown on the map from the start of the act.

![By act boss](charts/strike-picked-by-act-boss.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Act boss | Picked | n |
|---|---:|---:|
| Act 1: Slime Boss | 0.1% | 3.8M |
| Act 1: The Guardian | 0.1% | 4.0M |
| Act 1: Hexaghost | <0.1% | 4.0M |
| Act 2: Bronze Automaton | <0.1% | 2.1M |
| Act 2: The Champ | <0.1% | 2.1M |
| Act 2: The Collector | <0.1% | 2.1M |
| Act 3: Awakened One | <0.1% | 776k |
| Act 3: Time Eater | <0.1% | 776k |
| Act 3: Donu and Deca | <0.1% | 778k |

</details>

### What the upgrade is worth

![What the upgrade is worth](charts/strike-by-test.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Test | Wins per 100 | n |
|---|---:|---:|
| Random upgrade hit it | -0.48 ±0.11 | 442k |
| Offered upgraded | too few runs | – |
| Smithed it (correlation) | -2.05 ±0.41 | 12k |

</details>

Extra Heart wins per 100 runs. ± = 2 standard errors. (Brackets) = cannot be told from zero.

- **Random upgrade:** War Paint, Whetstone, Tiny House and Shining Light choose what they upgrade at random, so runs where they hit this card can be compared fairly with runs where they hit others. It says how good a target this card is compared with the deck's other upgradable cards, not what an upgrade is worth against none: a minus means the upgrade would have done more somewhere else. The cleanest test here, but only runs that got one of those.
- **Offered upgraded:** whether a card reward arrives upgraded is random (Acts 2 and 3; runs holding the matching Egg are left out). It is per offer, so a card the AI rarely takes scores near zero however good the upgrade is.
- **Smithed:** same campfire floor, act and HP, both runs could upgrade this card. The AI chose which, for reasons such as its deck and the fight ahead, so this is a correlation and can point the wrong way.

### What it goes with

Nothing the run holds moves how often it is picked by much (a quarter more or less, and 3 points).

## Tested in each fight

Real decks from the published games fought each enemy twice: as they were, and with one copy of this card taken out, played by the same AI (1,000 decks for most fights). **HP saved** is how much less HP the fight cost with the card, in points of max HP: above zero it helped, below zero it cost HP. **Deaths avoided** is per 100 fights.

**Place among cards** is what the fights are ranked by: every card was tested the same way, and this is where this one comes on HP saved in that fight (1 = saves the most). Ranking by HP saved alone would put the long, dangerous fights first for nearly every card, because they have the most HP to save.

Out of 57 fights it clearly helps in 1 and clearly costs HP in 45. "Clearly" = at least two standard errors from zero; with this many tests, a few will still be chance, and cards close in HP saved can swap places. This compares a deck with one copy of the card to the same deck without it, in one fight, as this AI plays it. The tier at the top asks something else: when this card is offered instead of another one, does the run kill the Heart more often? So a card can place first in a fight and still have a low tier.

### Best against

![Best against](charts/strike-tested-helps.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight it helps most in | Where | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|---:|
| [Cultist](../enemies/cultist.md) | Act 1 hallway | 58 of 96 | +0.41 ±0.33 | 0 | 1,000 |

</details>

### Where it hurts

![Where it hurts](charts/strike-tested-hurts.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight it hurts most in | Where | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|---:|
| [The Guardian](../enemies/the-guardian.md) | Act 1 boss | 96 of 96 | -3.46 ±1.08 | (-0.30 ±0.77) | 1,000 |
| [Bronze Automaton](../enemies/bronze-automaton.md) | Act 2 boss | 102 of 102 | -3.22 ±1.02 | -0.80 ±0.56 | 1,000 |
| [Gremlin Leader](../enemies/gremlin-leader.md) | Act 2 elite | 102 of 102 | -1.73 ±0.94 | (+0.20 ±0.40) | 1,000 |
| [Spheric Guardian](../enemies/spheric-guardian.md) | Act 2 hallway | 99 of 99 | -1.49 ±0.57 | (-0.10 ±0.20) | 1,000 |
| [Looter](../enemies/looter.md) | Act 1 hallway | 96 of 96 | -0.90 ±0.31 | 0 | 1,000 |
| [The Heart](../enemies/the-heart.md) | Act 4 | 107 of 108 | -2.59 ±1.25 | (+0.50 ±1.04) | 1,000 |
| [The Collector](../enemies/the-collector.md) | Act 2 boss | 101 of 102 | -3.04 ±1.08 | (-0.50 ±0.92) | 1,000 |
| [The Champ](../enemies/the-champ.md) | Act 2 boss | 101 of 102 | -2.02 ±0.80 | (-0.10 ±0.45) | 1,000 |

</details>

### Every fight

Best place first. (Brackets) = cannot be told from zero.

<details>
<summary title="Show the table">▦ Table</summary>

| Every fight | Where | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|---:|
| [Cultist](../enemies/cultist.md) | Act 1 hallway | 58 of 96 | +0.41 ±0.33 | 0 | 1,000 |
| [3 Darklings](../enemies/3-darklings.md) | Act 3 hallway | 69 of 108 | (-0.10 ±0.41) | 0 | 1,000 |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) | Act 3 hallway | 72 of 111 | (-0.18 ±0.44) | 0 | 1,000 |
| [Writhing Mass](../enemies/writhing-mass.md) | Act 3 hallway | 75 of 111 | (-0.10 ±0.28) | 0 | 1,000 |
| [4 Shapes](../enemies/4-shapes.md) | Act 3 hallway | 80 of 111 | (-0.09 ±0.29) | 0 | 1,000 |
| [2 Louse](../enemies/2-louse.md) | Act 1 hallway | 70 of 96 | -0.35 ±0.26 | 0 | 1,000 |
| [Jaw Worm](../enemies/jaw-worm.md) | Act 1 hallway | 71 of 96 | (-0.26 ±0.54) | 0 | 1,000 |
| [Gremlin Gang](../enemies/gremlin-gang.md) | Act 1 hallway | 72 of 96 | (-0.03 ±0.68) | (+0.10 ±0.45) | 1,000 |
| [Gremlin Nob](../enemies/gremlin-nob.md) | Act 1 elite | 72 of 96 | (-0.62 ±1.10) | (-0.30 ±0.53) | 1,000 |
| [Small Slimes](../enemies/small-slimes.md) | Act 1 hallway | 76 of 96 | -0.60 ±0.31 | 0 | 1,000 |
| [Sphere and 2 Shapes](../enemies/sphere-and-2-shapes.md) | Act 3 hallway | 89 of 111 | (-0.20 ±0.31) | 0 | 1,000 |
| [Orb Walker](../enemies/orb-walker.md) | Act 3 hallway | 90 of 108 | -0.29 ±0.26 | 0 | 1,000 |
| [Lots of Slimes](../enemies/lots-of-slimes.md) | Act 1 hallway | 81 of 96 | -0.61 ±0.52 | (-0.10 ±0.20) | 1,000 |
| [3 Shapes](../enemies/3-shapes.md) | Act 3 hallway | 92 of 108 | (-0.25 ±0.27) | 0 | 1,000 |
| [2 Fungi Beasts](../enemies/2-fungi-beasts.md) | Act 1 hallway | 82 of 96 | -0.43 ±0.35 | 0 | 1,000 |
| [3 Louse](../enemies/3-louse.md) | Act 1 hallway | 82 of 96 | -0.49 ±0.40 | 0 | 1,000 |
| [Red Slaver](../enemies/red-slaver.md) | Act 1 hallway | 85 of 96 | -0.68 ±0.46 | (+0.10 ±0.20) | 1,000 |
| [Centurion and Healer](../enemies/centurion-and-healer.md) | Act 2 hallway | 94 of 105 | -0.59 ±0.44 | 0 | 1,000 |
| [Spire Growth](../enemies/spire-growth.md) | Act 3 hallway | 100 of 111 | -0.57 ±0.39 | 0 | 1,000 |
| [Transient](../enemies/transient.md) | Act 3 hallway | 101 of 111 | (-0.43 ±0.56) | (+0.20 ±0.28) | 1,000 |
| [Large Slime](../enemies/large-slime.md) | Act 1 hallway | 88 of 96 | (-0.21 ±0.56) | 0 | 1,000 |
| [Book of Stabbing](../enemies/book-of-stabbing.md) | Act 2 elite | 94 of 102 | -1.42 ±0.80 | (0.00 ±0.28) | 1,000 |
| [Chosen and Byrds](../enemies/chosen-and-byrds.md) | Act 2 hallway | 97 of 105 | -0.68 ±0.60 | (-0.10 ±0.20) | 1,000 |
| [Donu and Deca](../enemies/donu-and-deca.md) | Act 3 boss | 99 of 107 | -0.76 ±0.70 | 0 | 484 |
| [Exordium Wildlife](../enemies/exordium-wildlife.md) | Act 1 hallway | 89 of 96 | -0.61 ±0.48 | 0 | 1,000 |
| [Maw](../enemies/maw.md) | Act 3 hallway | 103 of 111 | -0.29 ±0.28 | 0 | 1,000 |
| [Awakened One](../enemies/awakened-one.md) | Act 3 boss | 100 of 107 | -1.31 ±1.05 | (+0.21 ±0.41) | 484 |
| [Blue Slaver](../enemies/blue-slaver.md) | Act 1 hallway | 90 of 96 | -1.01 ±0.36 | 0 | 1,000 |
| [3 Sentries](../enemies/3-sentries.md) | Act 1 elite | 90 of 96 | -1.05 ±0.72 | (+0.10 ±0.45) | 1,000 |
| [Snake Plant](../enemies/snake-plant.md) | Act 2 hallway | 99 of 105 | -1.19 ±0.55 | (+0.10 ±0.20) | 1,000 |
| [Slavers](../enemies/slavers.md) | Act 2 elite | 97 of 102 | -0.95 ±0.95 | (-0.10 ±0.60) | 1,000 |
| [3 Cultists](../enemies/3-cultists.md) | Act 2 hallway | 100 of 105 | -0.84 ±0.55 | 0 | 1,000 |
| [Cultist and Chosen](../enemies/cultist-and-chosen.md) | Act 2 hallway | 100 of 105 | -0.91 ±0.63 | (0.00 ±0.28) | 1,000 |
| [Snecko](../enemies/snecko.md) | Act 2 hallway | 100 of 105 | -0.94 ±0.54 | (+0.10 ±0.20) | 1,000 |
| [Shield and Spear](../enemies/shield-and-spear.md) | Act 4 | 103 of 108 | -1.54 ±0.78 | (-0.10 ±0.20) | 1,000 |
| [Reptomancer](../enemies/reptomancer.md) | Act 3 elite | 104 of 109 | -1.04 ±0.91 | (-0.20 ±0.63) | 1,000 |
| [Chosen](../enemies/chosen.md) | Act 2 hallway | 95 of 99 | -1.07 ±0.51 | (+0.10 ±0.20) | 1,000 |
| [3 Byrds](../enemies/3-byrds.md) | Act 2 hallway | 95 of 99 | -1.27 ±0.64 | (-0.10 ±0.35) | 1,000 |
| [2 Thieves](../enemies/2-thieves.md) | Act 2 hallway | 95 of 99 | -1.52 ±0.57 | 0 | 1,000 |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) | Act 2 hallway | 101 of 105 | -1.85 ±0.67 | (0.00 ±0.28) | 1,000 |
| [Exordium Thugs](../enemies/exordium-thugs.md) | Act 1 hallway | 93 of 96 | -1.24 ±0.59 | (-0.20 ±0.40) | 1,000 |
| [Slime Boss](../enemies/slime-boss.md) | Act 1 boss | 93 of 96 | -1.59 ±1.21 | (0.00 ±1.20) | 1,000 |
| [Lagavulin](../enemies/lagavulin.md) | Act 1 elite | 93 of 96 | -1.99 ±0.80 | (0.00 ±0.40) | 1,000 |
| [Giant Head](../enemies/giant-head.md) | Act 3 elite | 106 of 109 | -0.61 ±0.37 | (-0.10 ±0.20) | 1,000 |
| [Nemesis](../enemies/nemesis.md) | Act 3 elite | 106 of 109 | -0.98 ±0.53 | 0 | 1,000 |
| [Sentry and Sphere](../enemies/sentry-and-sphere.md) | Act 2 hallway | 103 of 105 | -1.33 ±0.55 | 0 | 1,000 |
| [Time Eater](../enemies/time-eater.md) | Act 3 boss | 105 of 107 | -1.39 ±0.91 | 0 | 484 |
| [Hexaghost](../enemies/hexaghost.md) | Act 1 boss | 95 of 96 | -2.11 ±1.32 | (-0.10 ±1.69) | 1,000 |
| [Shell Parasite](../enemies/shell-parasite.md) | Act 2 hallway | 98 of 99 | -1.74 ±0.57 | (-0.10 ±0.20) | 1,000 |
| [The Champ](../enemies/the-champ.md) | Act 2 boss | 101 of 102 | -2.02 ±0.80 | (-0.10 ±0.45) | 1,000 |
| [The Collector](../enemies/the-collector.md) | Act 2 boss | 101 of 102 | -3.04 ±1.08 | (-0.50 ±0.92) | 1,000 |
| [The Heart](../enemies/the-heart.md) | Act 4 | 107 of 108 | -2.59 ±1.25 | (+0.50 ±1.04) | 1,000 |
| [Looter](../enemies/looter.md) | Act 1 hallway | 96 of 96 | -0.90 ±0.31 | 0 | 1,000 |
| [Spheric Guardian](../enemies/spheric-guardian.md) | Act 2 hallway | 99 of 99 | -1.49 ±0.57 | (-0.10 ±0.20) | 1,000 |
| [Gremlin Leader](../enemies/gremlin-leader.md) | Act 2 elite | 102 of 102 | -1.73 ±0.94 | (+0.20 ±0.40) | 1,000 |
| [Bronze Automaton](../enemies/bronze-automaton.md) | Act 2 boss | 102 of 102 | -3.22 ±1.02 | -0.80 ±0.56 | 1,000 |
| [The Guardian](../enemies/the-guardian.md) | Act 1 boss | 96 of 96 | -3.46 ±1.08 | (-0.30 ±0.77) | 1,000 |

</details>

## Against the bosses

The same test for every boss and Act 4 fight, whether the card does well there or not. Act 3 has two boss fights in a row: only the first is tested, and on fewer decks. (Brackets) = cannot be told from zero.

![Against the bosses](charts/strike-tested-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss tested | Place among cards | HP saved | Deaths avoided per 100 | Decks tested |
|---|---:|---:|---:|---:|
| Act 1: [Slime Boss](../enemies/slime-boss.md) | 93 of 96 | -1.59 ±1.21 | (0.00 ±1.20) | 1,000 |
| Act 1: [The Guardian](../enemies/the-guardian.md) | 96 of 96 | -3.46 ±1.08 | (-0.30 ±0.77) | 1,000 |
| Act 1: [Hexaghost](../enemies/hexaghost.md) | 95 of 96 | -2.11 ±1.32 | (-0.10 ±1.69) | 1,000 |
| Act 2: [Bronze Automaton](../enemies/bronze-automaton.md) | 102 of 102 | -3.22 ±1.02 | -0.80 ±0.56 | 1,000 |
| Act 2: [The Champ](../enemies/the-champ.md) | 101 of 102 | -2.02 ±0.80 | (-0.10 ±0.45) | 1,000 |
| Act 2: [The Collector](../enemies/the-collector.md) | 101 of 102 | -3.04 ±1.08 | (-0.50 ±0.92) | 1,000 |
| Act 3: [Awakened One](../enemies/awakened-one.md) | 100 of 107 | -1.31 ±1.05 | (+0.21 ±0.41) | 484 |
| Act 3: [Time Eater](../enemies/time-eater.md) | 105 of 107 | -1.39 ±0.91 | 0 | 484 |
| Act 3: [Donu and Deca](../enemies/donu-and-deca.md) | 99 of 107 | -0.76 ±0.70 | 0 | 484 |
| Act 4: [Shield and Spear](../enemies/shield-and-spear.md) | 103 of 108 | -1.54 ±0.78 | (-0.10 ±0.20) | 1,000 |
| Act 4: [The Heart](../enemies/the-heart.md) | 107 of 108 | -2.59 ±1.25 | (+0.50 ±1.04) | 1,000 |

</details>

## Events

What events (Neow included) did to copies of this card across all 5M games (Neow includes what the relic it gave did, such as Pandora's Box). Normal card rewards after an event's fight are not counted. "Changed" = removed, transformed or upgraded; over 100 means more than one copy per visit.

<details>
<summary title="Show the table">▦ Table</summary>

| Event | Added | Removed | Transformed | Upgraded | Changed per 100 visits holding it | Visits holding it |
|---|---:|---:|---:|---:|---:|---:|
| [Neow](../neow/README.md) | – | 2.3M | 646k | 30k | 60 | 5.0M |
| [Augmenter](../events/augmenter.md) | – | – | 912k | – | 172 | 531k |
| [Living Wall](../events/living-wall.md) | – | 97k | 459k | 210 | 84 | 665k |
| [Wing Statue](../events/wing-statue.md) | – | 517k | – | – | 85 | 607k |
| [Ancient Writing](../events/ancient-writing.md) | – | 287k | – | 212k | 95 | 527k |
| [Transmogrifier](../events/transmogrifier.md) | – | – | 371k | – | 93 | 399k |
| [Old Beggar](../events/old-beggar.md) | – | 369k | – | – | 89 | 416k |
| [Purifier](../events/purifier.md) | – | 365k | – | – | 90 | 404k |
| [The Cleric](../events/the-cleric.md) | – | 319k | – | – | 59 | 540k |
| [Shining Light](../events/shining-light.md) | – | – | – | 250k | 41 | 607k |

</details>

Outside events: campfire upgrades 12k (0.2 per 100 runs that had it), shop removals 8.9M (177.5 per 100). n = 5.0M runs had it.
