# The Mausoleum

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/the-mausoleum.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 40 of 50. Running into it is worth -0.73 ±0.05 Heart wins per 100 runs, against running into another event (653k visits).

**Where:** Act 2.

- **Leave / Open Coffin:** the AI presses Leave 87% of the time. Matched on the state, Leave goes with +1.90 ±0.17 more wins per 100 than the other buttons.

## What each button does

A sealed coffin.

- **Open Coffin:** Gain a relic and the Writhe curse.
- **Leave:** Nothing.

On average a visit changes HP by +0.2, max HP by +0.2 and gold by 0 (up to the event's last button), and the deck by +0.06 cards (from arrival to the next floor). 653k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 569k |
| Open Coffin | +1.6 | +1.6 | +2 | +0.44 | 1.00 | – | 84k |

</details>

## Which button, and when

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Leave / Open Coffin

**Leave / Open Coffin:** the AI presses Leave 87% of the time. Matched on the state, Leave goes with +1.90 ±0.17 more wins per 100 than the other buttons.

![Leave / Open Coffin](charts/the-mausoleum-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Leave | +1.90 ±0.17 | 87.1% | 653k | 94.9% |
| Open Coffin | -1.90 ±0.17 | 12.9% | 653k | 92.6% |

</details>

How often the AI presses each, by the state it arrived in:

<details>
<summary title="Show the table">▦ Table</summary>

| State | Leave | Open Coffin | n screens |
|---|---:|---:|---:|
| Act 2 | 87% | 13% | 653k |
| HP under 35% | 82% | 18% | 8,184 |
| HP 35-59% | 85% | 15% | 48k |
| HP 60-84% | 86% | 14% | 193k |
| HP 85%+ | 88% | 12% | 404k |
| Gold under 75 | 89% | 11% | 148k |
| Gold 75-199 | 88% | 12% | 253k |
| Gold 200+ | 85% | 15% | 252k |

</details>

## Running into it

![Running into it](charts/the-mausoleum-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.73 ±0.05 | 653k |
| First half of the act | – | -0.75 ±0.07 | 459k |
| Second half of the act | – | -0.69 ±0.09 | 194k |
| HP under 35% | – | -1.18 ±0.94 | 8,172 |
| HP 35-59% | – | -1.45 ±0.29 | 48k |
| HP 60-84% | – | -0.99 ±0.11 | 193k |
| HP 85%+ | – | -0.51 ±0.05 | 404k |
| Gold under 35 | – | -1.03 ±0.19 | 60k |
| Gold 35-49 | – | -0.78 ±0.25 | 33k |
| Gold 50-74 | – | -0.91 ±0.19 | 55k |
| Gold 75-149 | – | -0.67 ±0.11 | 153k |
| Gold 150-299 | – | -0.73 ±0.08 | 251k |
| Gold 300+ | – | -0.53 ±0.13 | 102k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/the-mausoleum-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Champ](boss-the-champ.md) | -0.65 ±0.09 | 219k | yes |
| [The Collector](boss-the-collector.md) | -0.79 ±0.10 | 217k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | -0.75 ±0.09 | 216k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/the-mausoleum-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Omamori](../relics/omamori.md) | relic | +0.24 ±0.20 | -0.83 | +1.07 ±0.21 | -0.79 ±0.06 | 49k |

</details>

**Worse with**

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/the-mausoleum-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 2: The Champ | -0.7 ±0.1 | -0.13 ±0.03 | 217k |
| Act 2: The Collector | -1.0 ±0.1 | -0.31 ±0.05 | 215k |
| Act 2: Bronze Automaton | -0.9 ±0.1 | -0.23 ±0.04 | 214k |

</details>

## Guides that mention it

- **Relics:** [Akabeko](../relics/akabeko.md), [Anchor](../relics/anchor.md), [Ancient Tea Set](../relics/ancient-tea-set.md), [Art of War](../relics/art-of-war.md), [Bag of Marbles](../relics/bag-of-marbles.md), [Bag of Preparation](../relics/bag-of-preparation.md), [Bird-Faced Urn](../relics/bird-faced-urn.md), [Blood Vial](../relics/blood-vial.md), [Blue Candle](../relics/blue-candle.md), [Bronze Scales](../relics/bronze-scales.md), [Calipers](../relics/calipers.md), [Captain's Wheel](../relics/captain-s-wheel.md), [Centennial Puzzle](../relics/centennial-puzzle.md), [Ceramic Fish](../relics/ceramic-fish.md), [Champion Belt](../relics/champion-belt.md), [Charon's Ashes](../relics/charon-s-ashes.md), [Darkstone Periapt](../relics/darkstone-periapt.md), [Dead Branch](../relics/dead-branch.md), [Dream Catcher](../relics/dream-catcher.md), [Du-Vu Doll](../relics/du-vu-doll.md), [Eternal Feather](../relics/eternal-feather.md), [Fossilized Helix](../relics/fossilized-helix.md), [Frozen Egg](../relics/frozen-egg.md), [Gambling Chip](../relics/gambling-chip.md), [Ginger](../relics/ginger.md), [Girya](../relics/girya.md), [Gremlin Horn](../relics/gremlin-horn.md), [Happy Flower](../relics/happy-flower.md), [Horn Cleat](../relics/horn-cleat.md), [Ice Cream](../relics/ice-cream.md), [Incense Burner](../relics/incense-burner.md), [Ink Bottle](../relics/ink-bottle.md), [Juzu Bracelet](../relics/juzu-bracelet.md), [Kunai](../relics/kunai.md), [Lantern](../relics/lantern.md), [Letter Opener](../relics/letter-opener.md), [Lizard Tail](../relics/lizard-tail.md), [Magic Flower](../relics/magic-flower.md), [Mango](../relics/mango.md), [Matryoshka](../relics/matryoshka.md), [Maw Bank](../relics/maw-bank.md), [Meal Ticket](../relics/meal-ticket.md), [Meat on the Bone](../relics/meat-on-the-bone.md), [Mercury Hourglass](../relics/mercury-hourglass.md), [Molten Egg](../relics/molten-egg.md), [Mummified Hand](../relics/mummified-hand.md), [Nunchaku](../relics/nunchaku.md), [Oddly Smooth Stone](../relics/oddly-smooth-stone.md), [Old Coin](../relics/old-coin.md), [Omamori](../relics/omamori.md), [Orichalcum](../relics/orichalcum.md), [Ornamental Fan](../relics/ornamental-fan.md), [Pantograph](../relics/pantograph.md), [Paper Phrog](../relics/paper-phrog.md), [Peace Pipe](../relics/peace-pipe.md), [Pear](../relics/pear.md), [Pen Nib](../relics/pen-nib.md), [Pocketwatch](../relics/pocketwatch.md), [Potion Belt](../relics/potion-belt.md), [Prayer Wheel](../relics/prayer-wheel.md), [Preserved Insect](../relics/preserved-insect.md), [Question Card](../relics/question-card.md), [Red Skull](../relics/red-skull.md), [Regal Pillow](../relics/regal-pillow.md), [Self-Forming Clay](../relics/self-forming-clay.md), [Shovel](../relics/shovel.md), [Shuriken](../relics/shuriken.md), [Singing Bowl](../relics/singing-bowl.md), [Smiling Mask](../relics/smiling-mask.md), [Stone Calendar](../relics/stone-calendar.md), [Strawberry](../relics/strawberry.md), [Strike Dummy](../relics/strike-dummy.md), [Sundial](../relics/sundial.md), [The Boot](../relics/the-boot.md), [The Courier](../relics/the-courier.md), [Thread and Needle](../relics/thread-and-needle.md), [Tiny Chest](../relics/tiny-chest.md), [Torii](../relics/torii.md), [Toxic Egg](../relics/toxic-egg.md), [Toy Ornithopter](../relics/toy-ornithopter.md), [Tungsten Rod](../relics/tungsten-rod.md), [Turnip](../relics/turnip.md), [Unceasing Top](../relics/unceasing-top.md), [Vajra](../relics/vajra.md), [War Paint](../relics/war-paint.md), [White Beast Statue](../relics/white-beast-statue.md), [Wing Boots](../relics/wing-boots.md).
