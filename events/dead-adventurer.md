# Dead Adventurer

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/dead-adventurer.html)** · hover for exact numbers, sortable tables

**Tier B**, ranked 16 of 50. Running into it is worth +0.45 ±0.10 Heart wins per 100 runs, against running into another event (257k visits).

**Where:** Act 1; needs floor 7 or later.

## The short answer

- **Does it know which elite is waiting?** Yes. It never reads the text, but the game engine hands the network the elite the text points to, and it uses it: it starts searching **65%** against Lagavulin, **90%** against Gremlin Nob, **97%** against 3 Sentries. With 30 HP or less: Lagavulin 20%, Gremlin Nob 53%, 3 Sentries 71%.
- **How far does it push its luck?** All the way 82% of the time (it searches until an elite wakes or nothing is left to search), not at all 16%, part of the way only 2%. The decision is made at the door.
- **Does what it finds change its mind?** Very little. After a first search it goes on 97% of the time with the relic in hand, 97% after gold and 97% after nothing. With gold and relic both taken, so that there is nothing left to find, it still searches again 97% of the time (18k screens).
- **For a player:** the opening text names the elite. Flames mean 3 Sentries, horns mean Gremlin Nob, claws mean Lagavulin. The AI is warier of Lagavulin, the costliest fight (23 HP on average, against 13 for Sentries and 14 for Nob). That is what the AI does; it is not a test of what wins more.

These follow each of 257k visits from arrival to the end. They are the AI's choices, not a test of which is best: it searched more in some spots, which does not show that searching is better there.

## Can it tell which elite is waiting?

Which of the three elites is there is set when the event appears, and the opening text says so if you know the lines:

| The text says | The elite |
|---|---:|
| "…the armor and face appear to be scoured by flames." | 3 Sentries |
| "…it looks as though he's been gouged and trampled by a horned beast." | Gremlin Nob |
| "…he looks to have been eviscerated and chopped by giant claws." | Lagavulin |

**The AI is told.** The network does not take in any text. The engine it plays in attaches the waiting elite to the Search, Continue and Fight buttons as an input, so it gets the answer a player has to read out of that sentence. It is not peeking: the game shows the same thing.

And it acts on it. Which elite you get is a random draw, so the three groups arrive alike (table below) and a difference in what it does comes from the elite itself.

### Whether it starts searching, by elite

![Whether it starts searching, by elite](charts/dead-adventurer-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Search | Leave | n screens |
|---|---:|---:|---:|
| 3 Sentries | 97% | 3% | 86k |
| Gremlin Nob | 90% | 10% | 86k |
| Lagavulin | 65% | 35% | 86k |

</details>

### Whether it starts searching, by HP and elite

Share that searches, and under it how many times it was asked.

![Whether it starts searching, by HP and elite](charts/dead-adventurer-share-that-searches.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Share that searches | 3 Sentries | Gremlin Nob | Lagavulin |
|---|---:|---:|---:|
| HP under 13 | 27% (311) | 21% (345) | 5% (345) |
| HP 13-20 | 52% (1,169) | 40% (1,073) | 10% (1,062) |
| HP 21-30 | 81% (3,465) | 60% (3,620) | 24% (3,706) |
| HP 31-45 | 95% (15k) | 82% (15k) | 49% (15k) |
| HP 46-60 | 99% (29k) | 93% (29k) | 66% (29k) |
| HP 61+ | >99% (36k) | 98% (37k) | 77% (36k) |
| All | 97% (86k) | 90% (86k) | 65% (86k) |

</details>

### The network's own odds

The AI always takes the likelier button. This is the probability it gave Search before the first press, averaged. It moves with the elite too, and only the elite differs between the rows.

<details>
<summary title="Show the table">▦ Table</summary>

| Elite | Average odds of searching | Nearly sure to search (90%+) | Nearly sure to leave (10% or less) | n |
|---|---:|---:|---:|---:|
| 3 Sentries | 96% | 90% | <1% | 86k |
| Gremlin Nob | 88% | 75% | 3% | 86k |
| Lagavulin | 62% | 32% | 12% | 86k |

</details>

### The three groups arrive alike, and fight differently

<details>
<summary title="Show the table">▦ Table</summary>

| Elite | n visits | HP | Max HP | Gold | Deck size | Floor | HP lost in the fight | Died in the fight |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 Sentries | 86k | 56.0 | 75.9 | 142 | 16.4 | 11.0 | 12.5 | 0.3% |
| Gremlin Nob | 86k | 56.0 | 75.9 | 142 | 16.4 | 11.0 | 14.0 | 0.5% |
| Lagavulin | 86k | 55.9 | 75.9 | 142 | 16.4 | 11.0 | 22.6 | 1.1% |

</details>

HP, max HP, gold, deck size and floor are on arrival. Equal columns mean deck strength is equal too: nothing about the run can have picked the elite. The fight columns count only the visits that fought.

## How far it pushes its luck

Each search can turn up 30 gold, a relic or nothing (in random order, each once) and can instead wake the elite: 35% on the first search, 60% on the second, 85% on the third. Win the fight and you also get what was still unsearched.

- **Not at all:** leaves without searching.
- **Part of the way:** searches, then leaves.
- **All the way:** never chooses to leave. It searches until the elite wakes or all three are done. A visit where the elite woke on the first search counts here: it had not chosen to stop.

### By elite

![By elite](charts/dead-adventurer-switch-by-elite.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Not at all | Part of the way | All the way | n visits |
|---|---:|---:|---:|---:|
| All visits | 16% | 2% | 82% | 257k |
| 3 Sentries | 3% | <1% | 97% | 86k |
| Gremlin Nob | 10% | 3% | 88% | 86k |
| Lagavulin | 35% | 4% | 60% | 86k |

</details>

### By HP on arrival

![By HP on arrival](charts/dead-adventurer-switch-by-hp-on-arrival.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Not at all | Part of the way | All the way | n visits |
|---|---:|---:|---:|---:|
| HP under 13 | 83% | 1% | 16% | 1,001 |
| HP 13-20 | 65% | 2% | 33% | 3,304 |
| HP 21-30 | 46% | 2% | 53% | 11k |
| HP 31-45 | 25% | 3% | 73% | 46k |
| HP 46-60 | 14% | 3% | 83% | 87k |
| HP 61+ | 9% | 2% | 89% | 109k |

</details>

### By elite and HP together

![By elite and HP together](charts/dead-adventurer-switch-by-elite-and-hp-together.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Not at all | Part of the way | All the way | n visits |
|---|---:|---:|---:|---:|
| 3 Sentries, HP under 13 | 73% | <1% | 26% | 311 |
| 3 Sentries, HP 13-20 | 48% | 1% | 51% | 1,169 |
| 3 Sentries, HP 21-30 | 19% | 1% | 80% | 3,465 |
| 3 Sentries, HP 31-45 | 5% | 1% | 94% | 15k |
| 3 Sentries, HP 46-60 | 1% | <1% | 98% | 29k |
| 3 Sentries, HP 61+ | <1% | <1% | >99% | 36k |
| Gremlin Nob, HP under 13 | 79% | 3% | 18% | 345 |
| Gremlin Nob, HP 13-20 | 60% | 3% | 37% | 1,073 |
| Gremlin Nob, HP 21-30 | 40% | 3% | 57% | 3,620 |
| Gremlin Nob, HP 31-45 | 18% | 3% | 78% | 15k |
| Gremlin Nob, HP 46-60 | 7% | 3% | 90% | 29k |
| Gremlin Nob, HP 61+ | 2% | 2% | 96% | 37k |
| Lagavulin, HP under 13 | 95% | 0% | 5% | 345 |
| Lagavulin, HP 13-20 | 90% | 1% | 9% | 1,062 |
| Lagavulin, HP 21-30 | 76% | 1% | 23% | 3,706 |
| Lagavulin, HP 31-45 | 51% | 4% | 46% | 15k |
| Lagavulin, HP 46-60 | 34% | 5% | 61% | 29k |
| Lagavulin, HP 61+ | 23% | 4% | 72% | 36k |

</details>

### How the visit ends

<details>
<summary title="Show the table">▦ Table</summary>

| How it ended | Visits | All | 3 Sentries | Gremlin Nob | Lagavulin |
|---|---:|---:|---:|---:|---:|
| Elite on search 1 | 76k | 29% | 34% | 32% | 23% |
| Elite on search 2 | 82k | 32% | 38% | 34% | 23% |
| Elite on search 3 | 44k | 17% | 21% | 18% | 12% |
| Left without searching | 41k | 16% | 3% | 10% | 35% |
| Left after 1 search | 4,466 | 2% | <1% | 2% | 3% |
| Left after 2 searches | 1,791 | 1% | <1% | 1% | 1% |
| All three searches, no elite | 7,956 | 3% | 4% | 3% | 2% |

</details>

## What it does after each find

Nothing is found twice, so after each search you know exactly what is still on the body. These are the screens where no elite has woken yet and it chooses to go on or leave.

### The second search, by what the first one found

![The second search, by what the first one found](charts/dead-adventurer-switch-the-second-search-by-what-the-first-one-found.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Goes on | Leaves | n screens |
|---|---:|---:|---:|
| Found gold | 97% | 3% | 47k |
| Found the relic | 97% | 3% | 47k |
| Found nothing | 97% | 3% | 47k |

</details>

Share that goes on to the second search, by HP then:

![The second search, by what the first one found](charts/dead-adventurer-share-that-goes-on-to-search-2.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Share that goes on to search 2 | Found gold | Found the relic | Found nothing |
|---|---:|---:|---:|
| HP under 13 | – (39) | – (51) | – (31) |
| HP 13-20 | 96% (236) | 93% (242) | 94% (228) |
| HP 21-30 | 97% (1,276) | 96% (1,267) | 97% (1,278) |
| HP 31-45 | 96% (7,609) | 96% (7,425) | 96% (7,486) |
| HP 46-60 | 96% (16k) | 96% (16k) | 96% (16k) |
| HP 61+ | 97% (22k) | 98% (22k) | 97% (22k) |
| All | 97% (47k) | 97% (47k) | 97% (47k) |

</details>

And by the elite:

![The second search, by what the first one found](charts/dead-adventurer-share-that-goes-on-to-search-2-by-elite.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Share that goes on to search 2, by elite | Found gold | Found the relic | Found nothing |
|---|---:|---:|---:|
| 3 Sentries | >99% (18k) | >99% (18k) | >99% (18k) |
| Gremlin Nob | 97% (17k) | 97% (17k) | 97% (17k) |
| Lagavulin | 92% (12k) | 92% (12k) | 92% (12k) |
| All | 97% (47k) | 97% (47k) | 97% (47k) |

</details>

### The third search, by what the first two found

![The third search, by what the first two found](charts/dead-adventurer-switch-the-third-search-by-what-the-first-two-found.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Goes on | Leaves | n screens |
|---|---:|---:|---:|
| Gold, then relic (nothing left) | 96% | 4% | 9,151 |
| Gold, then nothing (relic left) | 97% | 3% | 8,988 |
| Relic, then gold (nothing left) | 97% | 3% | 8,928 |
| Relic, then nothing (gold left) | 97% | 3% | 9,066 |
| Nothing, then gold (relic left) | 97% | 3% | 9,009 |
| Nothing, then relic (gold left) | 97% | 3% | 9,079 |

</details>

Share that goes on to the third search, by HP then:

![The third search, by what the first two found](charts/dead-adventurer-share-that-goes-on-to-search-3.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Share that goes on to search 3 | Only nothing left | Only the relic left | Only the gold left |
|---|---:|---:|---:|
| HP under 13 | – (15) | – (12) | – (12) |
| HP 13-20 | – (76) | – (84) | – (88) |
| HP 21-30 | 97% (501) | 97% (540) | 97% (462) |
| HP 31-45 | 96% (2,839) | 97% (2,876) | 96% (2,864) |
| HP 46-60 | 96% (6,187) | 96% (6,149) | 96% (6,174) |
| HP 61+ | 97% (8,461) | 97% (8,336) | 97% (8,545) |
| All | 97% (18k) | 97% (18k) | 97% (18k) |

</details>

And by the elite:

![The third search, by what the first two found](charts/dead-adventurer-share-that-goes-on-to-search-3-by-elite.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Share that goes on to search 3, by elite | Only nothing left | Only the relic left | Only the gold left |
|---|---:|---:|---:|
| 3 Sentries | 99% (7,134) | 99% (7,270) | 99% (7,096) |
| Gremlin Nob | 95% (6,567) | 96% (6,393) | 96% (6,545) |
| Lagavulin | 94% (4,378) | 94% (4,334) | 94% (4,504) |
| All | 97% (18k) | 97% (18k) | 97% (18k) |

</details>

Searching with nothing left is not as odd as it looks: the likely result is the elite fight, and that pays 25-35 gold and a card reward of its own. It suggests the AI wants the fight, though the data does not say why it presses.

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
