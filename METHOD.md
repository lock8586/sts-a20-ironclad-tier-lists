# How these tier lists are made

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

## The question

"I am offered X. Should I care?" Measured as: **how many more Heart kills per 100 runs does being offered X bring, compared
with being offered something else in the same spot?**

It is not "how strong is X in hand", and not "how often do winning decks have X".

## Why offers, not picks

Comparing runs that *took* X with runs that did not mostly measures the player: what they take, and when. What the game
*offers* comes from its random numbers, so runs offered X and runs offered something else differ by luck alone. That is
close to a randomised experiment. It needs no model, only counting.

## The data

[StS-Apotheosis/Greedy5M-001](https://huggingface.co/datasets/StS-Apotheosis/Greedy5M-001): 5,000,000 A20 Ironclad games
played by the Apotheosis network without search. Win (Heart kill) rate 93.7%. That gives 114M card reward screens, 9.7M
boss relic screens and 60M elite / chest relics, plus every shop.

## The calculation

1. Make one row per item offered (`code/build_offers.py`). Upgraded and plain copies count as the same item.
2. Group screens into "the same spot":

   | Source | Matched on |
   |---|---|
   | Card rewards (monster, elite, boss fights) | act, floor, room type, number of choices, HP quarter, deck size (bands of 5) |
   | Boss, elite and chest relics | act, floor, room, plus the relic rule below |
   | Shops | act, floor, gold on entry (bands of 75), plus the relic rule below for relics |

3. In each spot *s*, with n1 runs offered X and n0 runs not offered it:
   `d(s) = win rate(offered) - win rate(not offered)`, weight `w(s) = n1*n0 / (n1+n0)`.
4. The number shown is `100 * sum(w*d) / sum(w)`, and its standard error is
   `100 * sqrt(sum(w^2 * p(1-p) * (1/n1 + 1/n0))) / sum(w)`, with p the spot's overall win rate.
5. Items offered fewer than 3,000 times are left out.
6. Tiers are set within one list, in standard deviations of that list: S above 1.5, A above 0.7, B above 0.15, C above
   -0.4, D above -1.1, F below. Items within 2 standard errors of 0 cannot be told from an average offer; the images put
   them at the end of C (`--grey` greys them in place instead).

## Relics never repeat

A run that has already seen a relic cannot be offered it again. Comparing "offered X" with *all* other screens therefore
also measures "had not been given X yet". In our first version this put Girya, a relic the AI never buys in shops, in S
tier. The fix:

- compare only with runs that could still be offered X, and
- match on how many relics of X's rarity the run had already seen.

After the fix there are no repeat offers among the screens compared. Drop and boss relics moved by 0.03-0.05 points
typically (at most about 0.3). Shop relics moved much more, and relics that are never bought still range from -0.17 to
+0.14, so **shop relics bought less than 10% of the time are not rated**. Cards and potions can repeat and need no fix.

## Shop-only relics and colorless cards: the Situational and Skip rows

Something the AI rarely buys scores near zero on "offered", good or not. For items bought under 10% of the time we also ask
what one purchase adds. Count only shops where the run could afford the item. The items the AI never buys then act as an
empty slot (for colorless cards, within the same uncommon or rare slot), and

`adds = (offered X - empty slot) / share of offers that were bought`

An item is **Situational** if the top of that fraction is more than 2 standard errors above 0 and at least 3% of the
affordable offers were bought (below that, noise gets multiplied too much); otherwise it goes in
**Skip**: the AI almost never buys it. That is the AI's judgment, not a measured win rate. The number is what buying adds **in the cases where the AI chose to buy**, not what it would add if you always
bought it. It also assumes that seeing a relic without buying it changes nothing.

## Other questions, same idea

- **How many copies?** (`copies` in `build_offers.py`) Among runs already holding 0, 1, or 2+ copies of X, compare being
  offered X with not being offered it.
- **Events:** which event a ? room becomes is random too; see [Event guides](#event-guides).
- **Card pairs** (`code/pairs.py`) How much more does offering X help runs that had been offered Y on an earlier floor,
  beyond what each does alone? Matched on act and room type only. Shown only if at least 4 standard errors from zero and
  the same sign in two halves of the games. Treat as leads.

## Card + relic and relic + relic pairs

`code/combo_lists.py` and `code/combo_images.py`, from the same sums as the card and relic guides.

- **Score:** synergy, not strength. The value of offering X to runs that already hold Y, minus its value to runs without Y
  (scaled as for the card guides' synergies), both divided by how often the AI takes X, so it reads "per time taken".
- **Both orders:** "had the relic, then offered the card" and "had the card, then offered the relic" (or relic then relic,
  either way round) are measured separately and averaged, the more precise one counting more. Where only one order can be
  measured, that one is used.
- **Minimum:** an order needs 20,000+ offers both with and without Y, and X taken at least 25% of the time in both.
- **Which items:** cards from card rewards; elite, chest and boss relics. Relics are compared only among runs still able
  to be offered them.
- **Noise:** thousands of pairs are tested. Listed only if at least 4 standard errors from zero with the same sign in two
  halves of the games, and the number shown is pulled toward zero by its noise.
- **Check:** the top and bottom 20 picked on one half of the games stay on the same side of zero on the other half on average, but shrink (by
  about 20-40% for relic pairs and 30-65% for card + relic pairs).

## Card guides

The pages in [cards/](cards/README.md) use the same comparison, cut more ways.

- **By act, deck size, HP, copies, upgraded:** the calculation above on just those offers.
- **How many copies:** the same comparison among runs already holding 0, 1, 2, 3 or 4+ copies (upgraded ones count).
  "Worth seeking" = the leading copies that are each at least 2 standard errors and 0.05 wins per 100 better than an average offer. "Starts to
  hurt" uses a second, weaker measure: taken against passed at the same floor, deck size and HP, compared with the same
  gap for a first copy (by 0.2+ points and 2+ standard errors, and only with 1,000+ picks each way and a 10%+ pick rate).
  The level of that gap is not shown, since the AI chooses when to take. Build-around exceptions are checked for a list
  fixed beforehand (10 cards, 4 relics): the two sides must be 0.15 wins per 100 and 4 standard errors apart, or one side
  must get steadily worse to take while the other does not. Numbers with under 3,000 offers, or a range wider than
  ±0.5, read "too few runs". Code: `copies_extract.py`, `copies_section.py`.
- **Synergies:** the offer of X is random whatever the run already holds, so X's value can be measured among runs holding Y
  and among runs without Y. Matched on act, room, floor (bands of 8) and number of choices. A strong Y lowers how often
  runs lose, so less is left to gain: the value without Y is scaled by the ratio of the two groups' loss rates before
  comparing. Listed only with 20,000+ offers while holding Y, at least 4 standard errors from zero and the same sign in two
  halves of the games. With thousands of pairs tested, a few could still be chance. Holding Y is not random, so runs with
  and without it can differ in other ways too. Y can also be a potion in a slot when the card was offered (read by replaying
  the games). Potions come and go, and which one a run still holds depends on how it has been played, so those rows are
  weaker evidence.
- **Bosses:** tested, not compared between runs (see below).
- **Events:** plain counts of the cards added, removed, transformed and upgraded on event floors. Not a comparison.

## Relic guides

The pages in [relics/](relics/README.md) use the relic comparison above (only runs that could still be offered it), cut
more ways. Boss relics, elite and chest relics and shop relics are separate lists.

- **By act, floor, shop gold:** the calculation above on just those offers.
- **Synergies:** as for cards, among offers where the relic was still possible, matched on act, room, how many relics of
  its rarity the run had seen, and (shops) gold. A case is listed only if the AI takes the relic at least 10% of the
  time with or without that item. The card tables on a relic page turn the card synergies around: what
  being offered a card is worth to runs holding the relic.
- **Bosses:** HP lost and deaths in that fight after an offer of the relic, against offers where it was possible and not
  shown, divided by the take rate.
- **Events:** plain counts of relics that appeared after an event floor, or were last held on it.
- **Starting and event relics** are never offered at random, so they are not rated.

## Neow guides

The pages in [neow/](neow/README.md) use the same comparison. Every Neow screen has four options, one from each of four
groups (card option, small gift, bonus with a drawback, boss relic swap), and the first three are drawn at random. The data
set records only the option taken, so the others were rebuilt by replaying the first two decisions of all 5,000,000 games
from their seeds; the replayed choice matches the recorded one in every game.

- **Offered X vs another option in the same group.** No matching is needed: every run sees the screen in the same state.
  Bonuses with a drawback are compared within the same drawback, drawbacks within the same bonus.
- **Balance:** the first fight of a run, which no choice can affect, is split the same way whatever was on screen.
- **Other options:** the groups are drawn separately, so the value of X can be measured among screens that also showed Y.
- **Cards:** the value of a later card reward among runs that took the bonus, against runs that took something else (same
  bar as the card synergies). Which bonus a run takes is the AI's choice.
- **Bosses:** HP lost and deaths per fight, offered X against another option, whether or not it was taken.
- **Inside a bonus:** the cards on a "choose" screen, and what a transform or random reward gives, are random. So among
  runs that took the bonus, those shown (or given) X are compared with the rest, within the same drawback. Which card to
  remove, transform or upgrade is the AI's choice, so only how often it picked each is shown.
- **By Act 1 boss:** the map shows it while you choose. It is read off the Neow screen itself (so runs that die early
  count too) and matches the boss fought in every run that got there. The lists are the same comparisons on one boss's games.
- **The boss relic swap** is on every screen and the AI never took it, so it has no rating.

## Event guides

The pages in [events/](events/README.md) answer two questions and keep them apart. The data set does not record which
buttons were on screen, so every event screen of all 5,000,000 games was read again by replaying the games.

- **How good is it to run into (the tiers).** Which event a ? room becomes is random. Visits that became event X are
  compared with visits where X was still possible (right act, conditions met, not already had) and another event appeared,
  matched on act, floor, HP, gold and how many events the run had already had. On arrival the two groups hold nearly the
  same HP, gold, cards and relics, which is what a random draw should look like.
- **Clicks and cards:** how often each button was pressed, and which cards left, were upgraded or came in between
  arriving and the next floor. Omamori blocks curses and decides which curse buttons the AI will press; the button
  comparisons do not match on it. The "does it make sense" line on each page is an AI assistant's reading of those numbers, not a measurement.
- **Which button.** This is the AI's choice. Buttons are compared only between screens where both could be pressed, matched
  on act, half of the act, HP, gold and deck size. The AI sees more than that, so these are leads, not proof. A button it
  almost never (or almost always) presses cannot be judged.
- **Whole visits** (Knowing Skull, Scrap Ooze, Dead Adventurer): the same replayed screens, strung together visit by visit
  in the order pressed. HP prices are the game's rules, not the HP change on screen. Potion slots are counted from the last
  fight, reward or shop before the event. These are the AI's choices and are not compared for which wins more.
- **Dead Adventurer:** the games that met it were replayed once more, noting the elite drawn, the relics held on each
  screen (to tell a search that found the relic from one that found nothing) and the probability the network gave each
  button. The elite is a random draw, so differences by elite need no matching. With Ectoplasm the gold cannot be picked
  up, so that find reads as nothing.
- **Synergies:** the draw comparison again, among runs holding a card or relic and among runs not holding it. Only clear
  cases are listed: 4 standard errors, the same direction in both halves of the games, and enough visits.
- **What you get:** where the game picks the card or relic (transforms, relic boxes, the wheel), each result is compared
  with the other results of the same event.
- **By boss:** the map shows the act's boss from the start, and the event tiers are counted again for each one.
- **Bosses:** HP lost and deaths in the act's boss fight after drawing the event, against drawing another one. Only runs
  that reached the boss count.
- **Neow** and the Heart's doorway are not events here; see the [Neow guides](neow/README.md).

## Potion guides

The pages in [potions/](potions/README.md) rate a potion by what happens when a fight drops it. Which potion drops is
random, so "this drop was X" against "this drop was another potion" is a fair comparison, matched on act, kind of fight
and whether a potion slot was free. That gives 875k to 2.3M drops per potion, far more than shop buys.

- **It is relative to the average potion**, not to an empty slot. It counts the drop, whether or not the potion was kept,
  drunk or thrown away.
- **Synergies:** as for cards, the drop's value among runs holding Y against runs not holding it, with 20,000+ drops while
  holding Y, at least 4 standard errors from zero and the same sign in two halves of the games.
- **Bosses:** HP lost and deaths in boss fights where this potion was drunk, against fights with that boss where a
  different potion was, matched on starting HP (quarters of max) and the number drunk (1, 2, 3+). Which potion a run
  holds comes mostly from random drops, but when to drink it is the AI's choice, so this is weaker than the rating.
- **Shops:** the same offered-vs-not comparison as the shop potion images. **Buying and drinking** are plain counts of
  what the AI did, not a comparison.

- **Fights where it stands out:** of the fights entered with the potion in a slot, the share in which it was drunk,
  against that share in the other fights of the same act and type (act 4 against act 3), matched on HP going in. Listed
  only with 1,000+ such fights, 5+ points more, 1.5 times the odds and 4.5 standard errors (about 1,800 pairs are tested).
  Whether it beats another potion there compares runs holding it with runs holding other potions, matched on HP, floor,
  deck size and the number of slots filled.

**Tested in each fight** on a card page is not a comparison of runs: real decks fight each enemy with the card and with one copy of it removed (`code/card_fights.py`), and the page shows the difference in HP and deaths. It says nothing about what else could have been in that slot.

## Enemy guides

The pages in [enemies/](enemies/README.md) rate a fight by how often it kills.

- **Deadliness** is deaths per 100 fights at equal HP: the death rate at each of four levels of HP going in, averaged
  with the same weights for every fight. It does not make runs equal in any other way, so compare within an act and
  fight type.
- **HP lost** is HP going in minus the lowest point of the fight, as a share of max HP. A death counts as all of it.
- **Cards** are tested. From real games, the deck about to enter a fight plays it twice, as it was and with one copy of the
  card removed, against every enemy of the same kind (same act; early hallway, late hallway, elite or boss). The public
  network plays. The difference is what that copy did in that fight. Unchanged replays ended with the published HP in 95
  to 99.9% of checks (88% for Act 1 bosses), with no lean either way. Listed only at two standard errors from zero; with
  thousands of results, a few will still be chance. Act 3 boss results cover the first of the two bosses. Event fights
  were not tested. Code: `code/card_fights.py` (engine patch for elites: `code/elite_pilot_patch.py`), results:
  `code/card_fights.json`.
- **Relics, potions and curses** are not tested. They are compared by what the run held going in, against runs that did
  not, matched on HP, floor and deck size, using the HP still missing after the fight. This is correlation: the AI chose
  what it holds.

<!-- upgrade-method -->
## Upgrades

The [upgrade tier list](tier-lists/upgrades.md) and the Upgrade section of each card page.

- **Priority:** at every campfire upgrade, event upgrade and Neow upgrade, the deck is rebuilt and the cards that could
  have been upgraded are listed. "Picked" is the share of those screens where the card was the one. The tier list fits one
  strength per card so that P(picked) = strength / sum of strengths on offer (a Plackett-Luce model, every 10th game), so
  a card is not marked down for sharing decks with better upgrades. Tiers cut the log strength at the same standard
  deviations as the other lists. It is the AI's preference, not a measured gain.
- **Random upgrades** (War Paint, Whetstone, Tiny House, Shining Light): among runs that got one, which cards it hit is
  random. A card hit is compared with another card hit instead (not with no upgrade). Compared within the same source, floor band, number of cards it could have hit and copies held. Events where the
  number of upgrades seen on that floor does not match (the run ended first, or something else upgraded too) are dropped.
- **Offered upgraded:** card rewards with the card upgraded against plain, same act, room and floor. Runs holding the Egg
  that upgrades that card type are left out. Acts 2 to 4 only; Act 1 rewards are never upgraded.
- **Smithed:** runs that upgraded the card against runs that upgraded something else while it was available, same act,
  floor and HP band. The choice is the AI's, so this is correlation.
- A number needs 3,000+ cases and a range no wider than ±1.0, or it reads "too few runs".
- Code: `upgrade_extract.py`, `upgrade_stats.py`, `upgrade_pages.py`, `upgrade_text.py` (card text from the game).

<!-- /upgrade-method -->

## Curse guides

The pages in [curses/](curses/README.md) cannot use the offered-vs-not comparison: a curse is rarely offered by chance and then
declined. Most arrive through a choice the AI made (an event, a Neow option), so the guides compare in three ways, and say which
is which.

- **Against runs with no curse, in the same spot.** For each curse, the runs that got it (first copy only) are compared with runs
  that never got any curse, in the same cell: floor, HP quarter, deck size (bands of 5) and gold (bands of 100) on the floor
  before. The number is Heart kills per 100 runs, weighted and with a standard error as in [the calculation](#the-calculation).
  Ascender's Bane is in every run and is not rated. The **tier list uses Act 2 arrivals**: every curse can arrive in Act 2, so it is
  the one like-for-like act. Tiers are cut in standard deviations of the list **around the average curse** (zero here means "no
  curse", so every curse is below it). Decay is placed in S by hand: it misses the cut by 0.02 standard deviations and its range overlaps Normality's.
- **Took it vs declined it, per event.** For events that give a curse, runs that took it against runs that visited the same event
  and did not, matched on act, HP, deck size and gold. That is the curse **and** the reward together; the choice is the AI's.
- **Neow's random draw.** When Neow's drawback is "a curse", which curse comes is random, so curses are compared with each other
  within the same Neow option. This is the cleanest comparison, and it only covers curses Neow can give.
- **Removal, relics and bosses are descriptive.** Who removes a curse, who holds Omamori or Blue Candle, and which boss a curse
  holder meets are not random, so those tables are labelled as leads. Runs that never remove a curse include the runs that
  died first.
- **What it works with and against:** among runs that held the curse, how much better runs holding an item (card, relic, potion)
  did than runs without it, **minus** the same gap in no-curse runs at one floor per act (8, 25, 42). Only items at least 4
  standard errors from zero are shown; holding an item is the AI's choice.

Code: `curse_extract.py` (sums, one pickle per part), `curse_stats.py`, `curse_event_pay.py`, `curse_guides.py`; the sums behind the
pages are in `code/curse_results.json` and `code/curse_pay.json`.

## Checks

- **Balance** (1M games): on the floor before a card or relic offer, runs offered X and runs not offered it have HP within
  0.8%, deck size within 0.1 cards and gold within 4. This check did not look at relics already seen, which is how the
  relic problem got through.
- **Repeatability:** rank agreement between two halves of the games was 0.98 for cards, 0.99 for boss relics and 1.00 for
  other relics (relic figures from before the fix).
- **Precision** (typical 95% margin): about 0.02 points for card rewards over all acts, 0.03-0.04 for acts 1 and 3, 0.08
  for act 4, 0.04 for elite and chest relics. More games would shrink margins only with the square root of their number.

## What we tried and did not use

| Method | Rank agreement with this method: cards / relics | Why not |
|---|---|---|
| Win rate of runs holding it vs all runs on that floor | 0.74 / 0.94 | Carries the player's choices. Hand Drill topped one list at +1.0: only rich runs bought it. Offered vs not: -0.08 |
| Regression on Heart kill (deck and relics at floor 17) | 0.55 / 0.87 | Also describes holding, and depends on which things are controlled for |
| HP lost per fight, regression summed over fights | 0.49 / 0.77 | Answers "is it good in this fight", not "does it win the run" |
| Take rate | 0.69 / 0.65 | What the AI prefers, not what it gains |

(Relic agreement figures were computed before the repeat fix.) A low number means the two rank things differently. The
reason to prefer offers is that they are random, not that the others disagree with them.

## Limits

- **An AI's results.** It takes items when *it* wants them. A human may get less from Runic Pyramid or Dead Branch.
- **Rarely taken items sink toward the cost of a wasted offer slot**, whether taking them would be good or bad.
- **Effects are small**, because the AI wins 94% of the time anyway.
- **Lists do not mix.** Each source has its own baseline, so compare items only within one image.
