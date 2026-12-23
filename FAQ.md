# Stream FAQ

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

Questions that viewers ask often while the AI plays on stream. In chat, `!faq 2` gives answer 2.

## 1. What is this AI, and is it an LLM?

It's Apotheosis, a Slay the Spire AI made by SnakeLemma (https://github.com/legendre6891), not by the streamer. It is not a chatbot or LLM: it is a neural network of about 14 million parameters that learned the game by reinforcement learning, playing against itself. https://sts-apotheosis.github.io/

## 2. What is "search"?

Without search, the network takes its first choice. With search, it also tries the options ahead in many copies of the game, with the unknown parts (draws, enemy moves) rerolled each time, then picks. About 93.5% wins without, 97.1% with (author's numbers). Search is skipped when a run is nearly won.

## 3. Is it still learning while we watch?

No. It was trained before the stream on a huge number of games. These runs are not fed back into it.

## 4. Does it know the seed or the draw order? Is it cheating?

No. It only sees what a player could see. When it looks ahead, the hidden parts are rerolled at random. It plays with the game's normal randomness.

## 5. What does the win % mean? Why does it start in the low 90s?

It's the network's own guess at killing the Heart from here. It was trained on play without search, so early in a run it reads lower than the 97% that search reaches. It moves with each fight, pick and floor, and it is an estimate: a high number can still lose.

## 6. Why does it skip card rewards without opening the pack?

It can see the cards without opening the pack, so it has already decided it wants none of them. Skipping a card is often right: a weak card makes the deck worse. After fights the stream opens the pack first so you can see what it passed on.

## 7. Why does it leave relics (or keys) behind?

It takes what it thinks raises its chance to win, and some relics lower it: it usually walks away from the Golden Idol, for example. It can also give up a chest relic to take the Sapphire Key, which is needed to reach the Heart.

## 8. Why is it stalling a fight?

Usually to get something that lasts: Feed for max HP, Reaper to heal, and similar. It was trained with a hard limit of 30 turns per fight (going past it counted as a loss), so it can't stall forever.

## 9. Why did it just make a weird play?

It only cares about winning the run, not about looking good or saving turns. This shows most when the win chance is close to 100%: the choice won't make a difference to the win %, because it is going to win anyway, so it may do odd things. It also makes real mistakes sometimes.

## 10. Why does it sometimes play slowly?

Most of the wait is on purpose, so viewers can follow and read the odds. Search also takes longer on close decisions.

## 11. Which characters does it play? What about StS 2?

Mainly Ironclad at Ascension 20 with the Heart. There is an early Silent model, and a Defect model is planned. Watcher is not planned for now, but may be if there is enough community demand. The Apotheosis project has no plans for Slay the Spire 2.

## 12. How is the win streak counted?

Heart kills in a row. A death resets it. If the software crashes, the run is reviewed by hand to decide whether it breaks the streak. Runs lost to an internet outage are not counted.

## 13. How do the tier lists and stats work? Where can I see them?

They come from 5 million games the AI played without search, so they describe what works for this AI, not necessarily for you. https://github.com/lock8586/sts-a20-ironclad-tier-lists (in chat: !tiers, !ref, !ask).

## 14. Can I run it myself?

Yes. The network and the game mod are public: start at https://sts-apotheosis.github.io/. Community Discord: !discord.
