# Living Wall

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

[All event guides](README.md) · A20 Ironclad · played by an AI, not a human

**[Interactive version of this page](https://lock8586.github.io/sts-a20-ironclad-tier-lists/events/living-wall.html)** · hover for exact numbers, sortable tables

**Tier S**, ranked 2 of 50. Running into it is worth +1.68 ±0.06 Heart wins per 100 runs, against running into another event (665k visits).

**Where:** Act 1.

## The short answer

- **Clicks:** **Change** 71% (472k), **Forget** 17% (113k), **Grow** 12% (79k).
- **Change takes out:** Strike 97%, Defend 1%, Searing Blow 1%.
- **Forget takes out:** Strike 86%, Doubt 4%, Pain 3%.
- **Grow upgrades:** Blood for Blood 14%, Pommel Strike 11%, Armaments 9%.
- **Does it make sense?** Mostly. Changing a Strike is a reasonable gamble, but Forget goes with more wins than Change in the same spot, and the AI still changes 71% of the time. It removes or upgrades more often when hurt. Worth testing head to head before calling it a mistake.

## What each button does

A wall of faces that changes your deck.

- **Forget:** Remove a card.
- **Change:** Transform a card.
- **Grow:** Upgrade a card.

On average a visit changes HP by 0.0, max HP by 0.0 and gold by 0 (up to the event's last button), and the deck by -0.17 cards (from arrival to the next floor). 665k visits.

Measured averages for each button. HP, max HP and gold are read right after the press. Cards (the net change in deck size; a transform or upgrade counts as 0) and relics gained cover the whole visit, from arrival to the next floor, in visits where the button was pressed.

<details>
<summary title="Show the table">▦ Table</summary>

| Button | HP | Max HP | Gold | Cards | Relics | Died in the fight it started | n presses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Change | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 472k |
| Forget | 0.0 | 0.0 | 0 | -1.00 | 0.00 | – | 113k |
| Grow | 0.0 | 0.0 | 0 | 0.00 | 0.00 | – | 79k |

</details>

## What the AI clicks

### Change / Forget / Grow

![Change / Forget / Grow](charts/living-wall-clicks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Times clicked | Share |
|---|---:|---:|
| Change | 472k | 71.0% |
| Forget | 113k | 17.0% |
| Grow | 79k | 12.0% |

</details>

**When does it switch?** The share of clicks by the state it arrived in:

![Change / Forget / Grow](charts/living-wall-switch.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Change | Forget | Grow | n screens |
|---|---:|---:|---:|---:|
| Act 1 | 71% | 17% | 12% | 665k |
| HP under 35% | 39% | 27% | 34% | 10k |
| HP 35-59% | 51% | 30% | 19% | 60k |
| HP 60-84% | 66% | 22% | 12% | 212k |
| HP 85%+ | 78% | 12% | 10% | 382k |
| Gold under 75 | 73% | 10% | 17% | 220k |
| Gold 75-199 | 71% | 18% | 11% | 337k |
| Gold 200+ | 67% | 27% | 7% | 109k |

</details>

## What it does with the click

### Change: the card it takes out

472k cards over 472k clicks.

![Change: the card it takes out](charts/living-wall-picks.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 459k | 97 |
| [Defend](../cards/defend.md) | 5,006 | 1 |
| [Searing Blow](../cards/searing-blow.md) | 2,408 | 1 |
| [Entrench](../cards/entrench.md) | 2,017 | <1 |
| [Rupture](../cards/rupture.md) | 1,264 | <1 |
| [Limit Break](../cards/limit-break.md) | 1,053 | <1 |
| [Clash](../cards/clash.md) | 410 | <1 |
| [Dual Wield](../cards/dual-wield.md) | 386 | <1 |

</details>

### Forget: the card it takes out

113k cards over 113k clicks.

![Forget: the card it takes out](charts/living-wall-picks-forget-the-card-it-takes-out.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Strike](../cards/strike.md) | 97k | 86 |
| Doubt | 4,934 | 4 |
| Pain | 3,171 | 3 |
| Regret | 1,445 | 1 |
| Decay | 1,132 | 1 |
| Normality | 859 | 1 |
| Shame | 775 | 1 |
| Writhe | 697 | 1 |

</details>

### Grow: the card it upgrades

79k cards over 79k clicks.

![Grow: the card it upgrades](charts/living-wall-picks-grow-the-card-it-upgrades.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Times | Per 100 clicks |
|---|---:|---:|
| [Blood for Blood](../cards/blood-for-blood.md) | 11k | 14 |
| [Pommel Strike](../cards/pommel-strike.md) | 8,394 | 11 |
| [Armaments](../cards/armaments.md) | 7,168 | 9 |
| [Carnage](../cards/carnage.md) | 6,689 | 8 |
| [Whirlwind](../cards/whirlwind.md) | 6,591 | 8 |
| [Fiend Fire](../cards/fiend-fire.md) | 6,512 | 8 |
| [Uppercut](../cards/uppercut.md) | 4,441 | 6 |
| [Bludgeon](../cards/bludgeon.md) | 4,323 | 5 |

</details>

## Does the button matter?

**The AI chose these, they were not dealt at random.** Runs are matched on act, half of the act, HP, gold and deck size, but the AI also sees things this cannot match, so read a difference as a lead, not proof.

### Change / Forget / Grow

**Change / Forget / Grow:** the AI presses Change 71% of the time. Matched on the state, Forget goes with +2.28 ±0.16 more wins per 100 than the other buttons.

![Change / Forget / Grow](charts/living-wall-by-button.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Button | Wins per 100 | Taken | n offered | Heart kills |
|---|---:|---:|---:|---:|
| Change | -1.54 ±0.13 | 71.0% | 665k | 94.6% |
| Forget | +2.28 ±0.16 | 17.0% | 665k | 96.4% |
| Grow | +0.19 ±0.17 | 12.0% | 665k | 94.6% |

</details>

## Best and worst cards to get

Which one you get is random (after pressing Change). Wins per 100 = extra Heart kills per 100 runs that got it, against runs that got something else from this event, matched on act, half of the act, HP and boss. 0 is an average result, so a minus means worse than the others, not worse than nothing.

![Best and worst cards to get](../images/events-got-living-wall.jpg)

<details>
<summary title="Show the table">▦ Table</summary>

| Card | Tier | Wins per 100 | vs The Guardian | vs Hexaghost | vs Slime Boss | n |
|---|---:|---:|---:|---:|---:|---:|
| [Offering](../cards/offering.md) | S | +3.80 ±0.56 | +3.3 ±0.9 | +4.4 ±1.1 | +3.8 ±1.0 | 6,678 |
| [Feed](../cards/feed.md) | S | +2.99 ±0.56 | +2.7 ±0.9 | +2.9 ±1.1 | +3.4 ±1.0 | 6,540 |
| [Shockwave](../cards/shockwave.md) | S | +2.39 ±0.56 | +2.0 ±0.9 | +3.3 ±1.1 | +2.0 ±1.0 | 6,668 |
| [Reaper](../cards/reaper.md) | S | +2.38 ±0.56 | +2.1 ±0.9 | +2.8 ±1.1 | +2.3 ±1.0 | 6,575 |
| [Battle Trance](../cards/battle-trance.md) | S | +2.29 ±0.56 | +2.2 ±0.9 | +2.7 ±1.1 | +2.0 ±1.0 | 6,512 |
| [Immolate](../cards/immolate.md) | S | +2.27 ±0.56 | +2.1 ±0.9 | +2.1 ±1.1 | +2.6 ±1.0 | 6,571 |
| [Fiend Fire](../cards/fiend-fire.md) | A | +2.04 ±0.56 | +2.4 ±0.9 | +1.9 ±1.1 | +1.8 ±1.0 | 6,587 |
| [Feel No Pain](../cards/feel-no-pain.md) | A | +1.96 ±0.56 | +1.7 ±0.9 | +1.8 ±1.1 | +2.4 ±1.0 | 6,593 |
| [Impervious](../cards/impervious.md) | A | +1.75 ±0.57 | +2.1 ±0.9 | +1.6 ±1.1 | +1.6 ±1.0 | 6,435 |
| [Corruption](../cards/corruption.md) | A | +1.71 ±0.56 | +1.3 ±0.9 | +1.2 ±1.1 | +2.6 ±1.0 | 6,637 |
| [Pommel Strike](../cards/pommel-strike.md) | A | +1.61 ±0.57 | +1.5 ±0.9 | +1.8 ±1.1 | +1.5 ±1.0 | 6,475 |
| [Headbutt](../cards/headbutt.md) | A | +1.17 ±0.57 | +0.9 ±0.9 | (+0.8 ±1.1) | +1.8 ±1.0 | 6,404 |
| [Second Wind](../cards/second-wind.md) | A | +1.08 ±0.56 | +1.2 ±0.9 | (+0.7 ±1.1) | +1.3 ±1.0 | 6,534 |
| [Shrug It Off](../cards/shrug-it-off.md) | A | +1.03 ±0.56 | +1.2 ±0.9 | +1.1 ±1.1 | (+0.7 ±1.0) | 6,593 |
| [Burning Pact](../cards/burning-pact.md) | A | +1.02 ±0.56 | (+0.8 ±0.9) | (+0.9 ±1.1) | +1.3 ±1.0 | 6,567 |
| [Metallicize](../cards/metallicize.md) | B | +0.99 ±0.56 | (+0.7 ±0.9) | +2.0 ±1.1 | (+0.4 ±0.9) | 6,628 |
| [Dark Embrace](../cards/dark-embrace.md) | B | +0.89 ±0.56 | (+0.7 ±0.9) | (+0.8 ±1.1) | +1.2 ±0.9 | 6,610 |
| [Demon Form](../cards/demon-form.md) | B | +0.87 ±0.56 | (+0.5 ±0.9) | +1.7 ±1.1 | (+0.5 ±1.0) | 6,601 |
| [Power Through](../cards/power-through.md) | B | +0.85 ±0.57 | (+0.5 ±0.9) | +1.5 ±1.1 | (+0.6 ±1.0) | 6,477 |
| [Bludgeon](../cards/bludgeon.md) | B | +0.84 ±0.56 | (+0.7 ±0.9) | +1.3 ±1.1 | (+0.5 ±1.0) | 6,522 |
| [Carnage](../cards/carnage.md) | B | +0.76 ±0.56 | (+0.7 ±0.9) | (+0.2 ±1.1) | +1.3 ±1.0 | 6,545 |
| [Evolve](../cards/evolve.md) | B | +0.68 ±0.56 | (0.0 ±0.9) | (+0.7 ±1.1) | +1.3 ±1.0 | 6,586 |
| [Fire Breathing](../cards/fire-breathing.md) | B | +0.68 ±0.56 | (+0.7 ±0.9) | (-0.1 ±1.1) | +1.4 ±1.0 | 6,503 |
| [Blood for Blood](../cards/blood-for-blood.md) | B | +0.60 ±0.56 | (+0.1 ±0.9) | +2.2 ±1.0 | (-0.4 ±1.0) | 6,628 |
| [Inflame](../cards/inflame.md) | C | (+0.49 ±0.56) | (-0.2 ±0.9) | (+0.6 ±1.1) | +1.0 ±1.0 | 6,560 |
| [Reckless Charge](../cards/reckless-charge.md) | C | (+0.38 ±0.56) | (-0.5 ±0.9) | (+1.0 ±1.1) | (+0.8 ±1.0) | 6,608 |
| [Sever Soul](../cards/sever-soul.md) | C | (+0.34 ±0.56) | (+0.4 ±0.9) | (+0.5 ±1.1) | (+0.1 ±1.0) | 6,590 |
| [Uppercut](../cards/uppercut.md) | C | (+0.29 ±0.56) | (+0.6 ±0.9) | (+0.5 ±1.1) | (-0.2 ±0.9) | 6,641 |
| [Infernal Blade](../cards/infernal-blade.md) | C | (+0.22 ±0.56) | (+0.6 ±0.9) | (+0.2 ±1.1) | (-0.1 ±1.0) | 6,648 |
| [Intimidate](../cards/intimidate.md) | C | (+0.22 ±0.56) | (0.0 ±0.9) | (+0.8 ±1.1) | (-0.1 ±1.0) | 6,502 |
| [Hemokinesis](../cards/hemokinesis.md) | C | (+0.18 ±0.56) | (-0.3 ±0.9) | (+0.4 ±1.1) | (+0.4 ±1.0) | 6,523 |
| [Disarm](../cards/disarm.md) | C | (+0.13 ±0.57) | (+0.6 ±0.9) | (+0.2 ±1.1) | (-0.5 ±1.0) | 6,520 |
| [Exhume](../cards/exhume.md) | C | (+0.11 ±0.56) | (+0.4 ±0.9) | -1.1 ±1.1 | (+0.9 ±1.0) | 6,557 |
| [Anger](../cards/anger.md) | C | (+0.09 ±0.57) | (0.0 ±0.9) | (+0.3 ±1.1) | (0.0 ±1.0) | 6,455 |
| [Seeing Red](../cards/seeing-red.md) | C | (+0.08 ±0.56) | (+0.3 ±0.9) | (-0.5 ±1.1) | (+0.5 ±1.0) | 6,521 |
| [Spot Weakness](../cards/spot-weakness.md) | C | (+0.04 ±0.57) | +1.2 ±0.9 | (0.0 ±1.1) | -1.1 ±1.0 | 6,499 |
| [Flame Barrier](../cards/flame-barrier.md) | C | (-0.01 ±0.56) | (+0.2 ±0.9) | (-0.5 ±1.1) | (+0.3 ±1.0) | 6,541 |
| [Clothesline](../cards/clothesline.md) | C | (-0.02 ±0.57) | (-0.5 ±0.9) | (+1.0 ±1.1) | (-0.5 ±1.0) | 6,506 |
| [Pummel](../cards/pummel.md) | C | (-0.02 ±0.56) | (-0.2 ±0.9) | (-0.2 ±1.1) | (+0.4 ±1.0) | 6,592 |
| [Dropkick](../cards/dropkick.md) | C | (-0.03 ±0.56) | (-0.4 ±0.9) | (+0.5 ±1.1) | (-0.1 ±1.0) | 6,547 |
| [Armaments](../cards/armaments.md) | C | (-0.07 ±0.56) | (-0.4 ±0.9) | (0.0 ±1.1) | (+0.3 ±1.0) | 6,514 |
| [Barricade](../cards/barricade.md) | C | (-0.16 ±0.57) | (-0.1 ±0.9) | (-0.8 ±1.1) | (+0.4 ±1.0) | 6,449 |
| [Rampage](../cards/rampage.md) | C | (-0.18 ±0.57) | (+0.2 ±0.9) | (-0.5 ±1.1) | (-0.2 ±1.0) | 6,508 |
| [Body Slam](../cards/body-slam.md) | C | (-0.23 ±0.56) | (0.0 ±0.9) | (-0.6 ±1.1) | (-0.1 ±1.0) | 6,567 |
| [Twin Strike](../cards/twin-strike.md) | C | (-0.24 ±0.57) | (+0.4 ±0.9) | (-0.3 ±1.1) | (-0.9 ±1.0) | 6,463 |
| [Iron Wave](../cards/iron-wave.md) | C | (-0.27 ±0.56) | (+0.3 ±0.9) | -1.2 ±1.1 | (-0.1 ±1.0) | 6,627 |
| [Bloodletting](../cards/bloodletting.md) | C | (-0.38 ±0.56) | (-0.5 ±0.9) | (-0.5 ±1.0) | (-0.1 ±1.0) | 6,690 |
| [Rage](../cards/rage.md) | C | (-0.39 ±0.56) | (+0.1 ±0.9) | (-0.8 ±1.1) | (-0.6 ±1.0) | 6,615 |
| [Ghostly Armor](../cards/ghostly-armor.md) | C | (-0.40 ±0.56) | (-0.4 ±0.9) | (-0.6 ±1.1) | (-0.2 ±1.0) | 6,549 |
| [Warcry](../cards/warcry.md) | C | (-0.46 ±0.56) | (-0.1 ±0.9) | (-0.7 ±1.1) | (-0.7 ±1.0) | 6,538 |
| [Brutality](../cards/brutality.md) | C | (-0.48 ±0.56) | (-0.8 ±0.9) | (+0.5 ±1.0) | -1.1 ±1.0 | 6,728 |
| [True Grit](../cards/true-grit.md) | D | -0.60 ±0.56 | (-0.2 ±0.9) | (-1.0 ±1.1) | (-0.6 ±1.0) | 6,528 |
| [Whirlwind](../cards/whirlwind.md) | D | -0.63 ±0.56 | (-0.5 ±0.9) | -1.8 ±1.1 | (+0.2 ±1.0) | 6,533 |
| [Juggernaut](../cards/juggernaut.md) | D | -0.68 ±0.57 | (-0.5 ±0.9) | (-0.7 ±1.1) | (-0.8 ±1.0) | 6,510 |
| [Havoc](../cards/havoc.md) | D | -0.69 ±0.56 | (+0.2 ±0.9) | -1.2 ±1.1 | -1.1 ±1.0 | 6,631 |
| [Cleave](../cards/cleave.md) | D | -0.72 ±0.56 | (-0.8 ±0.9) | (-0.6 ±1.0) | (-0.8 ±1.0) | 6,579 |
| [Berserk](../cards/berserk.md) | D | -0.91 ±0.56 | -1.1 ±0.9 | (-0.8 ±1.1) | (-0.8 ±1.0) | 6,601 |
| [Double Tap](../cards/double-tap.md) | D | -0.91 ±0.56 | -1.3 ±0.9 | (-0.7 ±1.1) | (-0.8 ±1.0) | 6,603 |
| [Wild Strike](../cards/wild-strike.md) | D | -1.12 ±0.56 | (-0.6 ±0.9) | -1.8 ±1.1 | -1.1 ±0.9 | 6,634 |
| [Combust](../cards/combust.md) | D | -1.13 ±0.56 | -1.5 ±0.9 | -1.7 ±1.1 | (-0.2 ±1.0) | 6,596 |
| [Thunderclap](../cards/thunderclap.md) | D | -1.33 ±0.56 | -1.3 ±0.9 | -1.4 ±1.1 | -1.3 ±0.9 | 6,606 |
| [Heavy Blade](../cards/heavy-blade.md) | F | -1.82 ±0.56 | -2.2 ±0.9 | -1.8 ±1.1 | -1.5 ±0.9 | 6,515 |
| [Perfected Strike](../cards/perfected-strike.md) | F | -1.97 ±0.57 | -2.1 ±0.9 | -1.8 ±1.1 | -2.0 ±1.0 | 6,475 |
| [Limit Break](../cards/limit-break.md) | F | -2.11 ±0.56 | -1.4 ±0.9 | -1.9 ±1.1 | -3.0 ±1.0 | 6,556 |
| [Sentinel](../cards/sentinel.md) | F | -2.17 ±0.56 | -1.9 ±0.9 | -1.9 ±1.1 | -2.7 ±1.0 | 6,678 |
| [Sword Boomerang](../cards/sword-boomerang.md) | F | -2.18 ±0.56 | -1.7 ±0.9 | -2.6 ±1.1 | -2.3 ±1.0 | 6,587 |
| [Flex](../cards/flex.md) | F | -2.40 ±0.57 | -2.4 ±0.9 | -2.4 ±1.1 | -2.4 ±1.0 | 6,518 |
| [Clash](../cards/clash.md) | F | -2.47 ±0.57 | -2.0 ±0.9 | -2.3 ±1.1 | -3.1 ±1.0 | 6,454 |
| [Searing Blow](../cards/searing-blow.md) | F | -2.61 ±0.56 | -2.6 ±0.9 | -2.8 ±1.0 | -2.4 ±1.0 | 6,692 |
| [Dual Wield](../cards/dual-wield.md) | F | -2.65 ±0.57 | -2.9 ±0.9 | -2.1 ±1.1 | -3.0 ±1.0 | 6,438 |
| [Rupture](../cards/rupture.md) | F | -2.92 ±0.56 | -3.2 ±0.9 | -2.7 ±1.1 | -2.8 ±1.0 | 6,535 |
| [Entrench](../cards/entrench.md) | F | -3.95 ±0.57 | -3.3 ±0.9 | -4.9 ±1.1 | -3.8 ±1.0 | 6,482 |

</details>

## Running into it

![Running into it](charts/living-wall-by-state.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| State | Tier | Wins per 100 | n visits |
|---|---:|---:|---:|
| All | S | +1.68 ±0.06 | 665k |
| First half of the act | – | +1.80 ±0.08 | 485k |
| Second half of the act | – | +1.35 ±0.12 | 180k |
| HP under 35% | – | +3.30 ±0.73 | 10k |
| HP 35-59% | – | +2.07 ±0.24 | 60k |
| HP 60-84% | – | +1.68 ±0.11 | 212k |
| HP 85%+ | – | +1.56 ±0.08 | 382k |
| Gold under 35 | – | +1.71 ±0.15 | 132k |
| Gold 35-49 | – | +1.78 ±0.27 | 37k |
| Gold 50-74 | – | +1.91 ±0.23 | 51k |
| Gold 75-149 | – | +1.67 ±0.10 | 267k |
| Gold 150-299 | – | +1.60 ±0.14 | 142k |
| Gold 300+ | – | +1.50 ±0.26 | 36k |

</details>

Wins per 100 = extra Heart kills per 100 runs whose ? room became this event, against runs where it was still possible and became another one. It includes whatever the AI then presses. ± = 2 standard errors. (Brackets) = cannot be told from zero.

## By the boss on the map

The map shows the act's boss from the start of the act. This is the same value, counted only among runs facing that boss. **Differs: yes** means the boss changes it, within its act, by more than luck would usually explain.

![By the boss on the map](charts/living-wall-by-boss-on-the-map.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss on the map | Wins per 100 | n visits | Differs |
|---|---:|---:|---:|
| [The Guardian](boss-the-guardian.md) | +1.51 ±0.10 | 235k | yes |
| [Hexaghost](boss-hexaghost.md) | +1.93 ±0.12 | 210k | yes |
| [Slime Boss](boss-slime-boss.md) | +1.61 ±0.11 | 219k |  |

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

![Against the bosses](charts/living-wall-bosses.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Boss | HP saved | Deaths avoided per 100 | n visits |
|---|---:|---:|---:|
| Act 1: The Guardian | +1.2 ±0.1 | +0.21 ±0.03 | 234k |
| Act 1: Hexaghost | +0.6 ±0.1 | +0.44 ±0.06 | 209k |
| Act 1: Slime Boss | +0.9 ±0.1 | +0.25 ±0.04 | 218k |

</details>

## Guides that mention it

- **Cards:** 72 guides list it in their Events table ([all cards](../cards/README.md)).
