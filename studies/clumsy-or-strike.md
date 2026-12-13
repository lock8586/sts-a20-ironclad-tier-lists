# Clumsy or a Strike: which should you remove?

[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human

**Preliminary.**

Your deck holds the curse Clumsy and a [Strike](../cards/strike.md), and you get to remove a card. These are one AI's results, from 5,000,000 games, not a human's.

## The short answer

- **The AI almost never removes Clumsy:** 0.63% of the removals where it could have taken a Strike instead. Every other curse is removed far more often, from 31.6% to 99.96% of the time.
- With Clumsy in the deck it removes a Strike 91.1% of the time, about as often as with no curse at all (92.4%). It treats Clumsy almost as if it were not there.
- So the AI's answer is **remove the Strike**. That is what it chooses, not yet proof of what wins: a test that plays both choices out from the same position is running, and will be added here.

## Clumsy against the other curses

Every removal in the 5,000,000 games where at least one Strike could have been taken and the deck held one removable curse (or none). What did the AI take?

### How often it removes the curse

![How often the curse is removed](charts/clumsy-or-strike-curse-removed.svg)

### How often it removes a Strike instead

![How often a Strike is removed](charts/clumsy-or-strike-strike-removed.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | Removes the curse | Removes a Strike | Something else | Removals |
|---|---:|---:|---:|---:|
| Clumsy | 0.63% ±0.05 | 91.1% ±0.18 | 8.3% | 98k |
| Parasite | 31.6% ±0.26 | 60.3% ±0.28 | 8.2% | 138k |
| Injury | 49.5% ±0.49 | 45.3% ±0.48 | 5.3% | 60k |
| Decay | 66.9% ±0.30 | 29.0% ±0.28 | 4.1% | 148k |
| Writhe | 76.4% ±0.35 | 20.1% ±0.33 | 3.4% | 82k |
| Shame | 81.2% ±0.38 | 15.9% ±0.35 | 3.0% | 61k |
| Doubt | 92.9% ±0.14 | 6.3% ±0.13 | 0.75% | 239k |
| Pain | 93.7% ±0.15 | 5.7% ±0.14 | 0.62% | 184k |
| Regret | 99.0% ±0.06 | 0.81% ±0.05 | 0.21% | 160k |
| Normality | 99.96% ±0.02 | 0.0% ±0.00 | 0.04% | 53k |
| No curse | – | 92.4% ±0.02 | 7.6% | 11.9M |

</details>

### By act

How often the curse is removed.

![Curse removal by act](charts/clumsy-or-strike-curse-by-act.svg)

<details>
<summary title="Show the table">▦ Table</summary>

| Curse | Act 1 | Act 2 | Act 3 | Act 4 |
|---|---:|---:|---:|---:|
| Clumsy | 1.4% ±0.13 | 0.54% ±0.09 | 0.05% ±0.03 | 0.02% ±0.02 |
| Parasite | 80.6% ±0.57 | 26.4% ±0.88 | 10.6% ±0.30 | 22.6% ±0.35 |
| Injury | 82.5% ±0.56 | 28.3% ±1.0 | 12.3% ±0.62 | 21.7% ±0.76 |
| Decay | 98.4% ±0.15 | 75.1% ±0.43 | 40.1% ±0.53 | 42.8% ±0.65 |
| Writhe | 96.8% ±0.28 | 74.9% ±0.64 | 59.4% ±0.72 | 69.5% ±0.76 |
| Shame | 98.1% ±0.21 | 74.8% ±0.90 | 61.8% ±0.87 | 74.3% ±0.82 |
| Doubt | 98.1% ±0.07 | 71.6% ±0.85 | 55.9% ±0.95 | 66.7% ±0.89 |
| Pain | 99.81% ±0.03 | 90.3% ±0.32 | 77.0% ±0.64 | 83.0% ±0.69 |
| Regret | 99.94% ±0.02 | 99.24% ±0.10 | 96.6% ±0.25 | 96.4% ±0.36 |
| Normality | 99.96% ±0.02 | 99.91% ±0.10 | 99.95% ±0.03 | 100.0% ±0.00 |

</details>

### A Strike: with Clumsy and without

How often a Strike is removed, act by act.

![Strike removal with and without Clumsy](charts/clumsy-or-strike-strike-clumsy-by-act.svg)

## Limits

- The first part shows what this AI prefers. Its habit can be wrong, and a rate does not say how many wins the choice is worth.
- Clumsy is Ethereal: unplayed, it exhausts by itself at the end of the turn. Most other curses do not.
- Removing Parasite costs 3 Max HP, which is one reason to leave it.
- Rows count decks whose only removable curse is that one. Curses that cannot be removed do not count.
- Relics that remove two cards at once (Empty Cage) and the Neow removal are left out.
- ± = 2 standard errors, about a 95% range. With this many removals most ranges are too small to see.

## How this was counted

Code: [removal_curses.py](../code/removal_curses.py) counts the removals, [removal_study.py](../code/removal_study.py) makes this page.
