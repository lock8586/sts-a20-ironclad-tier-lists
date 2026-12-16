# Scrap Ooze

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/scrap-ooze.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 35 of 50. Running into it is worth -0.51 ±0.07 Heart wins per 100 runs, against running into another event (605k visits).

**Where:** Act 1.

## The short answer

- **One visit:** it reaches in 2.3 times on average (middle half 1-3) and pays 14 HP.
- **It usually stays until the relic comes out:** it gets the relic in 85% of visits, walks past without reaching in 10% and gives up after at least one miss in 5%.
- **Most common visits:** Reach ×2, relic (24%); Reach, relic (23%); Reach ×3, relic (19%).
- **Does it make sense?** Yes, as far as these numbers go. The odds improve with every miss, so once it starts it nearly always keeps going. It gives up mostly before the first reach when HP is low, or deep into a run of misses when the HP price has piled up.

## A whole visit

Here one button can be pressed again and again, so these follow each of 605k visits from arrival to the end. They are the AI's choices, not a test of which is best.

The first reach costs 5 HP and works 26% of the time. Every miss makes the next one cost 1 HP more and work 10 points more often: 36%, 46%, 56%, 66%, 76%, 86%, 96%, then always.

### How the visit ends

![How the visit ends](charts/scrap-ooze-how-it-ended.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| How it ended | Visits | Share |
|---|---:|---:|
| Relic on reach 1 | 141k | 23% |
| Relic on reach 2 | 143k | 24% |
| Relic on reach 3 | 115k | 19% |
| Relic on reach 4 | 72k | 12% |
| Relic on reach 5 | 33k | 5% |
| Relic on reach 6 | 10k | 2% |
| Relic on reach 7 or later | 1,953 | <1% |
| Left without reaching | 62k | 10% |
| Left after 1 miss | 4,240 | 1% |
| Left after 2 misses | 5,498 | 1% |
| Left after 3 misses | 7,175 | 1% |
| Left after 4 or more misses | 11k | 2% |
| Died reaching in | 406 | <1% |

</details>

### Most common visits

![Most common visits](charts/scrap-ooze-in-order.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| In order | Visits | Share |
|---|---:|---:|
| Reach ×2, relic | 143k | 24% |
| Reach, relic | 141k | 23% |
| Reach ×3, relic | 115k | 19% |
| Reach ×4, relic | 72k | 12% |
| Leave | 62k | 10% |
| Reach ×5, relic | 33k | 5% |
| Reach ×6, relic | 10k | 2% |
| Reach ×3, Leave | 7,175 | 1% |
| Reach ×4, Leave | 5,818 | 1% |
| Reach ×2, Leave | 5,498 | 1% |

</details>

The ten above are 98% of all visits.

### When it keeps reaching

Each time it had the choice, by the state at that moment. HP is the HP it had just before pressing.

![When it keeps reaching](charts/scrap-ooze-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Reach | Leave | n screens |
|---|---:|---:|---:|
| HP: under 13 | 41% | 59% | 4,697 |
| HP: 13-20 | 57% | 43% | 15k |
| HP: 21-30 | 77% | 23% | 52k |
| HP: 31-45 | 89% | 11% | 228k |
| HP: 46-60 | 95% | 5% | 508k |
| HP: 61+ | 98% | 2% | 667k |
| Max HP: under 70 | 94% | 6% | 218k |
| Max HP: 70-84 | 94% | 6% | 1.2M |
| Max HP: 85-99 | 94% | 6% | 52k |
| Max HP: 100+ | 94% | 6% | 1,174 |
| Reach: number 1 | 90% | 10% | 605k |
| Reach: number 2 | 99% | 1% | 402k |
| Reach: number 3 | 98% | 2% | 255k |
| Reach: number 4 | 95% | 5% | 135k |
| Reach: number 5 | 90% | 10% | 56k |
| Reach: number 6 | 80% | 20% | 17k |
| Reach: number 7 or later | 64% | 36% | 3,635 |

</details>

### When it gives up

The share that leaves instead of going on, by HP now and which reach is next.

<details>
<summary title="Show the table">▦ Table</summary>

| HP now | Reach 1 | Reach 2 | Reach 3 | Reach 4 | Reach 5 | Reach 6+ |
|---|---:|---:|---:|---:|---:|---:|
| HP under 13 | 86% | – | 24% | 49% | 59% | 74% |
| HP 13-20 | 77% | 13% | 15% | 31% | 43% | 55% |
| HP 21-30 | 56% | 7% | 8% | 15% | 20% | 23% |
| HP 31-45 | 31% | 3% | 4% | 6% | 6% | 9% |
| HP 46-60 | 14% | 1% | 1% | 3% | 4% | – |
| HP 61+ | 4% | <1% | 1% | 2% | – | – |

</details>

### How far it goes, by how it arrived

Average reaches in a visit, by the state on arrival.

![How far it goes, by how it arrived](charts/scrap-ooze-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived with | Average reaches | Got the relic | HP paid | n visits |
|---|---:|---:|---:|---:|
| HP: under 35% | 0.66 | 22% | 3.8 | 8,826 |
| HP: 35-59% | 1.57 | 56% | 9.3 | 57k |
| HP: 60-84% | 2.21 | 82% | 13.5 | 201k |
| HP: 85%+ | 2.50 | 94% | 15.4 | 338k |
| Gold: under 75 | 2.26 | 84% | 13.9 | 160k |
| Gold: 75-199 | 2.32 | 86% | 14.2 | 336k |
| Gold: 200+ | 2.25 | 83% | 13.8 | 110k |
| Max HP: under 70 | 2.29 | 85% | 14.0 | 89k |
| Max HP: 70-84 | 2.29 | 85% | 14.0 | 494k |
| Max HP: 85-99 | 2.31 | 86% | 14.1 | 21k |
| Floor: first half of the act | 2.34 | 88% | 14.4 | 423k |
| Floor: second half of the act | 2.17 | 80% | 13.1 | 182k |
| Free potion slots: 0 | 2.37 | 88% | 14.5 | 151k |
| Free potion slots: 1 | 2.29 | 85% | 14.0 | 279k |
| Free potion slots: 2 or more | 2.22 | 83% | 13.6 | 175k |

</details>

### HP it pays

14.0 HP a visit on average (15.4 in visits that got the relic).

![HP it pays](charts/scrap-ooze-hp-paid-in-the-visit.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP paid in the visit | Visits | Share |
|---|---:|---:|
| nothing | 62k | 10% |
| 1-9 HP | 146k | 24% |
| 10-19 HP | 269k | 45% |
| 20-29 HP | 77k | 13% |
| 30-39 HP | 37k | 6% |
| 40-49 HP | 11k | 2% |
| 50+ HP | 2,213 | <1% |

</details>

### HP it has left when it leaves

Only visits that walked out without the relic.

![HP it has left when it leaves](charts/scrap-ooze-hp-left.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP left | Visits | Share |
|---|---:|---:|
| 10 or less | 1,762 | 2% |
| 11-20 | 7,324 | 8% |
| 21-30 | 12k | 13% |
| 31-40 | 16k | 17% |
| 41-50 | 20k | 22% |
| 51-60 | 17k | 19% |
| 61 or more | 16k | 18% |

</details>

## What each button does

A slime with a relic inside.

- **Reach Inside:** Take damage for a small chance of a relic.
- **Deeper:** Try again: more damage, better chance.
- **Leave:** Stop.

The table and the comparison further down count one press at a time, not a whole visit.

On average a visit changes HP by -13.6, max HP by +0.3 and gold by +2 (up to the event's last button), and the deck by 0.00 cards (from arrival to the next floor). 605k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Deeper | -6.7 | +0.1 | +1 | 0.00 | 0.94 | – | 842k |
| Reach Inside | -4.9 | +0.1 | 0 | 0.00 | 0.95 | – | 543k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 89k |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Deeper / Leave

**Deeper / Leave:** the AI presses Deeper 97% of the time. No button can be shown to do better than the others.

![Deeper / Leave](charts/scrap-ooze-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Deeper | (-0.20 ±0.41) | 96.8% | 869k | 91.8% |
| Leave | (+0.20 ±0.41) | 3.2% | 869k | 88.1% |

</details>

### Leave / Reach Inside

**Leave / Reach Inside:** the AI presses Reach Inside 90% of the time. Matched on the state, Reach Inside goes with +0.99 ±0.25 more wins per 100 than the other buttons.

![Leave / Reach Inside](charts/scrap-ooze-by-button-screen-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Reach Inside | +0.99 ±0.25 | 89.8% | 605k | 93.3% |
| Leave | -0.99 ±0.25 | 10.2% | 605k | 90.1% |

</details>

## Best and worst relics to get

Which one you get is random. Wins per 100 = extra Heart kills per 100 runs that got it, against runs that got something else from this event, matched on act, half of the act, HP and boss. 0 is an average result, so a minus means worse than the others, not worse than nothing. A run cannot be given a relic it already has, so treat small differences with care.

![Best and worst relics to get](../images/events-got-scrap-ooze.jpg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | Tier | Wins per 100 | vs The Guardian | vs Hexaghost | vs Slime Boss | n |
|---|---:|---:|---:|---:|---:|---:|
| [Pocketwatch](../relics/pocketwatch.md) | S | +5.37 ±0.87 | – | – | – | 3,152 |
| [Dead Branch](../relics/dead-branch.md) | S | +4.80 ±0.86 | – | – | – | 3,157 |
| [Lizard Tail](../relics/lizard-tail.md) | S | +3.48 ±0.87 | – | – | – | 3,117 |
| [Ice Cream](../relics/ice-cream.md) | S | +3.19 ±0.86 | – | – | – | 3,157 |
| [Captain's Wheel](../relics/captain-s-wheel.md) | S | +3.13 ±0.87 | – | – | – | 3,123 |
| [Prayer Wheel](../relics/prayer-wheel.md) | S | +3.08 ±0.89 | – | – | – | 3,012 |
| [Thread and Needle](../relics/thread-and-needle.md) | A | +2.89 ±0.88 | – | – | – | 3,081 |
| [Toxic Egg](../relics/toxic-egg.md) | A | +2.84 ±0.62 | +2.7 ±1.0 | +2.9 ±1.2 | +2.9 ±1.1 | 6,232 |
| [Mercury Hourglass](../relics/mercury-hourglass.md) | A | +2.61 ±0.62 | +2.0 ±1.0 | +2.9 ±1.2 | +2.9 ±1.1 | 6,244 |
| [Charon's Ashes](../relics/charon-s-ashes.md) | A | +2.59 ±0.89 | – | – | – | 3,010 |
| [Horn Cleat](../relics/horn-cleat.md) | A | +2.53 ±0.61 | +2.6 ±1.0 | +2.6 ±1.2 | +2.4 ±1.1 | 6,350 |
| [Fossilized Helix](../relics/fossilized-helix.md) | A | +2.50 ±0.88 | – | – | – | 3,044 |
| [Self-Forming Clay](../relics/self-forming-clay.md) | A | +2.45 ±0.62 | +1.9 ±1.0 | +3.0 ±1.2 | +2.5 ±1.1 | 6,260 |
| [Gambling Chip](../relics/gambling-chip.md) | A | +2.38 ±0.86 | – | – | – | 3,141 |
| [Red Skull](../relics/red-skull.md) | A | +2.30 ±0.54 | +1.4 ±0.9 | +3.5 ±1.0 | +2.1 ±0.9 | 8,063 |
| [Centennial Puzzle](../relics/centennial-puzzle.md) | A | +2.25 ±0.54 | +1.9 ±0.9 | +2.4 ±1.0 | +2.5 ±0.9 | 8,104 |
| [Tungsten Rod](../relics/tungsten-rod.md) | A | +2.16 ±0.87 | – | – | – | 3,140 |
| [Strike Dummy](../relics/strike-dummy.md) | A | +2.14 ±0.62 | +2.0 ±1.0 | +2.9 ±1.2 | +1.6 ±1.1 | 6,234 |
| [Incense Burner](../relics/incense-burner.md) | A | +2.11 ±0.87 | – | – | – | 3,133 |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | A | +1.85 ±0.63 | +1.6 ±1.0 | +2.2 ±1.2 | +1.7 ±1.1 | 6,038 |
| [Orichalcum](../relics/orichalcum.md) | A | +1.72 ±0.54 | +1.3 ±0.9 | +2.4 ±1.0 | +1.4 ±0.9 | 8,054 |
| [Molten Egg](../relics/molten-egg.md) | A | +1.64 ±0.62 | +1.9 ±1.0 | +1.7 ±1.2 | +1.4 ±1.1 | 6,232 |
| [Bag of Preparation](../relics/bag-of-preparation.md) | A | +1.63 ±0.54 | +1.6 ±0.9 | +1.4 ±1.0 | +1.9 ±0.9 | 8,199 |
| [Magic Flower](../relics/magic-flower.md) | A | +1.59 ±0.86 | – | – | – | 3,173 |
| [Old Coin](../relics/old-coin.md) | A | +1.54 ±0.87 | – | – | – | 3,105 |
| [Preserved Insect](../relics/preserved-insect.md) | A | +1.45 ±0.54 | +1.5 ±0.9 | +1.4 ±1.0 | +1.5 ±0.9 | 8,177 |
| [Akabeko](../relics/akabeko.md) | B | +1.31 ±0.55 | +1.4 ±0.9 | +1.5 ±1.0 | +1.1 ±0.9 | 7,959 |
| [Mango](../relics/mango.md) | B | +1.23 ±0.87 | – | – | – | 3,100 |
| [Bronze Scales](../relics/bronze-scales.md) | B | +1.22 ±0.54 | +0.9 ±0.9 | +1.9 ±1.0 | (+0.9 ±0.9) | 8,179 |
| [Happy Flower](../relics/happy-flower.md) | B | +1.20 ±0.54 | (+0.7 ±0.9) | +1.3 ±1.0 | +1.6 ±0.9 | 8,210 |
| [Pen Nib](../relics/pen-nib.md) | B | +1.08 ±0.54 | +1.2 ±0.9 | (+1.0 ±1.0) | +1.0 ±0.9 | 8,197 |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | B | +1.06 ±0.88 | – | – | – | 3,062 |
| [White Beast Statue](../relics/white-beast-statue.md) | B | +0.96 ±0.61 | +1.1 ±1.0 | (+0.4 ±1.1) | +1.3 ±1.1 | 6,382 |
| [Mummified Hand](../relics/mummified-hand.md) | B | +0.90 ±0.61 | (+0.5 ±1.0) | +1.4 ±1.1 | (+0.8 ±1.1) | 6,355 |
| [Du-Vu Doll](../relics/du-vu-doll.md) | B | +0.89 ±0.88 | – | – | – | 3,080 |
| [Vajra](../relics/vajra.md) | B | +0.72 ±0.54 | (+0.7 ±0.9) | +1.3 ±1.0 | (+0.2 ±0.9) | 8,123 |
| [Bag of Marbles](../relics/bag-of-marbles.md) | B | +0.66 ±0.54 | (+0.4 ±0.9) | (+0.3 ±1.0) | +1.3 ±0.9 | 8,132 |
| [Stone Calendar](../relics/stone-calendar.md) | C | (+0.55 ±0.87) | – | – | – | 3,118 |
| [Anchor](../relics/anchor.md) | C | (+0.47 ±0.54) | (+0.5 ±0.9) | +1.0 ±1.0 | (-0.1 ±0.9) | 8,073 |
| [Torii](../relics/torii.md) | C | (+0.28 ±0.88) | – | – | – | 3,046 |
| [Ornamental Fan](../relics/ornamental-fan.md) | C | (+0.22 ±0.62) | (0.0 ±1.0) | (+0.3 ±1.2) | (+0.4 ±1.1) | 6,274 |
| [Question Card](../relics/question-card.md) | C | (+0.20 ±0.61) | (0.0 ±1.0) | (-0.3 ±1.1) | (+0.9 ±1.1) | 6,292 |
| [Champion Belt](../relics/champion-belt.md) | C | (+0.09 ±0.87) | – | – | – | 3,146 |
| [Gremlin Horn](../relics/gremlin-horn.md) | C | (+0.06 ±0.61) | (+0.6 ±1.0) | (-0.9 ±1.2) | (+0.4 ±1.1) | 6,403 |
| [Ink Bottle](../relics/ink-bottle.md) | C | (+0.03 ±0.61) | (+0.1 ±1.0) | (+0.1 ±1.2) | (-0.1 ±1.1) | 6,291 |
| [Frozen Egg](../relics/frozen-egg.md) | C | (-0.04 ±0.61) | (-0.1 ±1.0) | (-0.6 ±1.1) | (+0.6 ±1.1) | 6,390 |
| [Pear](../relics/pear.md) | C | (-0.10 ±0.61) | (-0.6 ±1.0) | (+0.5 ±1.1) | (-0.2 ±1.1) | 6,319 |
| [War Paint](../relics/war-paint.md) | C | (-0.11 ±0.54) | (+0.1 ±0.9) | (+0.4 ±1.0) | (-0.8 ±0.9) | 8,157 |
| [Shuriken](../relics/shuriken.md) | C | (-0.12 ±0.62) | -1.1 ±1.0 | (+0.1 ±1.2) | (+0.7 ±1.1) | 6,234 |
| [Toy Ornithopter](../relics/toy-ornithopter.md) | C | (-0.17 ±0.54) | (-0.1 ±0.9) | (+0.5 ±1.0) | -1.0 ±0.9 | 8,055 |
| [Eternal Feather](../relics/eternal-feather.md) | C | (-0.31 ±0.62) | (-0.3 ±1.0) | (-0.3 ±1.2) | (-0.3 ±1.1) | 6,207 |
| [Lantern](../relics/lantern.md) | C | (-0.38 ±0.55) | -1.0 ±0.9 | (+0.8 ±1.0) | -1.0 ±1.0 | 7,964 |
| [Girya](../relics/girya.md) | C | (-0.42 ±0.87) | – | – | – | 3,097 |
| [Sundial](../relics/sundial.md) | C | (-0.46 ±0.62) | (-0.6 ±1.0) | (-0.4 ±1.2) | (-0.4 ±1.1) | 6,182 |
| [Oddly Smooth Stone](../relics/oddly-smooth-stone.md) | C | (-0.47 ±0.55) | (-0.2 ±0.9) | (-0.7 ±1.0) | (-0.5 ±0.9) | 7,946 |
| [Matryoshka](../relics/matryoshka.md) | C | (-0.49 ±0.61) | (-0.5 ±1.0) | (+0.1 ±1.2) | (-1.0 ±1.1) | 6,346 |
| [Nunchaku](../relics/nunchaku.md) | C | -0.62 ±0.54 | -1.2 ±0.9 | (-0.5 ±1.0) | (-0.1 ±0.9) | 8,143 |
| [Dream Catcher](../relics/dream-catcher.md) | D | -0.86 ±0.54 | -1.1 ±0.9 | -1.1 ±1.0 | (-0.3 ±0.9) | 8,058 |
| [Paper Phrog](../relics/paper-phrog.md) | D | -0.90 ±0.61 | (-1.0 ±1.0) | (-0.9 ±1.1) | (-0.8 ±1.1) | 6,335 |
| [Potion Belt](../relics/potion-belt.md) | D | -0.93 ±0.54 | (-0.5 ±0.9) | (-0.7 ±1.0) | -1.6 ±0.9 | 8,251 |
| [Pantograph](../relics/pantograph.md) | D | -0.94 ±0.62 | (-0.6 ±1.0) | -1.9 ±1.2 | (-0.4 ±1.1) | 6,205 |
| [Wing Boots](../relics/wing-boots.md) | D | -0.96 ±0.88 | – | – | – | 3,016 |
| [Art of War](../relics/art-of-war.md) | D | -1.19 ±0.54 | (-0.6 ±0.9) | -1.7 ±1.0 | -1.3 ±0.9 | 8,018 |
| [Kunai](../relics/kunai.md) | D | -1.30 ±0.62 | (-0.8 ±1.0) | -1.7 ±1.2 | -1.5 ±1.1 | 6,209 |
| [Blood Vial](../relics/blood-vial.md) | D | -1.34 ±0.54 | -1.2 ±0.9 | -1.5 ±1.0 | -1.4 ±0.9 | 8,035 |
| [Peace Pipe](../relics/peace-pipe.md) | D | -1.38 ±0.87 | – | – | – | 3,125 |
| [Strawberry](../relics/strawberry.md) | D | -1.39 ±0.54 | (-0.8 ±0.9) | -2.8 ±1.0 | (-0.7 ±0.9) | 8,177 |
| [Maw Bank](../relics/maw-bank.md) | D | -1.49 ±0.55 | -1.3 ±0.9 | -2.2 ±1.0 | -1.0 ±0.9 | 8,005 |
| [Calipers](../relics/calipers.md) | D | -1.61 ±0.88 | – | – | – | 3,080 |
| [Singing Bowl](../relics/singing-bowl.md) | D | -1.61 ±0.62 | -1.0 ±1.0 | -2.0 ±1.2 | -1.8 ±1.1 | 6,172 |
| [Meal Ticket](../relics/meal-ticket.md) | D | -1.67 ±0.54 | -1.3 ±0.9 | -1.8 ±1.0 | -1.9 ±0.9 | 8,106 |
| [Ceramic Fish](../relics/ceramic-fish.md) | D | -1.68 ±0.54 | (-0.9 ±0.9) | -2.0 ±1.0 | -2.3 ±0.9 | 8,032 |
| [Ancient Tea Set](../relics/ancient-tea-set.md) | D | -1.68 ±0.54 | -2.1 ±0.9 | -1.8 ±1.0 | -1.1 ±0.9 | 8,162 |
| [Regal Pillow](../relics/regal-pillow.md) | D | -1.82 ±0.54 | -1.7 ±0.9 | -2.0 ±1.0 | -1.8 ±0.9 | 8,048 |
| [Letter Opener](../relics/letter-opener.md) | D | -1.90 ±0.61 | (-0.8 ±1.0) | -3.0 ±1.2 | -2.0 ±1.1 | 6,349 |
| [Omamori](../relics/omamori.md) | D | -1.94 ±0.54 | -2.3 ±0.9 | -1.2 ±1.0 | -2.2 ±1.0 | 8,091 |
| [Smiling Mask](../relics/smiling-mask.md) | D | -1.94 ±0.54 | -1.5 ±0.9 | -2.7 ±1.0 | -1.7 ±0.9 | 8,103 |
| [Ginger](../relics/ginger.md) | D | -1.98 ±0.88 | – | – | – | 3,045 |
| [The Courier](../relics/the-courier.md) | D | -2.09 ±0.62 | -2.4 ±1.0 | -1.2 ±1.2 | -2.7 ±1.1 | 6,088 |
| [Unceasing Top](../relics/unceasing-top.md) | F | -2.51 ±0.87 | – | – | – | 3,140 |
| [The Boot](../relics/the-boot.md) | F | -2.74 ±0.55 | -2.2 ±0.9 | -3.3 ±1.0 | -2.7 ±1.0 | 8,038 |
| [Shovel](../relics/shovel.md) | F | -2.83 ±0.87 | – | – | – | 3,079 |
| [Turnip](../relics/turnip.md) | F | -2.94 ±0.89 | – | – | – | 3,002 |
| [Blue Candle](../relics/blue-candle.md) | F | -3.12 ±0.61 | -1.6 ±1.0 | -4.2 ±1.1 | -3.6 ±1.1 | 6,401 |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | F | -3.12 ±0.54 | -2.5 ±0.9 | -4.2 ±1.0 | -2.7 ±0.9 | 8,042 |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | F | -3.34 ±0.61 | -3.4 ±1.0 | -4.0 ±1.1 | -2.7 ±1.1 | 6,330 |
| [Tiny Chest](../relics/tiny-chest.md) | F | -3.69 ±0.54 | -2.8 ±0.9 | -4.3 ±1.0 | -4.0 ±0.9 | 8,069 |

</details>

## Running into it

![Running into it](charts/scrap-ooze-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.51 ±0.07 | 605k |
| First half of the act | – | -0.37 ±0.08 | 423k |
| Second half of the act | – | -0.84 ±0.12 | 182k |
| HP under 35% | – | -3.64 ±0.78 | 8,819 |
| HP 35-59% | – | -1.75 ±0.25 | 57k |
| HP 60-84% | – | -0.72 ±0.12 | 201k |
| HP 85%+ | – | -0.10 ±0.08 | 338k |
| Gold under 35 | – | -0.56 ±0.20 | 68k |
| Gold 35-49 | – | (-0.02 ±0.26) | 40k |
| Gold 50-74 | – | -0.53 ±0.23 | 52k |
| Gold 75-149 | – | -0.49 ±0.10 | 266k |
| Gold 150-299 | – | -0.65 ±0.13 | 142k |
| Gold 300+ | – | -0.54 ±0.25 | 38k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/scrap-ooze-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | -0.48 ±0.11 | 212k |  |
| [Hexaghost](boss-hexaghost.md) | -0.57 ±0.12 | 193k |  |
| [Slime Boss](boss-slime-boss.md) | -0.49 ±0.11 | 200k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

No card or relic passes the bar.

**Worse with**

![Worse with](charts/scrap-ooze-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Fire Breathing](../cards/fire-breathing.md) | card | -1.03 ±0.25 | -0.46 | -0.57 ±0.26 | -0.48 ±0.07 | 41k |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/scrap-ooze-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -0.2 ±0.1 | -0.14 ±0.04 | 210k |
| Act 1: Hexaghost | +0.8 ±0.1 | -0.35 ±0.06 | 191k |
| Act 1: Slime Boss | +0.2 ±0.1 | -0.14 ±0.04 | 198k |

</details>

## Guides that mention it

- **Relics:** 87 guides list it in their Events table ([all relics](../relics/README.md)).
