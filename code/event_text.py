"""STS-65: what each event's buttons do at Ascension 20 (hand-written; the numbers next to them on the pages are measured).

name -> (one line about the event, {button label as event_guides.py shows it: what it does})."""

LABELS = {  # buttons the game labels only by their number
    ("Tomb of Lord Red Mask", "button 2/3"): "Offer all gold",
    ("Vampires(?)", "button 2/3"): "Give the Blood Vial",
    ("Winding Halls", "button 1/1"): "Continue",
}
TITLES = {"Vampires(?)": "Vampires"}

# whether the AI's clicks make sense: written per event after reading its numbers
READS: dict[str, str] = {
    'Augmenter': 'Yes. It nearly always transforms two cards, and the cards it gives up are mostly Strikes. The J.A.X. card and the relic are niche picks.',
    'Living Wall': 'Mostly. Changing a Strike is a reasonable gamble, but Forget goes with more wins than Change in the same spot, and the AI still changes 71% of the time. It removes or upgrades more often when hurt. Worth testing head to head before calling it a mistake.',
    'Ancient Writing': 'Yes. It prefers removing one card to upgrading every Strike and Defend, which fits an AI that is trying to get rid of those cards, and the preferred button also goes with more wins.',
    'The Colosseum': 'Yes. It almost always takes the second fight for the two relics, and backs out more often when low on HP.',
    'The Library': 'Yes. It reads unless it badly needs the heal, and the cards it takes (Feel No Pain, Dark Embrace, Second Wind, Shockwave) are ones the card guides rate highly.',
    'Mushrooms': 'Yes. It fights for the relic and only eats, taking the Parasite curse, when it is hurt.',
    'Cursed Tome': 'Yes. It reads when healthy and walks away when low, and once it starts it always takes the book.',
    'Bonfire Spirits': 'Yes. It mostly burns a Strike. It sometimes burns a rare attack such as Immolate or Fiend Fire, likely for the better thanks a rare card earns.',
    'The Divine Fountain': 'Yes. Removing curses costs nothing, and it always does.',
    'Mind Bloom': 'Yes. It takes the boss fight for a rare relic. It takes the 999 gold mainly when Omamori can block the curses, and it almost never gives up healing for upgrades.',
    'Purifier': 'Yes. A free removal, always taken, mostly on a Strike.',
    'Ominous Forge': 'Mostly. It upgrades a card more often than it takes Warped Tongs, and takes the Tongs far more readily with Omamori to block the curse.',
    'Big Fish': 'Yes. Max HP when healthy, the heal when hurt, and the box almost only when Omamori blocks its curse.',
    'Wing Statue': 'Yes. It pays 7 HP to remove a Strike, and takes the gold more often when it cannot spare the HP.',
    'Transmogrifier': 'Yes. It always transforms, usually a Strike.',
    'Dead Adventurer': 'Yes. Whether to start is decided mostly by HP: it walks past when hurt and searches when healthy. Once it has started it nearly always keeps going.',
    'Duplicator': 'Yes. It copies the cards it values most: Feel No Pain, Offering, Dark Embrace.',
    'The Moai Head': 'Yes. With the Golden Idol in hand it takes the 333 gold almost every time.',
    'Sensory Stone': 'Mostly. It takes all three card rewards unless it is low on HP.',
    'Upgrade Shrine': 'Yes. A free upgrade, always taken.',
    'Mysterious Sphere': 'Yes. It fights for the rare relic, and leaves more often when hurt.',
    'We Meet Again!': 'Mostly. It hands over a potion or a card far more often than gold. Attack, which does nothing, goes with more wins than giving, which may mean the trade often is not worth it.',
    'Masked Bandits': 'Yes. It fights for the Red Mask and pays up mainly when it is hurt.',
    'Designer In-Spire': 'Yes, as far as the data can tell. The services come out close to each other, and it mostly pays to lose Strikes.',
    'Golden Shrine': 'Mostly. It takes the big payout with its curse much more often when Omamori can block it.',
    'Old Beggar': 'Mostly. It pays to remove a card almost every time, usually a Strike, and walks away mainly when no Strikes are left.',
    'Falling': 'Yes. It most often lets go of an Attack, and no button stands out on wins.',
    'Lab': 'No choice. You take the potions.',
    'The Nest': 'Yes. It takes the gold and leaves the Ritual Dagger.',
    'Tomb of Lord Red Mask': 'Yes. With the mask it collects the gold. Without it, it mostly gives up all its gold only when it has little to lose.',
    'The Cleric': 'Yes. It buys the removal when it can afford it and healthy, and the heal when it is hurt.',
    'The Woman in Blue': 'Looks odd. It buys all three potions half the time, though buying fewer, or even taking the punch, goes with more wins. Worth testing.',
    'Pleading Vagrant': 'Looks odd. It pays 85 gold for the relic far more often than it leaves, yet leaving goes with more wins. Gold kept for a shop may be worth more. It robs the vagrant almost only with Omamori.',
    'Council of Ghosts': 'Mostly. It usually keeps its max HP. It accepts far more often when already low, when halving max HP costs little.',
    'Scrap Ooze': 'Yes, as far as these numbers go. The odds improve with every miss, so once it starts it nearly always keeps going. It gives up mostly before the first reach when HP is low, or deep into a run of misses when the HP price has piled up.',
    'Vampires(?)': 'Mostly. It usually keeps its Strikes. The Blood Vial trade, which costs no max HP, is taken much more often than the paid version.',
    'Winding Halls': 'Yes. It usually pays a little max HP to walk away, and takes the heal with its curse almost only when Omamori blocks it.',
    'Secret Portal': 'No choice in these games. Only Leave ever appears.',
    'Knowing Skull': 'Yes. It mostly buys gold, about three things in all, and leaves more often as its HP drops. It rarely asks for a potion with no slot to put it in, and almost never wants the card.',
    'The Mausoleum': 'Mostly. It leaves the coffin shut unless Omamori can block the curse.',
    'Wheel of Change': 'No choice. The wheel decides.',
    'Face Trader': 'Yes. It sells HP for gold when healthy, leaves when hurt, and all but never takes a random face.',
    'The Ssssserpent': 'Mostly. With Omamori it always takes the money. Without it, it agrees about a third of the time.',
    'Shining Light': 'Yes. It takes the damage for two upgrades only when it can afford it.',
    'World of Goop': 'Yes. It takes the gold unless it is badly hurt.',
    "N'loth": 'Yes. It mostly keeps its relics.',
    'The Joust': 'Yes. It bets on the likely winner. There is no way to walk past without betting.',
    'Match and Keep!': 'No choice to read: this is a memory game, and what you keep is mostly luck.',
    'Golden Idol': 'Looks odd. It leaves the idol nine times in ten, and when it takes it, it nearly always pays max HP to escape. Leaving goes with more wins, but the runs that take it may differ in ways this cannot see. Worth testing.',
    'Forgotten Altar': 'Mostly. It gives the HP when healthy and takes the Decay curse when it cannot, more readily with Omamori.',
}

EVENTS: dict[str, tuple[str, dict[str, str]]] = {
    "Big Fish": ("Pick one of three gifts.", {
        "Banana": "Heal a third of max HP.", "Donut": "Gain 5 max HP.", "Box": "Gain a random relic and the Regret curse."}),
    "The Cleric": ("A healer who works for gold.", {
        "Heal": "Pay 35 gold, heal a quarter of max HP.", "Purify": "Pay 75 gold, remove a card.", "Leave": "Nothing."}),
    "Dead Adventurer": ("A corpse to loot, with something still nearby.", {
        "Search": "Search for gold, a relic or nothing. Each search can start an elite fight, more likely every time.",
        "Continue": "Search again, at a higher risk.", "Leave": "Stop with what you have."}),
    "Golden Idol": ("An idol on a pressure plate.", {
        "Take": "Take the Golden Idol relic and set off the trap.", "Leave": "Nothing.",
        "Outrun": "Escape the trap with the Injury curse.", "Smash": "Escape the trap by taking damage.",
        "Hide": "Escape the trap by losing max HP."}),
    "Wing Statue": ("A statue with a winged shape.", {
        "Pray": "Take 7 damage, remove a card.", "Destroy": "Gain 50-80 gold (needs a strong attack card).", "Leave": "Nothing."}),
    "World of Goop": ("Gold lying in a pool of slime.", {
        "Gather Gold": "Take damage, gain 75 gold.", "Leave It": "Lose some gold."}),
    "The Ssssserpent": ("A snake offers money with a catch.", {
        "Agree": "Gain 150 gold and the Doubt curse.", "Disagree": "Nothing."}),
    "Living Wall": ("A wall of faces that changes your deck.", {
        "Forget": "Remove a card.", "Change": "Transform a card.", "Grow": "Upgrade a card."}),
    "Mushrooms": ("A clearing full of mushrooms.", {
        "Stomp": "Fight the Fungi Beasts for the Odd Mushroom relic.", "Eat": "Heal a quarter of max HP and get the Parasite curse."}),
    "Scrap Ooze": ("A slime with a relic inside.", {
        "Reach Inside": "Take damage for a small chance of a relic.",
        "Deeper": "Try again: more damage, better chance.", "Leave": "Stop."}),
    "Shining Light": ("A light that burns and improves.", {
        "Enter": "Take heavy damage, upgrade two random cards.", "Leave": "Nothing."}),
    "Pleading Vagrant": ("A vagrant with a relic for sale.", {
        "Offer Gold": "Pay 85 gold for a relic.", "Rob": "Take the relic and the Shame curse.", "Leave": "Nothing."}),
    "Ancient Writing": ("Writing on a wall.", {
        "Elegance": "Remove a card.", "Simplicity": "Upgrade every Strike and Defend."}),
    "Old Beggar": ("A beggar who can take a card off your hands.", {
        "Offer Gold": "Pay 75 gold, remove a card.", "Leave": "Nothing."}),
    "The Colosseum": ("A forced fight, then an optional harder one.", {
        "VICTORY": "Fight a second, much harder battle for two relics and gold.", "COWARDICE": "Leave."}),
    "Cursed Tome": ("A book that hurts to read.", {
        "Read": "Lose HP page by page, then choose.", "Take": "Take more damage and keep a book relic.",
        "Stop": "Close the book for a little damage.", "Leave": "Nothing."}),
    "Augmenter": ("A man with syringes.", {
        "Test J.A.X.": "Get the J.A.X. card.", "Become Test Subject": "Transform two cards.",
        "Ingest Mutagens": "Gain the Mutagenic Strength relic."}),
    "Forgotten Altar": ("An altar that wants blood or an idol.", {
        "Offer: Golden Idol": "Swap the Golden Idol for the Bloody Idol.", "Sacrifice": "Gain 5 max HP, take heavy damage.",
        "Desecrate": "Get the Decay curse."}),
    "Council of Ghosts": ("Ghosts offer to make you one of them.", {
        "Accept (Receive 3 Apparition)": "Lose half your max HP, gain three Apparition cards.", "Refuse": "Nothing."}),
    "Masked Bandits": ("Bandits block the way.", {
        "Pay": "Give them all your gold.", "Fight!": "Fight them for gold and the Red Mask relic."}),
    "The Nest": ("A cult guarding an offering box.", {
        "Smash and Grab": "Gain 50 gold.", "Stay in Line": "Take 6 damage, gain the Ritual Dagger card."}),
    "The Library": ("Books and a comfortable chair.", {
        "Read": "Choose one of 20 cards.", "Sleep": "Heal."}),
    "The Mausoleum": ("A sealed coffin.", {
        "Open Coffin": "Gain a relic and the Writhe curse.", "Leave": "Nothing."}),
    "Vampires(?)": ("Vampires offer to share their gift.", {
        "Accept": "Swap every Strike for five Bites, lose 30% of max HP.",
        "Give the Blood Vial": "Get the Bites without losing max HP.", "Refuse": "Nothing."}),
    "Falling": ("You fall, and must let go of something.", {
        "Land (Lose)": "Lose a Skill (the card is shown).", "Channel": "Lose a Power (the card is shown).",
        "Strike": "Lose an Attack (the card is shown)."}),
    "Mind Bloom": ("Three wishes, three prices.", {
        "I am War": "Fight an Act 1 boss for a rare relic.",
        "I am Awake": "Upgrade every card, but never heal again (Mark of the Bloom).",
        "I am Rich": "Gain 999 gold and two Normality curses.", "I am Healthy": "Heal to full and get the Doubt curse."}),
    "The Moai Head": ("A great stone head.", {
        "Jump Inside": "Lose max HP, then heal to full.", "Offer: Golden Idol": "Trade the Golden Idol for 333 gold.", "Leave": "Nothing."}),
    "Mysterious Sphere": ("A sphere with a relic inside and guards around it.", {
        "Open Sphere": "Fight two Orb Walkers for a rare relic.", "Leave": "Nothing."}),
    "Sensory Stone": ("Memories that give colorless cards.", {
        "Recall (Add 1 Colorless card)": "One colorless card reward, free.",
        "Recall (Add 2 Colorless cards)": "Two rewards, for some HP.",
        "Recall (Add 3 Colorless cards)": "Three rewards, for more HP."}),
    "Tomb of Lord Red Mask": ("The tomb of the bandit king.", {
        "Don the Red Mask": "Wear the Red Mask you hold, gain 222 gold.", "Offer all gold": "Give all your gold for the Red Mask.",
        "Leave": "Nothing."}),
    "Winding Halls": ("A maze with no good way out.", {
        "Embrace Madness": "Take damage, gain two Madness cards.", "Focus": "Heal, and get the Writhe curse.",
        "Retrace Your Steps": "Lose 5% of max HP."}),
    "Bonfire Spirits": ("Spirits around a fire accept one card.", {
        "Offer": "Burn a card; the rarer it is, the better the thanks."}),
    "Designer In-Spire": ("A tailor for decks.", {
        "Adjustments": "Pay to upgrade.", "Clean Up": "Pay to remove or transform.",
        "Full Service": "Pay to remove a card and upgrade another.", "Punch": "Punch him and take a little damage."}),
    "Duplicator": ("A shrine that copies.", {"Pray": "Copy a card in your deck.", "Leave": "Nothing."}),
    "Face Trader": ("He would like your face.", {
        "Touch": "Take damage, gain gold.", "Trade": "Gain a random face relic (some are bad).", "Leave": "Nothing."}),
    "The Divine Fountain": ("Water that washes curses away.", {"Drink": "Remove every removable curse.", "Leave": "Nothing."}),
    "Knowing Skull": ("A skull that sells answers for HP.", {
        "A Pick Me Up?": "Get a potion for HP.", "Riches?": "Gain 90 gold for HP.", "Success?": "Get a colorless card for HP.",
        "How do I leave?": "Leave, for a little HP."}),
    "Lab": ("Potions on a table.", {"Search": "Collect potions."}),
    "N'loth": ("A collector who trades.", {
        "Trade a relic": "Give one of the relics he names for N'loth's Gift.", "Leave": "Nothing."}),
    "Ominous Forge": ("A forge with something left in it.", {
        "Forge": "Upgrade a card.", "Rummage": "Gain the Warped Tongs relic and the Pain curse.", "Leave": "Nothing."}),
    "We Meet Again!": ("An old friend asks for something.", {
        "Give Potion": "Trade a potion for a relic.", "Give Gold": "Trade gold for a relic.",
        "Give Card": "Trade a card for a relic.", "Attack": "Nothing."}),
    "The Joust": ("Bet on a fight.", {
        "Murderer": "Bet 50 gold on the likely winner.", "Owner": "Bet 50 gold on the long shot, which pays more."}),
    "The Woman in Blue": ("A potion seller who does not take no lightly.", {
        "Buy 1 Potion": "Pay for one potion.", "Buy 2 Potions": "Pay for two.", "Buy 3 Potions": "Pay for three.",
        "Leave (Take)": "Buy nothing and take a punch."}),
    "Secret Portal": ("A shortcut.", {"Leave": "Walk on. (The portal to the act boss never appears as a button in these games.)"}),
    "Transmogrifier": ("A shrine of change.", {"Pray": "Transform a card.", "Leave": "Nothing."}),
    "Purifier": ("A shrine of removal.", {"Pray": "Remove a card.", "Leave": "Nothing."}),
    "Upgrade Shrine": ("A shrine of improvement.", {"Pray": "Upgrade a card.", "Leave": "Nothing."}),
    "Golden Shrine": ("A golden shrine.", {
        "Pray": "Gain 50 gold.", "Desecrate": "Gain 275 gold and the Regret curse.", "Leave": "Nothing."}),
    "Wheel of Change": ("A wheel decides: gold, a relic, a heal, a curse, a removal or damage.", {}),
    "Match and Keep!": ("A memory game: the card pairs you find go into your deck, curses included.", {}),
}

# (STS-84) events where one button is pressed nearly always: no win comparison between buttons (the AI leaves its usual button
# for reasons the matching cannot see, so the rare one looked better), only when it picks something else. Counted from the
# 5,000,000 games; "about as well" for J.A.X. is augmenter_games.py's forced-button replay.
WHEN = {
    'Augmenter': [
        '**Transform is the default** (97% of visits). The other two buttons are situational.',
        '',
        '- **Test J.A.X.** (1.7%) is mostly taken with Runic Cube: 63% of the runs that take it hold the relic, against 7% of those that transform. Replayed from those same positions, it does about as well as transforming.',
        '- **Ingest Mutagens** (0.9%) is rare, and mostly taken when there are few Strikes or Defends left to transform.',
    ],
    'Cursed Tome': [
        '**Read is the default** (94% of visits). **Leave is situational** (6%), mostly when hurt: below 35% HP the AI leaves 68% of the time, at 85% HP or more only 1%.',
    ],
    'Old Beggar': [
        '**Offer Gold is the default** (97% of visits). **Leave is situational** (3%), mostly when there is little worth removing: 63% of the runs that leave have no Strikes left, against 18% of those that pay. Membership Card, which makes gold go further at shops, is also more common among them (18% against 3%).',
    ],
    'Sensory Stone': [
        '**Taking all three card rewards is the default** (99% of visits). **Taking one is situational** (1.1%), mostly when hurt, since it costs no HP: below 35% HP the AI takes one 46% of the time, at 85% HP or more only 1%. Taking two is almost never done (0.1%).',
    ],
}
