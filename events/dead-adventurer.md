# Dead Adventurer

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/dead-adventurer.html)** · hover for exact numbers, sortable tables

**Tier B**, ranked 16 of 50. Running into it is worth +0.45 ±0.10 Heart wins per 100 runs, against running into another event (257k visits).

**Where:** Act 1; needs floor 7 or later.

## The short answer

- **One visit:** it searches 1.6 times on average and ends up in the elite fight in 79% of visits.
- **It usually keeps searching:** it leaves without searching in 16% of visits and stops after a search in 2%. It comes out with the relic in 81%.
- **Most common visits:** Search ×2, elite fight (32%); Search, elite fight (29%); Search ×3, elite fight (17%).
- **Does it make sense?** Yes. Whether to start is decided mostly by HP: it walks past when hurt and searches when healthy. Once it has started it nearly always keeps going.

## A whole visit

Here one button can be pressed again and again, so these follow each of 257k visits from arrival to the end. They are the AI's choices, not a test of which is best.

Three searches at most. Behind them are 30 gold, a relic and nothing, in random order. Each search can instead wake an elite: 35% on the first, 60% on the second, 85% on the third. Win the fight and you still get what was left to find.

### How the visit ends

![How the visit ends](charts/dead-adventurer-how-it-ended.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| How it ended | Visits | Share |
|---|---:|---:|
| Elite on search 1 | 76k | 29% |
| Elite on search 2 | 82k | 32% |
| Elite on search 3 | 44k | 17% |
| Left without searching | 41k | 16% |
| Left after 1 search | 4,466 | 2% |
| Left after 2 searches | 1,791 | 1% |
| All three searches, no elite | 7,956 | 3% |

</details>

### Most common visits

![Most common visits](charts/dead-adventurer-in-order.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| In order | Visits | Share |
|---|---:|---:|
| Search ×2, elite fight | 82k | 32% |
| Search, elite fight | 76k | 29% |
| Search ×3, elite fight | 44k | 17% |
| Leave | 41k | 16% |
| Search ×3 | 7,956 | 3% |
| Search, Leave | 4,466 | 2% |
| Search ×2, Leave | 1,791 | 1% |

</details>

The ten above are 100% of all visits.

### When it keeps searching

Each time it had the choice, by the state at that moment. HP is the HP it had just before pressing.

![When it keeps searching](charts/dead-adventurer-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Search | Leave | n screens |
|---|---:|---:|---:|
| HP: under 13 | 28% | 72% | 1,161 |
| HP: 13-20 | 48% | 52% | 4,258 |
| HP: 21-30 | 68% | 32% | 16k |
| HP: 31-45 | 84% | 16% | 77k |
| HP: 46-60 | 90% | 10% | 153k |
| HP: 61+ | 94% | 6% | 200k |
| Gold: under 100 | 87% | 13% | 141k |
| Gold: 100-199 | 91% | 9% | 204k |
| Gold: 200-299 | 91% | 9% | 84k |
| Gold: 300+ | 89% | 11% | 22k |
| Max HP: under 70 | 89% | 11% | 59k |
| Max HP: 70-84 | 89% | 11% | 360k |
| Max HP: 85-99 | 92% | 8% | 32k |
| Max HP: 100+ | 94% | 6% | 953 |
| Search: number 1 | 84% | 16% | 257k |
| Search: number 2 | 97% | 3% | 140k |
| Search: number 3 | 97% | 3% | 54k |

</details>

### When it gives up

The share that leaves instead of going on, by HP now and which search is next.

<details>
<summary title="Show the table">▦ Table</summary>

| HP now | Search 1 | Search 2 | Search 3 |
|---|---:|---:|---:|
| HP under 13 | 83% | – | – |
| HP 13-20 | 65% | 6% | – |
| HP 21-30 | 46% | 4% | 3% |
| HP 31-45 | 25% | 4% | 4% |
| HP 46-60 | 14% | 4% | 4% |
| HP 61+ | 9% | 3% | 3% |

</details>

### How far it goes, by how it arrived

Average searches in a visit, by the state on arrival.

![How far it goes, by how it arrived](charts/dead-adventurer-arrived.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Arrived with | Average searches | Fought | Got the relic | n visits |
|---|---:|---:|---:|---:|
| HP: under 35% | 0.74 | 37% | 37% | 9,469 |
| HP: 35-59% | 1.38 | 69% | 70% | 49k |
| HP: 60-84% | 1.61 | 81% | 83% | 111k |
| HP: 85%+ | 1.72 | 86% | 89% | 87k |
| Gold: under 75 | 1.51 | 75% | 78% | 57k |
| Gold: 75-199 | 1.60 | 80% | 82% | 145k |
| Gold: 200+ | 1.58 | 79% | 81% | 55k |
| Max HP: under 70 | 1.56 | 78% | 80% | 34k |
| Max HP: 70-84 | 1.57 | 78% | 81% | 205k |
| Max HP: 85-99 | 1.63 | 82% | 84% | 18k |
| Max HP: 100+ | 1.73 | 86% | 88% | 519 |
| Floor: first half of the act | 1.30 | 65% | 67% | 59k |
| Floor: second half of the act | 1.65 | 83% | 85% | 198k |
| Free potion slots: 0 | 1.70 | 85% | 88% | 96k |
| Free potion slots: 1 | 1.55 | 77% | 80% | 111k |
| Free potion slots: 2 or more | 1.39 | 69% | 71% | 50k |

</details>

### The elite fight

Which of the three it is was set when the event appeared.

<details>
<summary title="Show the table">▦ Table</summary>

| Elite | Fights | HP lost | Died |
|---|---:|---:|---:|
| 3 Sentries | 79k | 12.5 | 0.3% |
| Gremlin Nob | 73k | 14.0 | 0.5% |
| Lagavulin | 50k | 22.6 | 1.1% |

</details>

### HP it has left when it leaves

Only visits that walked away without a fight.

![HP it has left when it leaves](charts/dead-adventurer-hp-left.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| HP left | Visits | Share |
|---|---:|---:|
| 10 or less | 467 | 1% |
| 11-20 | 2,586 | 5% |
| 21-30 | 5,108 | 11% |
| 31-40 | 7,737 | 16% |
| 41-50 | 9,801 | 21% |
| 51-60 | 9,663 | 20% |
| 61 or more | 12k | 25% |

</details>

## What each button does

A corpse to loot, with something still nearby.

- **Search:** Search for gold, a relic or nothing. Each search can start an elite fight, more likely every time.
- **Continue:** Search again, at a higher risk.
- **Leave:** Stop with what you have.

The table and the comparison further down count one press at a time, not a whole visit.

On average a visit changes HP by +0.2, max HP by +0.1 and gold by +8 (up to the event's last button), and the deck by +0.58 cards (from arrival to the next floor). 257k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Search | +0.1 | +0.1 | +7 | +0.69 | 0.97 | 0.54% | 216k |
| Continue | 0.0 | 0.0 | +3 | +0.69 | 0.99 | 0.44% | 188k |
| Leave | 0.0 | 0.0 | 0 | 0.00 | 0.06 | – | 47k |

</details>

## What it does with the click

### Search: the card taken afterwards (fight rewards included)

148k cards over 214k clicks.

![Search: the card taken afterwards (fight rewards included)](charts/dead-adventurer-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Shrug It Off](../cards/shrug-it-off.md) | 12k | 6 |
| [Pommel Strike](../cards/pommel-strike.md) | 11k | 5 |
| [Headbutt](../cards/headbutt.md) | 6,830 | 3 |
| [Shockwave](../cards/shockwave.md) | 5,664 | 3 |
| [Armaments](../cards/armaments.md) | 5,610 | 3 |
| [Feel No Pain](../cards/feel-no-pain.md) | 5,356 | 2 |
| [Battle Trance](../cards/battle-trance.md) | 5,284 | 2 |
| [Second Wind](../cards/second-wind.md) | 5,133 | 2 |

</details>

### Continue: the card taken afterwards (fight rewards included)

93k cards over 135k clicks.

![Continue: the card taken afterwards (fight rewards included)](charts/dead-adventurer-picks-continue-the-card-taken-afterwards-fight-rewards-included.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Shrug It Off](../cards/shrug-it-off.md) | 7,668 | 6 |
| [Pommel Strike](../cards/pommel-strike.md) | 7,243 | 5 |
| [Headbutt](../cards/headbutt.md) | 4,171 | 3 |
| [Shockwave](../cards/shockwave.md) | 3,594 | 3 |
| [Armaments](../cards/armaments.md) | 3,520 | 3 |
| [Feel No Pain](../cards/feel-no-pain.md) | 3,444 | 3 |
| [Battle Trance](../cards/battle-trance.md) | 3,301 | 2 |
| [Second Wind](../cards/second-wind.md) | 3,206 | 2 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Leave / Search

**Leave / Search:** the AI presses Search 84% of the time. Matched on the state, Search goes with +4.31 ±0.30 more wins per 100 than the other buttons.

![Leave / Search](charts/dead-adventurer-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Search | +4.31 ±0.30 | 84.0% | 257k | 95.0% |
| Leave | -4.31 ±0.30 | 16.0% | 257k | 88.7% |

</details>

### Continue / Leave

**Continue / Leave:** the AI presses Continue 97% of the time. Matched on the state, Continue goes with +1.81 ±0.58 more wins per 100 than the other buttons.

![Continue / Leave](charts/dead-adventurer-by-button-screen-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Continue | +1.81 ±0.58 | 96.8% | 194k | 95.3% |
| Leave | -1.81 ±0.58 | 3.2% | 194k | 93.0% |

</details>

## Best and worst relics to get

Which one you get is random. Wins per 100 = extra Heart kills per 100 runs that got it, against runs that got something else from this event, matched on act, half of the act, HP and boss. 0 is an average result, so a minus means worse than the others, not worse than nothing. A run cannot be given a relic it already has, so treat small differences with care.

![Best and worst relics to get](../images/events-got-dead-adventurer.jpg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | Tier | Wins per 100 | vs The Guardian | vs Hexaghost | vs Slime Boss | n |
|---|---:|---:|---:|---:|---:|---:|
| [Mercury Hourglass](../relics/mercury-hourglass.md) | S | +2.13 ±0.83 | – | – | – | 2,408 |
| [Toxic Egg](../relics/toxic-egg.md) | S | +2.01 ±0.85 | – | – | – | 2,322 |
| [Horn Cleat](../relics/horn-cleat.md) | S | +1.67 ±0.82 | – | – | – | 2,460 |
| [Centennial Puzzle](../relics/centennial-puzzle.md) | S | +1.54 ±0.71 | – | – | – | 3,262 |
| [Self-Forming Clay](../relics/self-forming-clay.md) | A | +1.41 ±0.85 | – | – | – | 2,335 |
| [Meat on the Bone](../relics/meat-on-the-bone.md) | A | +1.25 ±0.83 | – | – | – | 2,452 |
| [Orichalcum](../relics/orichalcum.md) | A | +0.95 ±0.72 | – | – | – | 3,231 |
| [Bag of Preparation](../relics/bag-of-preparation.md) | A | +0.90 ±0.71 | – | – | – | 3,258 |
| [Strike Dummy](../relics/strike-dummy.md) | A | +0.83 ±0.83 | – | – | – | 2,387 |
| [Bag of Marbles](../relics/bag-of-marbles.md) | A | +0.83 ±0.70 | – | – | – | 3,347 |
| [Akabeko](../relics/akabeko.md) | A | +0.78 ±0.71 | – | – | – | 3,334 |
| [Molten Egg](../relics/molten-egg.md) | C | (+0.68 ±0.83) | – | – | – | 2,398 |
| [Happy Flower](../relics/happy-flower.md) | C | (+0.62 ±0.71) | – | – | – | 3,314 |
| [Anchor](../relics/anchor.md) | C | (+0.54 ±0.70) | – | – | – | 3,361 |
| [Bronze Scales](../relics/bronze-scales.md) | C | (+0.54 ±0.72) | – | – | – | 3,233 |
| [Mummified Hand](../relics/mummified-hand.md) | C | (+0.53 ±0.82) | – | – | – | 2,464 |
| [Pen Nib](../relics/pen-nib.md) | C | (+0.41 ±0.71) | – | – | – | 3,287 |
| [Oddly Smooth Stone](../relics/oddly-smooth-stone.md) | C | (+0.39 ±0.73) | – | – | – | 3,150 |
| [Shuriken](../relics/shuriken.md) | C | (+0.38 ±0.84) | – | – | – | 2,349 |
| [War Paint](../relics/war-paint.md) | C | (+0.23 ±0.72) | – | – | – | 3,231 |
| [Red Skull](../relics/red-skull.md) | C | (+0.22 ±0.71) | – | – | – | 3,252 |
| [Preserved Insect](../relics/preserved-insect.md) | C | (+0.22 ±0.72) | – | – | – | 3,156 |
| [White Beast Statue](../relics/white-beast-statue.md) | C | (+0.19 ±0.83) | – | – | – | 2,394 |
| [Question Card](../relics/question-card.md) | C | (+0.08 ±0.85) | – | – | – | 2,286 |
| [Toy Ornithopter](../relics/toy-ornithopter.md) | C | (+0.06 ±0.72) | – | – | – | 3,237 |
| [Vajra](../relics/vajra.md) | C | (+0.05 ±0.73) | – | – | – | 3,137 |
| [Ornamental Fan](../relics/ornamental-fan.md) | C | (+0.03 ±0.83) | – | – | – | 2,404 |
| [Pantograph](../relics/pantograph.md) | C | (-0.01 ±0.83) | – | – | – | 2,403 |
| [Gremlin Horn](../relics/gremlin-horn.md) | C | (-0.05 ±0.83) | – | – | – | 2,420 |
| [Blood Vial](../relics/blood-vial.md) | C | (-0.07 ±0.73) | – | – | – | 3,130 |
| [Matryoshka](../relics/matryoshka.md) | C | (-0.21 ±0.83) | – | – | – | 2,410 |
| [Pear](../relics/pear.md) | C | (-0.33 ±0.83) | – | – | – | 2,395 |
| [Omamori](../relics/omamori.md) | C | (-0.33 ±0.72) | – | – | – | 3,238 |
| [Eternal Feather](../relics/eternal-feather.md) | C | (-0.35 ±0.84) | – | – | – | 2,389 |
| [Art of War](../relics/art-of-war.md) | C | (-0.38 ±0.73) | – | – | – | 3,152 |
| [Singing Bowl](../relics/singing-bowl.md) | C | (-0.41 ±0.83) | – | – | – | 2,383 |
| [Ink Bottle](../relics/ink-bottle.md) | C | (-0.43 ±0.82) | – | – | – | 2,446 |
| [Ceramic Fish](../relics/ceramic-fish.md) | C | (-0.48 ±0.70) | – | – | – | 3,361 |
| [Kunai](../relics/kunai.md) | C | (-0.49 ±0.83) | – | – | – | 2,415 |
| [Letter Opener](../relics/letter-opener.md) | C | (-0.52 ±0.86) | – | – | – | 2,264 |
| [Frozen Egg](../relics/frozen-egg.md) | C | (-0.53 ±0.83) | – | – | – | 2,410 |
| [Dream Catcher](../relics/dream-catcher.md) | C | (-0.58 ±0.71) | – | – | – | 3,271 |
| [Maw Bank](../relics/maw-bank.md) | C | (-0.59 ±0.72) | – | – | – | 3,200 |
| [Potion Belt](../relics/potion-belt.md) | C | (-0.61 ±0.73) | – | – | – | 3,140 |
| [Lantern](../relics/lantern.md) | C | (-0.64 ±0.72) | – | – | – | 3,270 |
| [Sundial](../relics/sundial.md) | C | (-0.71 ±0.87) | – | – | – | 2,184 |
| [Paper Phrog](../relics/paper-phrog.md) | C | (-0.74 ±0.83) | – | – | – | 2,424 |
| [Whetstone](../relics/whetstone.md) | C | (-0.74 ±0.86) | – | – | – | 2,212 |
| [Strawberry](../relics/strawberry.md) | D | -0.76 ±0.71 | – | – | – | 3,277 |
| [Nunchaku](../relics/nunchaku.md) | D | -0.77 ±0.72 | – | – | – | 3,183 |
| [Ancient Tea Set](../relics/ancient-tea-set.md) | D | -0.83 ±0.72 | – | – | – | 3,223 |
| [Meal Ticket](../relics/meal-ticket.md) | D | -1.00 ±0.72 | – | – | – | 3,201 |
| [Smiling Mask](../relics/smiling-mask.md) | D | -1.02 ±0.71 | – | – | – | 3,304 |
| [The Boot](../relics/the-boot.md) | F | -1.12 ±0.72 | – | – | – | 3,203 |
| [The Courier](../relics/the-courier.md) | F | -1.39 ±0.83 | – | – | – | 2,409 |
| [Regal Pillow](../relics/regal-pillow.md) | F | -1.45 ±0.73 | – | – | – | 3,175 |
| [Blue Candle](../relics/blue-candle.md) | F | -1.86 ±0.83 | – | – | – | 2,425 |
| [Juzu Bracelet](../relics/juzu-bracelet.md) | F | -1.99 ±0.74 | – | – | – | 3,001 |
| [Darkstone Periapt](../relics/darkstone-periapt.md) | F | -2.01 ±0.86 | – | – | – | 2,246 |
| [Tiny Chest](../relics/tiny-chest.md) | F | -2.28 ±0.75 | – | – | – | 3,002 |

</details>

## Running into it

![Running into it](charts/dead-adventurer-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | B | +0.45 ±0.10 | 257k |
| First half of the act | – | (0.00 ±0.22) | 59k |
| Second half of the act | – | +0.59 ±0.11 | 198k |
| HP under 35% | – | -2.12 ±0.76 | 9,464 |
| HP 35-59% | – | (-0.03 ±0.26) | 49k |
| HP 60-84% | – | +0.68 ±0.15 | 111k |
| HP 85%+ | – | +0.71 ±0.15 | 87k |
| Gold under 35 | – | +0.76 ±0.42 | 17k |
| Gold 35-49 | – | +0.48 ±0.47 | 13k |
| Gold 50-74 | – | +0.33 ±0.32 | 27k |
| Gold 75-149 | – | +0.51 ±0.17 | 93k |
| Gold 150-299 | – | +0.43 ±0.16 | 95k |
| Gold 300+ | – | (-0.06 ±0.47) | 11k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/dead-adventurer-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +0.38 ±0.16 | 88k |  |
| [Hexaghost](boss-hexaghost.md) | +0.50 ±0.19 | 84k |  |
| [Slime Boss](boss-slime-boss.md) | +0.47 ±0.17 | 85k |  |

</details>

## Synergies and anti-synergies

**Is it better or worse to run into with what you already hold?** Numbers are extra Heart wins per 100 visits.

- **With it:** what drawing this event is worth to runs already holding that card or relic.
- **Without:** what it is worth to runs not holding it.
- **Better or worse than expected** ("Difference" in the table): how far "With it" is from what you would expect if the two did not interact. Plus is a synergy, minus is a clash.

"Expected" is not the same as "Without", because runs that lose more often have more to gain. These are strong hints, not proof ([how they are picked](../METHOD.md#event-guides)).

**Better with**

![Better with](charts/dead-adventurer-with-higher.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [Orichalcum](../relics/orichalcum.md) | relic | +1.19 ±0.41 | +0.30 | +0.90 ±0.42 | +0.40 ±0.10 | 12k |

</details>

**Worse with**

![Worse with](charts/dead-adventurer-with-lower.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Already held |  | Value with it | Expected | Difference | Value without it | n with it |
|---|---:|---:|---:|---:|---:|---:|
| [True Grit](../cards/true-grit.md) | card | -0.63 ±0.54 | +0.51 | -1.14 ±0.55 | +0.47 ±0.10 | 9,559 |

</details>

Runs holding something can also differ in other ways (a bigger deck, another plan).

## Against the bosses

The act's boss after drawing this event, against runs that could have drawn it. Which boss a run meets is random. Positive is good. Only runs that reached the boss count.

![Against the bosses](charts/dead-adventurer-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | +0.7 ±0.1 | -0.08 ±0.06 | 87k |
| Act 1: Hexaghost | +1.5 ±0.1 | (-0.04 ±0.09) | 83k |
| Act 1: Slime Boss | +1.0 ±0.1 | (-0.05 ±0.07) | 85k |

</details>

## Guides that mention it

- **Relics:** 91 guides list it in their Events table ([all relics](../relics/README.md)).
