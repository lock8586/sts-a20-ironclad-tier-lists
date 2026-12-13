# Wheel of Change

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/wheel-of-change.html)** · hover for exact numbers, sortable tables

**Tier D**, ranked 41 of 50. Running into it is worth -0.78 ±0.06 Heart wins per 100 runs, against running into another event (520k visits).

**Where:** Any act.

## What each button does

A wheel decides: gold, a relic, a heal, a curse, a removal or damage.

On average a visit changes HP by -0.4, max HP by +0.1 and gold by +35 (up to the event's last button), and the deck by -0.01 cards (from arrival to the next floor). 520k visits.

It never gives a choice between two buttons, so there is nothing to compare.

## Best and worst prizes

Which one you get is random. Wins per 100 = extra Heart kills per 100 runs that got it, against runs that got something else from this event, matched on act, half of the act, HP and boss. 0 is an average result, so a minus means worse than the others, not worse than nothing.

![Best and worst prizes](../images/events-got-wheel-of-change.jpg)

<details>
<summary title="Show the table">▦ Table</summary>

| Prize | Tier | Wins per 100 | n |
|---|---:|---:|---:|
| Prize! (Obtain a Relic) | A | +1.81 ±0.16 | 86k |
| Prize! (Remove a card from your deck) | A | +1.72 ±0.16 | 87k |
| Prize! (YAY!!!!) | A | +1.64 ±0.16 | 87k |
| Prize! (Heal to full health) | B | +0.66 ±0.16 | 86k |
| Prize? (Lose) | D | -1.55 ±0.16 | 87k |
| Prize? (Curse - Decay) | F | -4.31 ±0.16 | 86k |

</details>

## Running into it

![Running into it](charts/wheel-of-change-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | D | -0.78 ±0.06 | 520k |
| Act 1 | – | -1.24 ±0.12 | 160k |
| Act 2 | – | -0.71 ±0.11 | 162k |
| Act 3 | – | -0.45 ±0.07 | 198k |
| First half of the act | – | -0.77 ±0.07 | 351k |
| Second half of the act | – | -0.79 ±0.10 | 169k |
| HP under 35% | – | -2.17 ±1.05 | 5,483 |
| HP 35-59% | – | -1.49 ±0.35 | 31k |
| HP 60-84% | – | -1.15 ±0.15 | 115k |
| HP 85%+ | – | -0.58 ±0.06 | 369k |
| Gold under 35 | – | -0.96 ±0.21 | 49k |
| Gold 35-49 | – | -1.15 ±0.28 | 26k |
| Gold 50-74 | – | -0.71 ±0.22 | 40k |
| Gold 75-149 | – | -0.97 ±0.11 | 142k |
| Gold 150-299 | – | -0.67 ±0.09 | 187k |
| Gold 300+ | – | -0.46 ±0.13 | 76k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/wheel-of-change-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | -1.07 ±0.20 | 56k | yes |
| [Hexaghost](boss-hexaghost.md) | -1.42 ±0.23 | 51k |  |
| [Slime Boss](boss-slime-boss.md) | -1.25 ±0.21 | 53k |  |
| [The Champ](boss-the-champ.md) | -0.77 ±0.17 | 54k |  |
| [The Collector](boss-the-collector.md) | -0.69 ±0.19 | 54k |  |
| [Bronze Automaton](boss-bronze-automaton.md) | -0.68 ±0.18 | 54k |  |
| [Awakened One](boss-awakened-one.md) | -0.37 ±0.12 | 66k |  |
| [Time Eater](boss-time-eater.md) | -0.50 ±0.12 | 66k |  |
| [Donu and Deca](boss-donu-and-deca.md) | -0.48 ±0.12 | 66k |  |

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

No card or relic passes the bar.

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/wheel-of-change-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | -0.9 ±0.1 | -0.11 ±0.07 | 55k |
| Act 1: Hexaghost | -1.1 ±0.1 | -0.33 ±0.11 | 51k |
| Act 1: Slime Boss | -0.6 ±0.1 | -0.21 ±0.08 | 52k |
| Act 2: The Champ | -0.8 ±0.1 | -0.14 ±0.07 | 54k |
| Act 2: The Collector | -0.9 ±0.1 | -0.30 ±0.10 | 53k |
| Act 2: Bronze Automaton | -0.9 ±0.1 | -0.18 ±0.09 | 54k |
| Act 3: Awakened One | -1.0 ±0.1 | -0.08 ±0.03 | 132k |
| Act 3: Time Eater | -0.9 ±0.1 | -0.09 ±0.03 | 132k |
| Act 3: Donu and Deca | -0.7 ±0.1 | -0.05 ±0.02 | 131k |

</details>

## Guides that mention it

- **Relics:** [Akabeko](../relics/akabeko.md), [Anchor](../relics/anchor.md), [Ancient Tea Set](../relics/ancient-tea-set.md), [Art of War](../relics/art-of-war.md), [Bag of Marbles](../relics/bag-of-marbles.md), [Bag of Preparation](../relics/bag-of-preparation.md), [Blood Vial](../relics/blood-vial.md), [Blue Candle](../relics/blue-candle.md), [Bronze Scales](../relics/bronze-scales.md), [Centennial Puzzle](../relics/centennial-puzzle.md), [Ceramic Fish](../relics/ceramic-fish.md), [Darkstone Periapt](../relics/darkstone-periapt.md), [Dream Catcher](../relics/dream-catcher.md), [Eternal Feather](../relics/eternal-feather.md), [Frozen Egg](../relics/frozen-egg.md), [Gremlin Horn](../relics/gremlin-horn.md), [Happy Flower](../relics/happy-flower.md), [Horn Cleat](../relics/horn-cleat.md), [Ink Bottle](../relics/ink-bottle.md), [Juzu Bracelet](../relics/juzu-bracelet.md), [Kunai](../relics/kunai.md), [Lantern](../relics/lantern.md), [Letter Opener](../relics/letter-opener.md), [Matryoshka](../relics/matryoshka.md), [Maw Bank](../relics/maw-bank.md), [Meal Ticket](../relics/meal-ticket.md), [Meat on the Bone](../relics/meat-on-the-bone.md), [Mercury Hourglass](../relics/mercury-hourglass.md), [Molten Egg](../relics/molten-egg.md), [Mummified Hand](../relics/mummified-hand.md), [Nunchaku](../relics/nunchaku.md), [Oddly Smooth Stone](../relics/oddly-smooth-stone.md), [Omamori](../relics/omamori.md), [Orichalcum](../relics/orichalcum.md), [Ornamental Fan](../relics/ornamental-fan.md), [Pantograph](../relics/pantograph.md), [Paper Phrog](../relics/paper-phrog.md), [Pear](../relics/pear.md), [Pen Nib](../relics/pen-nib.md), [Potion Belt](../relics/potion-belt.md), [Preserved Insect](../relics/preserved-insect.md), [Question Card](../relics/question-card.md), [Red Skull](../relics/red-skull.md), [Self-Forming Clay](../relics/self-forming-clay.md), [Shuriken](../relics/shuriken.md), [Singing Bowl](../relics/singing-bowl.md), [Smiling Mask](../relics/smiling-mask.md), [Strawberry](../relics/strawberry.md), [Strike Dummy](../relics/strike-dummy.md), [Sundial](../relics/sundial.md), [The Boot](../relics/the-boot.md), [The Courier](../relics/the-courier.md), [Toxic Egg](../relics/toxic-egg.md), [Toy Ornithopter](../relics/toy-ornithopter.md), [Vajra](../relics/vajra.md), [War Paint](../relics/war-paint.md), [White Beast Statue](../relics/white-beast-statue.md).
