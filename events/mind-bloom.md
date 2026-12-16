# Mind Bloom

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/mind-bloom.html)** · hover for exact numbers, sortable tables

**Tier A**, ranked 10 of 50. Running into it is worth +0.90 ±0.03 Heart wins per 100 runs, against running into another event (1.3M visits).

**Where:** Act 3.

## The short answer

- **Clicks:** **I am War** 95% (734k), **I am Rich** 5% (35k), I am Awake 27 times.
- **Clicks:** **I am War** 100% (561k), I am Healthy 828 times, I am Awake 742 times.
- **I am Awake upgrades:** Defend 12%, Shrug It Off 7%, Bash 3%.
- **Does it make sense?** Yes. It takes the boss fight for a rare relic. It takes the 999 gold mainly when Omamori can block the curses, and it almost never gives up healing for upgrades.

## What each button does

Three wishes, three prices.

- **I am War:** Fight an Act 1 boss for a rare relic.
- **I am Awake:** Upgrade every card, but never heal again (Mark of the Bloom).
- **I am Rich:** Gain 999 gold and two Normality curses.
- **I am Healthy:** Heal to full and get the Doubt curse.

On average a visit changes HP by +0.5, max HP by 0.0 and gold by +26 (up to the event's last button), and the deck by +0.51 cards (from arrival to the next floor). 1.3M visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| I am War | +0.4 | 0.0 | 0 | +0.51 | 0.96 | 0.00% | 1.3M |
| I am Rich | +0.3 | +0.3 | +995 | +0.23 | 0.00 | – | 35k |
| I am Healthy | +72.5 | +0.4 | +1 | +0.87 | 0.00 | – | 828 |
| I am Awake | 0.0 | 0.0 | 0 | 0.00 | 1.00 | – | 769 |

</details>

## What the AI clicks

### I am Awake / I am Rich / I am War

![I am Awake / I am Rich / I am War](charts/mind-bloom-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Times clicked | Share |
|---|---:|---:|
| I am War | 734k | 95.4% |
| I am Rich | 35k | 4.6% |
| I am Awake | 27 | 0.0% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![I am Awake / I am Rich / I am War](charts/mind-bloom-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | I am War | I am Rich | n screens |
|---|---:|---:|---:|
| Act 3 | 95% | 5% | 769k |
| HP 35-59% | 95% | 5% | 6,369 |
| HP 60-84% | 95% | 5% | 67k |
| HP 85%+ | 95% | 5% | 695k |
| Gold under 75 | 96% | 4% | 122k |
| Gold 75-199 | 95% | 5% | 255k |
| Gold 200+ | 96% | 4% | 392k |

</details>

### I am Awake / I am Healthy / I am War

![I am Awake / I am Healthy / I am War](charts/mind-bloom-clicks-i-am-awake-i-am-healthy-i-am-war.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Times clicked | Share |
|---|---:|---:|
| I am War | 561k | 99.7% |
| I am Healthy | 828 | 0.1% |
| I am Awake | 742 | 0.1% |

</details>

- **I am Rich leans on Omamori**, a relic that blocks curses (here, Normality). The AI presses I am Rich in 21.3% of visits once it has picked up Omamori and 0.3% when it has not, so much of what I am Rich shows comes from runs that paid no curse. The comparisons below do not match on Omamori.

## What it does with the click

### I am War: the card taken afterwards (fight rewards included)

664k cards over 1.3M clicks.

![I am War: the card taken afterwards (fight rewards included)](charts/mind-bloom-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Shrug It Off](../cards/shrug-it-off.md) | 56k | 4 |
| [Body Slam](../cards/body-slam.md) | 40k | 3 |
| [Warcry](../cards/warcry.md) | 37k | 3 |
| [Feel No Pain](../cards/feel-no-pain.md) | 36k | 3 |
| [Second Wind](../cards/second-wind.md) | 34k | 3 |
| [Burning Pact](../cards/burning-pact.md) | 31k | 2 |
| [Shockwave](../cards/shockwave.md) | 30k | 2 |
| [Disarm](../cards/disarm.md) | 29k | 2 |

</details>

### I am Rich: the card taken afterwards (fight rewards included)

8,204 cards over 35k clicks.

![I am Rich: the card taken afterwards (fight rewards included)](charts/mind-bloom-picks-i-am-rich-the-card-taken-afterwards-fight-rewards-included.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Normality | 8,168 | 23 |
| Parasite | 36 | <1 |

</details>

### I am Healthy: the card taken afterwards (fight rewards included)

719 cards over 824 clicks.

![I am Healthy: the card taken afterwards (fight rewards included)](charts/mind-bloom-picks-i-am-healthy-the-card-taken-afterwards-fight-rewards-included.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| Doubt | 714 | 87 |
| Parasite | 5 | 1 |

</details>

### I am Awake: the card it upgrades

16k cards over 769 clicks.

![I am Awake: the card it upgrades](charts/mind-bloom-picks-i-am-awake-the-card-it-upgrades.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Defend](../cards/defend.md) | 1,825 | 237 |
| [Shrug It Off](../cards/shrug-it-off.md) | 1,089 | 142 |
| [Bash](../cards/bash.md) | 535 | 70 |
| [Feel No Pain](../cards/feel-no-pain.md) | 521 | 68 |
| [Burning Pact](../cards/burning-pact.md) | 489 | 64 |
| [Impervious](../cards/impervious.md) | 485 | 63 |
| [Dark Embrace](../cards/dark-embrace.md) | 434 | 56 |
| [Pommel Strike](../cards/pommel-strike.md) | 425 | 55 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### I am Awake / I am Rich / I am War

**I am Awake / I am Rich / I am War:** the AI presses I am War 95% of the time. Matched on the state, I am War goes with +0.89 ±0.15 more wins per 100 than the other buttons.

![I am Awake / I am Rich / I am War](charts/mind-bloom-by-button-screen-1.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 1 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| I am War | +0.89 ±0.15 | 95.4% | 769k | 98.1% |
| I am Rich | -0.87 ±0.15 | 4.6% | 769k | 97.2% |
| I am Awake | – | 0.0% | 769k | – |

</details>

### I am Awake / I am Healthy / I am War

**I am Awake / I am Healthy / I am War:** the AI presses I am War 100% of the time. The other buttons are too rare to compare.

<details>
<summary title="Show the table">▦ Table</summary>

| Button, screen 2 | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| I am War | – | 99.7% | 563k | 98.4% |
| I am Healthy | – | 0.1% | 563k | 82.0% |
| I am Awake | – | 0.1% | 563k | 81.7% |

</details>

## Best and worst relics to get

Which one you get is random (after pressing I am War). Wins per 100 = extra Heart kills per 100 runs that got it, against runs that got something else from this event, matched on act, half of the act, HP and boss. 0 is an average result, so a minus means worse than the others, not worse than nothing. A run cannot be given a relic it already has, so treat small differences with care.

![Best and worst relics to get](../images/events-got-mind-bloom.jpg)

<details>
<summary title="Show the table">▦ Table</summary>

| Relic | Tier | Wins per 100 | vs Awakened One | vs Time Eater | vs Donu and Deca | n |
|---|---:|---:|---:|---:|---:|---:|
| [Dead Branch](../relics/dead-branch.md) | S | +0.85 ±0.16 | +1.0 ±0.3 | +0.8 ±0.3 | +0.8 ±0.3 | 29k |
| [Lizard Tail](../relics/lizard-tail.md) | S | +0.75 ±0.12 | +0.8 ±0.2 | +0.9 ±0.2 | +0.6 ±0.2 | 48k |
| [Pocketwatch](../relics/pocketwatch.md) | A | +0.65 ±0.13 | +0.8 ±0.2 | +0.6 ±0.2 | +0.6 ±0.2 | 45k |
| [Ice Cream](../relics/ice-cream.md) | A | +0.50 ±0.12 | +0.6 ±0.2 | +0.5 ±0.2 | +0.4 ±0.2 | 48k |
| [Gambling Chip](../relics/gambling-chip.md) | A | +0.47 ±0.12 | +0.4 ±0.2 | +0.4 ±0.2 | +0.6 ±0.2 | 47k |
| [Tungsten Rod](../relics/tungsten-rod.md) | A | +0.44 ±0.12 | +0.4 ±0.2 | +0.5 ±0.2 | +0.4 ±0.2 | 46k |
| [Incense Burner](../relics/incense-burner.md) | A | +0.35 ±0.12 | +0.4 ±0.2 | +0.4 ±0.2 | +0.3 ±0.2 | 47k |
| [Old Coin](../relics/old-coin.md) | B | +0.25 ±0.12 | +0.2 ±0.2 | +0.2 ±0.2 | +0.3 ±0.2 | 47k |
| [Captain's Wheel](../relics/captain-s-wheel.md) | B | +0.19 ±0.12 | (+0.2 ±0.2) | +0.3 ±0.2 | (+0.1 ±0.2) | 47k |
| [Bird-Faced Urn](../relics/bird-faced-urn.md) | B | +0.18 ±0.12 | (+0.1 ±0.2) | (+0.1 ±0.2) | +0.3 ±0.2 | 48k |
| [Mango](../relics/mango.md) | B | +0.17 ±0.12 | (+0.1 ±0.2) | (+0.2 ±0.2) | (+0.2 ±0.2) | 47k |
| [Thread and Needle](../relics/thread-and-needle.md) | C | (+0.11 ±0.12) | (+0.1 ±0.2) | (+0.1 ±0.2) | (+0.1 ±0.2) | 47k |
| [Calipers](../relics/calipers.md) | C | (+0.10 ±0.12) | +0.3 ±0.2 | (-0.1 ±0.2) | (+0.1 ±0.2) | 47k |
| [Magic Flower](../relics/magic-flower.md) | C | (+0.07 ±0.12) | (-0.1 ±0.2) | (0.0 ±0.2) | +0.2 ±0.2 | 47k |
| [Charon's Ashes](../relics/charon-s-ashes.md) | C | (+0.05 ±0.12) | (+0.1 ±0.2) | (0.0 ±0.2) | (+0.1 ±0.2) | 47k |
| [Torii](../relics/torii.md) | C | (+0.01 ±0.12) | (+0.1 ±0.2) | (-0.1 ±0.2) | (0.0 ±0.2) | 47k |
| [Fossilized Helix](../relics/fossilized-helix.md) | C | -0.15 ±0.12 | -0.3 ±0.2 | (-0.1 ±0.2) | (-0.1 ±0.2) | 46k |
| [Prayer Wheel](../relics/prayer-wheel.md) | D | -0.22 ±0.12 | -0.3 ±0.2 | (0.0 ±0.2) | -0.4 ±0.2 | 48k |
| [Du-Vu Doll](../relics/du-vu-doll.md) | D | -0.23 ±0.13 | -0.4 ±0.2 | (-0.2 ±0.2) | (-0.2 ±0.2) | 46k |
| [Peace Pipe](../relics/peace-pipe.md) | D | -0.29 ±0.13 | (-0.1 ±0.2) | -0.3 ±0.2 | -0.4 ±0.2 | 43k |
| [Champion Belt](../relics/champion-belt.md) | D | -0.31 ±0.12 | -0.3 ±0.2 | (-0.1 ±0.2) | -0.5 ±0.2 | 47k |
| [Wing Boots](../relics/wing-boots.md) | D | -0.46 ±0.18 | -0.7 ±0.3 | -0.4 ±0.3 | (-0.3 ±0.3) | 24k |
| [Turnip](../relics/turnip.md) | F | -0.50 ±0.13 | -0.5 ±0.2 | -0.5 ±0.2 | -0.5 ±0.2 | 43k |
| [Stone Calendar](../relics/stone-calendar.md) | F | -0.51 ±0.13 | -0.6 ±0.2 | -0.5 ±0.2 | -0.5 ±0.2 | 44k |
| [Shovel](../relics/shovel.md) | F | -0.53 ±0.13 | -0.5 ±0.2 | -0.6 ±0.2 | -0.5 ±0.2 | 44k |
| [Ginger](../relics/ginger.md) | F | -0.57 ±0.12 | -0.6 ±0.2 | -0.6 ±0.2 | -0.6 ±0.2 | 47k |
| [Girya](../relics/girya.md) | F | -0.78 ±0.14 | -1.0 ±0.2 | -0.8 ±0.2 | -0.6 ±0.2 | 39k |
| [Unceasing Top](../relics/unceasing-top.md) | F | -0.86 ±0.13 | -0.9 ±0.2 | -1.0 ±0.2 | -0.6 ±0.2 | 41k |

</details>

## Running into it

![Running into it](charts/mind-bloom-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | A | +0.90 ±0.03 | 1.3M |
| First half of the act | – | +0.93 ±0.04 | 906k |
| Second half of the act | – | +0.83 ±0.05 | 426k |
| HP under 35% | – | +11.31 ±1.87 | 2,703 |
| HP 35-59% | – | +6.49 ±0.66 | 15k |
| HP 60-84% | – | +2.52 ±0.16 | 114k |
| HP 85%+ | – | +0.65 ±0.03 | 1.2M |
| Gold under 35 | – | +1.19 ±0.15 | 70k |
| Gold 35-49 | – | +0.92 ±0.19 | 36k |
| Gold 50-74 | – | +0.99 ±0.14 | 66k |
| Gold 75-149 | – | +0.90 ±0.07 | 269k |
| Gold 150-299 | – | +0.89 ±0.04 | 586k |
| Gold 300+ | – | +0.82 ±0.06 | 306k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/mind-bloom-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [Awakened One](boss-awakened-one.md) | +0.94 ±0.05 | 442k |  |
| [Time Eater](boss-time-eater.md) | +0.94 ±0.05 | 443k |  |
| [Donu and Deca](boss-donu-and-deca.md) | +0.82 ±0.05 | 447k | yes |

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

![Against the bosses](charts/mind-bloom-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 3: Awakened One | +1.0 ±0.0 | +0.13 ±0.01 | 884k |
| Act 3: Time Eater | +1.2 ±0.0 | +0.15 ±0.01 | 885k |
| Act 3: Donu and Deca | +0.8 ±0.0 | +0.08 ±0.01 | 887k |

</details>

## Guides that mention it

- **Relics:** 29 guides list it in their Events table ([all relics](../relics/README.md)).
