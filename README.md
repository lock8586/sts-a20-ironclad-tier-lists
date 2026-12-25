# Slay the Spire A20 Ironclad: tier lists and guides from 5 million AI games

For **Ascension 20 Ironclad, through the Heart**, counted from the 5,000,000 games published by
[StS-Apotheosis](https://sts-apotheosis.github.io/).

> **These are an AI's results, not a human's.** Every game was played by the Apotheosis network (no search), which wins
> 93.7% of these runs. "Good" below means good for how that AI plays.
>
> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

## [Stream FAQ](FAQ.md)

Common viewer questions: what the AI is, what search is, why it skips cards and relics, and more.

## [Tier Lists](tier-lists/README.md)

Card, upgrade, relic, potion and event tier lists, by act: card rewards, upgrades, relics, shops, colorless cards, copies, and pairs (card + card, card + relic, relic + relic).

## [Card Guides](cards/README.md)

One page per card with its tier, when the AI takes it, what it works with and against, how it does against each boss,
and which events touch it.

## [Relic Guides](relics/README.md)

One page per relic with its tier, when it is worth most, what it works with and against, how it does against each boss,
and which events give it or take it.

## [Potion Guides](potions/README.md)

A potion tier list, and one page per potion with when it is worth most, when the AI buys it and drinks it, what it works
with and against, and how it does against each boss.

## [Neow Guides](neow/README.md)

One page per Neow bonus and drawback with its tier, how it depends on the drawback and the other options on screen, and how
it does against each boss.

## [Curse Guides](curses/README.md)

A curse tier list, and one page per curse: how much it costs when it arrives, where it comes from, whether the event that
gave it was worth it, how it gets removed, and what goes with it or against it.

## [Enemy Guides](enemies/README.md)

A tier list of how deadly every fight is, and one page per enemy: how often it kills and how much HP it takes, how that
depends on the HP you go in with, which cards help or hurt when tested in that fight, and which relics and potions go with doing better or worse.

## [Pathing Guide](pathing/README.md)

How the AI picks its route: elites, campfires, shops and ? rooms, how far ahead it looks, and a points system you can use.

## [Ad-hoc Studies](studies/README.md)

One-off questions answered from the same games:

- [Which colorless card from Neow?](studies/neow-colorless.md)
- [Necronomicon: who takes it, and what changes](studies/necronomicon.md)
- [Clumsy or a Strike: which should you remove?](studies/clumsy-or-strike.md)
- [Snecko Eye: the draw or the random costs?](studies/snecko-eye.md)
- [Which Ironclad card from Neow?](studies/neow-ironclad.md)
- [Is Ritual Dagger worth it?](studies/ritual-dagger.md)
- [Which combos make the Act 4 fights long?](studies/long-act4-fights.md)
- [What build themes does the AI win with?](studies/deck-map.md)
- [What build themes does the AI win with?](studies/deck-map.md)
- [How does the AI think about deck size?](studies/deck-size.md)
- [Does the AI really throw Smoke Bomb at once?](studies/smoke-bomb.md)
- [How does the AI pick its path?](pathing/README.md)

## [Why did the AI play that?](https://lock8586.github.io/sts-a20-ironclad-tier-lists/why/index.html)

**Experimental.** A first try at finding the reason behind a single move: change one thing about the position, ask the
AI again, and see whether it still wants the same move.

## [Event Guides](events/README.md)

A tier list of the events a ? room can turn into, and one page per event: what each button does, what the AI presses and
when, what it is worth, and how it does against each boss.

## [Future Work](future-work/README.md)

[Test Conventional Wisdom](future-work/README.md#test-conventional-wisdom): popular sayings to check against the data, one ticket each (CW-1 and up).

## How the numbers are made

Full write-up: **[METHOD.md](METHOD.md)**. Code to reproduce them: **[code/](code/README.md)**.

## Database

**[Download or query it on Hugging Face](https://huggingface.co/datasets/locke8586/sts-a20-ironclad-5m-tables)** (free,
about 6 GB): the tables behind these lists and guides, with every card reward, fight, shop and event choice from the same
5,000,000 games published by [StS-Apotheosis](https://sts-apotheosis.github.io/). [DuckDB](https://duckdb.org/) can query
it without downloading it all; examples are on that page.

## Credit

Data: [StS-Apotheosis/Greedy5M-001](https://huggingface.co/datasets/StS-Apotheosis/Greedy5M-001),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The tier lists are a derived analysis and are not endorsed by
the dataset's authors. Slay the Spire is by Mega Crit; this is an unofficial fan project.

## License

The code is under the [MIT license](LICENSE). The data it is counted from is CC BY 4.0, so keep the credit above if you reuse the lists.
