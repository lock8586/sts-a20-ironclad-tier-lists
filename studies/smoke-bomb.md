# Does the AI really throw Smoke Bomb at once?

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

[Smoke Bomb](../potions/smoke-bomb.md) escapes a fight that is not a boss fight, and gives up its card, gold and other rewards. You might expect it to be kept for a fight that looks deadly.

## The short answer

**Yes. It throws it in the first fight it can leave, almost always on turn 1.** Of the hallway and elite fights it walked into holding one, it threw it in 99.7% and 99.8%.

![How often it was thrown](charts/smoke-bomb-fights.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Fight entered holding it | Fights | Thrown |
|---|---:|---:|
| Hallway | 403k | 99.7% |
| Elite | 119k | 99.8% |
| Event fight | 13k | 72.4% |
| Boss | 92k | 0% |

</details>

- **On turn 1:** 98.6% of 536k throws.
- **Not as a rescue:** 92% of throws are at 60% HP or more, and 0.7% under 30%.
- **Whatever the enemy:** every hallway fight is between 97% and 100%.
- **Bosses:** it cannot be used. That includes the event fights that are boss fights, which is why event fights are lower.

## Is that a mistake?

This study cannot say. What the games do show:

- Getting a Smoke Bomb as a fight drop, against getting another potion, costs about 1.9 Heart wins per 100 runs, the worst of the 33 potions ([Smoke Bomb guide](../potions/smoke-bomb.md#rating)).
- The AI almost never buys one in a shop.

That cost can come from the potion itself (skipping a fight skips its rewards) or from how early the AI uses it. Telling the two apart needs the same games replayed with the bomb held back for elites or low HP. That has not been run.

## By enemy

<details>
<summary title="Show the table">▦ Table</summary>

| Enemy | Fight | Thrown | Fights entered holding it |
|---|---:|---:|---:|
| [Shield and Spear](../enemies/shield-and-spear.md) | Act 4 elite | 94.7% | 3,524 |
| [Lots of Slimes](../enemies/lots-of-slimes.md) | Act 1 hallway | 96.9% | 5,259 |
| [3 Louse](../enemies/3-louse.md) | Act 1 hallway | 97.3% | 9,894 |
| [Gremlin Gang](../enemies/gremlin-gang.md) | Act 1 hallway | 98.1% | 5,672 |
| [2 Louse](../enemies/2-louse.md) | Act 1 hallway | 98.5% | 13k |
| [2 Fungi Beasts](../enemies/2-fungi-beasts.md) | Act 1 hallway | 99.0% | 10k |
| [Exordium Wildlife](../enemies/exordium-wildlife.md) | Act 1 hallway | 99.4% | 8,183 |
| [Looter](../enemies/looter.md) | Act 1 hallway | 99.5% | 11k |
| [Red Slaver](../enemies/red-slaver.md) | Act 1 hallway | 99.7% | 5,911 |
| [Blue Slaver](../enemies/blue-slaver.md) | Act 1 hallway | 99.8% | 11k |
| [Small Slimes](../enemies/small-slimes.md) | Act 1 hallway | 99.8% | 13k |
| [Slavers](../enemies/slavers.md) | Act 2 elite | 99.8% | 11k |
| [3 Shapes](../enemies/3-shapes.md) | Act 3 hallway | 99.8% | 20k |
| [Orb Walker](../enemies/orb-walker.md) | Act 3 hallway | 99.9% | 20k |
| [Cultist](../enemies/cultist.md) | Act 1 hallway | 99.9% | 13k |
| [Jaw Worm Horde](../enemies/jaw-worm-horde.md) | Act 3 hallway | 99.9% | 7,566 |
| [3 Cultists](../enemies/3-cultists.md) | Act 2 hallway | 99.9% | 9,135 |
| [3 Darklings](../enemies/3-darklings.md) | Act 3 hallway | 99.9% | 27k |
| [Centurion and Healer](../enemies/centurion-and-healer.md) | Act 2 hallway | 99.9% | 15k |
| [Jaw Worm](../enemies/jaw-worm.md) | Act 1 hallway | 99.9% | 13k |
| [Sentry and Sphere](../enemies/sentry-and-sphere.md) | Act 2 hallway | 99.9% | 6,213 |
| [2 Thieves](../enemies/2-thieves.md) | Act 2 hallway | 99.9% | 13k |
| [3 Sentries](../enemies/3-sentries.md) | Act 1 elite | 99.9% | 17k |
| [Spheric Guardian](../enemies/spheric-guardian.md) | Act 2 hallway | 100.0% | 13k |
| [Exordium Thugs](../enemies/exordium-thugs.md) | Act 1 hallway | 100.0% | 8,333 |
| [4 Shapes](../enemies/4-shapes.md) | Act 3 hallway | 100.0% | 7,272 |
| [Sphere and 2 Shapes](../enemies/sphere-and-2-shapes.md) | Act 3 hallway | 100.0% | 7,688 |
| [Maw](../enemies/maw.md) | Act 3 hallway | 100.0% | 7,722 |
| [3 Byrds](../enemies/3-byrds.md) | Act 2 hallway | 100.0% | 13k |
| [Snake Plant](../enemies/snake-plant.md) | Act 2 hallway | 100.0% | 15k |
| [Cultist and Chosen](../enemies/cultist-and-chosen.md) | Act 2 hallway | 100.0% | 8,715 |
| [Large Slime](../enemies/large-slime.md) | Act 1 hallway | 100.0% | 9,855 |
| [Shell Parasite](../enemies/shell-parasite.md) | Act 2 hallway | 100.0% | 13k |
| [Chosen](../enemies/chosen.md) | Act 2 hallway | 100.0% | 13k |
| [Lagavulin](../enemies/lagavulin.md) | Act 1 elite | 100.0% | 17k |
| [Gremlin Nob](../enemies/gremlin-nob.md) | Act 1 elite | 100.0% | 17k |
| [Gremlin Leader](../enemies/gremlin-leader.md) | Act 2 elite | 100.0% | 12k |
| [Book of Stabbing](../enemies/book-of-stabbing.md) | Act 2 elite | 100.0% | 12k |
| [Snecko](../enemies/snecko.md) | Act 2 hallway | 100.0% | 12k |
| [Giant Head](../enemies/giant-head.md) | Act 3 elite | 100.0% | 10k |
| [Nemesis](../enemies/nemesis.md) | Act 3 elite | 100.0% | 9,852 |
| [Reptomancer](../enemies/reptomancer.md) | Act 3 elite | 100.0% | 9,074 |
| [Shelled Parasite and Fungi](../enemies/shelled-parasite-and-fungi.md) | Act 2 hallway | 100.0% | 8,931 |
| [Writhing Mass](../enemies/writhing-mass.md) | Act 3 hallway | 100.0% | 7,804 |
| [Spire Growth](../enemies/spire-growth.md) | Act 3 hallway | 100.0% | 7,752 |
| [Transient](../enemies/transient.md) | Act 3 hallway | 100.0% | 7,734 |
| [Chosen and Byrds](../enemies/chosen-and-byrds.md) | Act 2 hallway | 100.0% | 5,967 |

</details>

## Method

All 5,000,000 games; 539k of them carried a Smoke Bomb into at least one fight. Counted per fight: was one in a potion slot at the first decision, and was one used during it. These are plain counts of what the AI did, not a comparison.

Code: [smoke_bomb_study.py](../code/smoke_bomb_study.py), [potion_fight_extract.py](../code/potion_fight_extract.py).
