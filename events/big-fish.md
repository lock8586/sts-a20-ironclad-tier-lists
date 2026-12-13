# Big Fish

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/big-fish.html)** · hover for exact numbers, sortable tables

**Tier B**, ranked 13 of 50. Running into it is worth +0.59 ±0.07 Heart wins per 100 runs, against running into another event (604k visits).

**Where:** Act 1.

- **Banana / Box / Donut:** the AI presses Donut 74% of the time. Matched on the state, Donut goes with +0.87 ±0.20 more wins per 100 than the other buttons.

## What each button does

Pick one of three gifts.

- **Banana:** Heal a third of max HP.
- **Donut:** Gain 5 max HP.
- **Box:** Gain a random relic and the Regret curse.

On average a visit changes HP by +9.3, max HP by +3.7 and gold by 0 (up to the event's last button), and the deck by 0.00 cards (from arrival to the next floor). 604k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Donut | +5.0 | +5.0 | 0 | 0.00 | 0.00 | – | 448k |
| Banana | +23.0 | 0.0 | 0 | 0.00 | 0.00 | – | 146k |
| Box | +0.3 | +0.3 | +2 | 0.00 | 1.00 | – | 11k |

</details>

## Which button, and when

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Banana / Box / Donut

**Banana / Box / Donut:** the AI presses Donut 74% of the time. Matched on the state, Donut goes with +0.87 ±0.20 more wins per 100 than the other buttons.

![Banana / Box / Donut](charts/big-fish-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Donut | +0.87 ±0.20 | 74.2% | 604k | 94.3% |
| Banana | -1.01 ±0.21 | 24.1% | 604k | 93.0% |
| Box | (+0.30 ±0.46) | 1.7% | 604k | 94.6% |

</details>

How often the AI presses each, by the state it arrived in:

<details>
<summary title="Show the table">▦ Table</summary>

| State | Donut | Banana | Box | n screens |
|---|---:|---:|---:|---:|
| Act 1 | 74% | 24% | 2% | 604k |
| HP under 35% | 9% | 88% | 2% | 10k |
| HP 35-59% | 24% | 73% | 3% | 62k |
| HP 60-84% | 52% | 45% | 2% | 202k |
| HP 85%+ | 99% | 0% | 1% | 331k |
| Gold under 75 | 79% | 20% | 1% | 159k |
| Gold 75-199 | 74% | 24% | 2% | 337k |
| Gold 200+ | 68% | 30% | 2% | 108k |

</details>

## Running into it

![Running into it](charts/big-fish-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | B | +0.59 ±0.07 | 604k |
| First half of the act | – | +0.52 ±0.08 | 422k |
| Second half of the act | – | +0.74 ±0.12 | 182k |
| HP under 35% | – | +5.44 ±0.73 | 10k |
| HP 35-59% | – | +1.81 ±0.24 | 62k |
| HP 60-84% | – | +0.66 ±0.12 | 202k |
| HP 85%+ | – | +0.17 ±0.09 | 331k |
| Gold under 35 | – | +0.54 ±0.20 | 67k |
| Gold 35-49 | – | +0.78 ±0.26 | 39k |
| Gold 50-74 | – | +0.74 ±0.23 | 53k |
| Gold 75-149 | – | +0.49 ±0.10 | 267k |
| Gold 150-299 | – | +0.68 ±0.14 | 142k |
| Gold 300+ | – | +0.63 ±0.26 | 37k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/big-fish-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +0.49 ±0.11 | 212k | yes |
| [Hexaghost](boss-hexaghost.md) | +0.65 ±0.12 | 193k |  |
| [Slime Boss](boss-slime-boss.md) | +0.64 ±0.11 | 199k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/big-fish-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Barricade](../cards/barricade.md) | card | +1.79 ±0.58 | +0.59 | +1.20 ±0.59 | +0.58 ±0.07 | 8,030 |
| [Omamori](../relics/omamori.md) | relic | +1.70 ±0.50 | +0.64 | +1.06 ±0.50 | +0.57 ±0.07 | 12k |

</details>

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/big-fish-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -1.0 ±0.1 | +0.14 ±0.04 | 212k |
| Act 1: Hexaghost | -2.5 ±0.1 | +0.22 ±0.06 | 192k |
| Act 1: Slime Boss | -0.9 ±0.1 | +0.18 ±0.04 | 198k |

</details>

## Guides that mention it

- **Relics:** [Akabeko](../relics/akabeko.md), [Anchor](../relics/anchor.md), [Ancient Tea Set](../relics/ancient-tea-set.md), [Art of War](../relics/art-of-war.md), [Bag of Marbles](../relics/bag-of-marbles.md), [Bag of Preparation](../relics/bag-of-preparation.md), [Bird-Faced Urn](../relics/bird-faced-urn.md), [Blood Vial](../relics/blood-vial.md), [Blue Candle](../relics/blue-candle.md), [Bronze Scales](../relics/bronze-scales.md), [Calipers](../relics/calipers.md), [Captain's Wheel](../relics/captain-s-wheel.md), [Centennial Puzzle](../relics/centennial-puzzle.md), [Ceramic Fish](../relics/ceramic-fish.md), [Champion Belt](../relics/champion-belt.md), [Charon's Ashes](../relics/charon-s-ashes.md), [Darkstone Periapt](../relics/darkstone-periapt.md), [Dead Branch](../relics/dead-branch.md), [Dream Catcher](../relics/dream-catcher.md), [Du-Vu Doll](../relics/du-vu-doll.md), [Eternal Feather](../relics/eternal-feather.md), [Fossilized Helix](../relics/fossilized-helix.md), [Frozen Egg](../relics/frozen-egg.md), [Gambling Chip](../relics/gambling-chip.md), [Ginger](../relics/ginger.md), [Girya](../relics/girya.md), [Gremlin Horn](../relics/gremlin-horn.md), [Happy Flower](../relics/happy-flower.md), [Horn Cleat](../relics/horn-cleat.md), [Ice Cream](../relics/ice-cream.md), [Incense Burner](../relics/incense-burner.md), [Ink Bottle](../relics/ink-bottle.md), [Juzu Bracelet](../relics/juzu-bracelet.md), [Kunai](../relics/kunai.md), [Lantern](../relics/lantern.md), [Letter Opener](../relics/letter-opener.md), [Magic Flower](../relics/magic-flower.md), [Matryoshka](../relics/matryoshka.md), [Maw Bank](../relics/maw-bank.md), [Meal Ticket](../relics/meal-ticket.md), [Meat on the Bone](../relics/meat-on-the-bone.md), [Mercury Hourglass](../relics/mercury-hourglass.md), [Molten Egg](../relics/molten-egg.md), [Mummified Hand](../relics/mummified-hand.md), [Nunchaku](../relics/nunchaku.md), [Oddly Smooth Stone](../relics/oddly-smooth-stone.md), [Orichalcum](../relics/orichalcum.md), [Ornamental Fan](../relics/ornamental-fan.md), [Pantograph](../relics/pantograph.md), [Paper Phrog](../relics/paper-phrog.md), [Peace Pipe](../relics/peace-pipe.md), [Pear](../relics/pear.md), [Pen Nib](../relics/pen-nib.md), [Pocketwatch](../relics/pocketwatch.md), [Potion Belt](../relics/potion-belt.md), [Prayer Wheel](../relics/prayer-wheel.md), [Preserved Insect](../relics/preserved-insect.md), [Question Card](../relics/question-card.md), [Red Skull](../relics/red-skull.md), [Regal Pillow](../relics/regal-pillow.md), [Self-Forming Clay](../relics/self-forming-clay.md), [Shuriken](../relics/shuriken.md), [Singing Bowl](../relics/singing-bowl.md), [Smiling Mask](../relics/smiling-mask.md), [Stone Calendar](../relics/stone-calendar.md), [Strawberry](../relics/strawberry.md), [Strike Dummy](../relics/strike-dummy.md), [Sundial](../relics/sundial.md), [The Boot](../relics/the-boot.md), [The Courier](../relics/the-courier.md), [Thread and Needle](../relics/thread-and-needle.md), [Tiny Chest](../relics/tiny-chest.md), [Torii](../relics/torii.md), [Toxic Egg](../relics/toxic-egg.md), [Toy Ornithopter](../relics/toy-ornithopter.md), [Tungsten Rod](../relics/tungsten-rod.md), [Vajra](../relics/vajra.md), [War Paint](../relics/war-paint.md), [White Beast Statue](../relics/white-beast-statue.md).
