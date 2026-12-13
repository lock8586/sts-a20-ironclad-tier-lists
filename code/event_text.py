"""STS-65: what each event's buttons do at Ascension 20 (hand-written; the numbers next to them on the pages are measured).

name -> (one line about the event, {button label as event_guides.py shows it: what it does})."""

LABELS = {  # buttons the game labels only by their number
    ("Tomb of Lord Red Mask", "button 2/3"): "Offer all gold",
    ("Vampires(?)", "button 2/3"): "Give the Blood Vial",
    ("Winding Halls", "button 1/1"): "Continue",
}
TITLES = {"Vampires(?)": "Vampires"}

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
