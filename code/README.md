# Reproducing the tier lists

> *The text on these pages was written by Claude Code (an AI) with human guidance. The numbers come from the 5,000,000 published games; the explanations are the AI's own.*

The method is in [METHOD.md](../METHOD.md). You need Python 3.11+, [uv](https://docs.astral.sh/uv/) and `git`.

| File | What it does |
|---|---|
| `download.py` | fetches the dataset and verifies checksums |
| `index_part.py`, `index_all.py` | replays each part (10,000 games) into small parquet tables |
| `fix_events.py` | after `event_screens.py` and `neow_extract.py`: rebuilds the `events` table so that events with one-button screens are complete (the file in the shared database) |
| `build_offers.py` | one row per item offered, plus saved totals in `offers.duckdb` |
| `make_tiers.py` | card, relic, potion and copy-count images |
| `shop_relics.py` | shop-only relic images, with the Situational row |
| `colorless.py` | colorless card images, with the Situational and Skip rows |
| `pairs.py` | card pair image |
| `combo_lists.py`, `combo_images.py` | card + relic and relic + relic pair scores and images |
| `index_potions.py` | which potions each run held, was given and used (three more tables) |
| `extract.py`, `card_guides.py`, `guidelib.py` | the card guides in `cards/` |
| `copies_extract.py`, `copies_section.py` | the "How many copies" part of each card guide |
| `relic_extract.py`, `relic_guides.py` | the relic guides in `relics/` |
| `charts.py` | the charts and collapsed tables on the guide pages, and the HTML versions in `docs/` |
| `neow_extract.py`, `neow_guides.py` | the Neow guides in `neow/` and their images |
| `event_screens.py`, `event_extract.py`, `event_guides.py` | the event guides in `events/` and their image |
| `potion_extract.py`, `potion_guides.py`, `potion_fight_extract.py`, `potion_fights.py` | the potion guides in `potions/` |
| `colorless_study.py` | study: Neow's colorless cards |
| `removal_curses.py`, `removal_games.py`, `removal_study.py` | study: Clumsy or a Strike |
| `patch_snecko_study.py`, `snecko_games.py`, `snecko_data.py`, `snecko_study.py` | study: Snecko Eye |
| `necro_offers.py`, `necro_analyze.py` | study: Necronomicon (run from the folder holding `data/` and `index/`: offers first, then analyze) |
| `neow_cards_study.py` | study: Neow's Ironclad cards |
| `dagger_extract.py`, `dagger_stats.py`, `dagger_study.py` | study: Ritual Dagger |
| `encounter_extract.py`, `encounter_guides.py` | the enemy guides in `enemies/` |
| `card_fights.py`, `elite_pilot_patch.py`, `card_fights.json` | the tested card results in the enemy guides |
| `curse_extract.py`, `curse_stats.py`, `curse_event_pay.py`, `curse_guides.py` | the curse guides in `curses/` and their tier image |
| `tierdraw.py` | draws the images |

## 1. Get the replay reader

The recordings are replayed with the authors' own tool, [sts-trace](https://github.com/StS-Apotheosis/sts-trace):

```
git clone https://github.com/StS-Apotheosis/sts-trace.git
cd sts-trace && uv sync          # includes the game engine as a prebuilt wheel
```

Run steps 2 and 3 with its Python (`sts-trace/.venv/bin/python`, or `.venv\Scripts\python` on Windows).

## 2. Download

```
python -I download.py --root data --no-policy
```

`--no-policy` skips the per-decision probabilities, which nothing here uses: about 19 GB instead of about 110 GB.

## 3. Index

```
python -I index_all.py --data data --out index --workers 3
```

This is the slow part: about 5 minutes per part on one thread of a desktop CPU, so roughly 40 core-hours for all 500
parts. The result is about 5.5 GB. To try things out, index a few parts only (`index_part.py --part data/p00 --out index`).

## 4. Offers and images

In any Python environment:

```
pip install -r requirements.txt
python build_offers.py build  --index index --out work --workers 4
python build_offers.py pool   --index index --out work --workers 4     # relic lists
python build_offers.py copies --index index --out work --workers 4     # copy-count lists
python build_offers.py merge  --out work                              # -> work/offers.duckdb
python make_tiers.py --db work/offers.duckdb --out images
python shop_relics.py --index index --db work/offers.duckdb --out images
python colorless.py --index index --db work/offers.duckdb --out images
python pairs.py  --index index --db work/offers.duckdb --out images
```

Building offers takes about 2 seconds and 0.6 GB per part and worker. With fewer parts, pass `--parts FIRST END`. After
`merge`, a list is a query that takes milliseconds:

```
python build_offers.py tiers --out work --source reward --kind card --act 2
```

## 5. Card guides

After `merge`:

The card guides also need to know which potions each run held. That is a second replay of every part, about as slow as
step 3. It writes to its own folder; move the three tables next to the others:

```
python -I index_all.py --script index_potions.py --data data --out index_potions --workers 3
mv index_potions/potions_held index_potions/potion_drops index_potions/potion_use_detail index/
```

Then:

```
python extract.py --index index --db work/offers.duckdb --out work/guides --workers 2
python copies_extract.py cells --index index --out work/copies
python copies_extract.py summary --cells work/copies --out work/copies.parquet
python card_guides.py --db work/offers.duckdb --work work/guides --copies work/copies.parquet --out cards
```

About 15 minutes and 1 GB per worker for all 500 parts.

## 6. Relic guides

After `merge` and the card guides (step 5):

```
python relic_extract.py --index index --offers work/offers --db work/offers.duckdb --out work/relics --workers 2
python relic_guides.py --db work/offers.duckdb --work work/relics --card-work work/guides --cards ../cards --out relics
```

About 20 minutes and 1 GB per worker for all 500 parts.

## 7. Neow guides

Needs the raw parts as well as `index` (step 3) and `work/offers` (step 4). `neow_extract.py options` runs in sts-trace's
environment (the one `index_part.py` uses):

```
python neow_extract.py options --data data --out work/neow
python neow_extract.py sums --options work/neow --index index --offers work/offers --out work/neow_sums.pkl
python neow_extract.py subs --options work/neow --index index --out work/neow_subs.pkl
python neow_guides.py --sums work/neow_sums.pkl --subs work/neow_subs.pkl --cards ../cards --out ../neow --images ../images
```

About 10 minutes for all 500 parts.

## 8. Event guides

Needs the raw parts as well as `index` (step 3) and `work/offers` (step 4). `event_screens.py` runs in sts-trace's
environment, once per part (`index_all.py --script event_screens.py` runs many):

```
python event_screens.py --part data/p00 --out work/index_events
python event_extract.py --events work/index_events --index index --db work/offers.duckdb --out work/events --workers 2
python event_picks.py --events work/index_events --index index --out work/picks.pkl
python event_repeat_extract.py --events work/index_events --index index --out work/repeat.pkl
python dead_adventurer_extract.py --data data --index index --out work/dead p00 p01 ...
python dead_adventurer_extract.py --index index --out work/dead --merge work/dead.pkl
python event_guides.py --dead work/dead.pkl --repeat work/repeat.pkl --work work/events --picks work/picks.pkl --cards ../cards --relics ../relics --out ../events --images ../images
```

The replay takes about 3 minutes per part and core; the rest about 30 minutes for all 500 parts.

## 9. Potion guides

After `merge`, `index_potions.py` (step 5) and the card guides:

```
python potion_extract.py --index index --db work/offers.duckdb --out work/potions --workers 3
python potion_guides.py --db work/offers.duckdb --work work/potions --cards ../cards --out potions
```

Set `OPENBLAS_NUM_THREADS=1`. About 5 minutes and under 1 GB per worker for all 500 parts.

The "Fights where it stands out" sections come after (about 6 minutes), before `charts.py`:

```
python potion_fight_extract.py --index index --out work/potion_fights --workers 2
python potion_fights.py .. --work work/potion_fights
```

## 10. Card + relic and relic + relic pairs

After steps 5 and 6 (needs their `extract.py` and `relic_extract.py` output). Seconds, about 2 GB:

```
python combo_lists.py  --db work/offers.duckdb --cards work/guides --relics work/relics --out work/pairs.json
python combo_images.py work/pairs.json ../images
```

## 11. Charts

After any change to the guide pages:

```
python code/charts.py . --pages-url https://lock8586.github.io/sts-a20-ironclad-tier-lists/
```

Run from the top of this repo. Standard library only, a few seconds. It rewrites the guide pages and rebuilds `docs/`.

## Ad-hoc studies

### Ad-hoc study: Neow's colorless cards

Needs steps 2 and 7.

```
python colorless_study.py rows --options work/neow --index index --out work/colorless
python neow_extract.py subs --options work/neow --index index --out work/neow_subs.pkl
python colorless_study.py build .. --rows work/colorless --sums work/neow_sums.pkl --subs work/neow_subs.pkl
```

### Ad-hoc study: Clumsy or a Strike

The counts need steps 2 and 3 (the raw games and their index).

```
python removal_curses.py index > curses.json
python removal_study.py build .. --curses curses.json
```

The forced test also needs a GPU, PyTorch and `python/` from the
[Apotheosis repository](https://github.com/StS-Apotheosis/Apotheosis) at v1.2.0 with its `pi3c10.pt` network.

```
python removal_games.py find --data data --index index --out work/sites
python removal_games.py run --data data --sites work/sites --ckpt pi3c10.pt --out work/pairs
python removal_study.py build .. --curses curses.json --sites work/sites --pairs work/pairs
```

### Ad-hoc study: Snecko Eye's two halves

Needs the [Apotheosis repo](https://github.com/StS-Apotheosis/Apotheosis) at v1.2.0, a Rust toolchain and a GPU. The
engine is changed in a copy, only to hand out one half of the relic.

```
python patch_snecko_study.py <copy of Apotheosis>      # then build it: cargo build --release -p sts-py --features rng-fix
python snecko_games.py find --data data --index index --out work/sites --parts 20
python snecko_games.py run --sites work/sites --out work/fights --mode fight --n 4000 --ckpt pi3c10.pt
python snecko_games.py run --sites work/sites --out work/runs --mode run --n 4000 --arms none,draw,confuse,full --ckpt pi3c10.pt
python snecko_data.py --db apotheosis.duckdb --out work/screens.parquet
python snecko_games.py find --data data --index index --out work/sites_took --parts 20 --took work/screens.parquet
python snecko_games.py run --sites work/sites_took --out work/took_runs --mode run --n 4000 --arms none,draw,confuse,full --ckpt pi3c10.pt
python snecko_study.py sums --fights work/fights --runs work/runs --took work/took_runs --screens work/screens.parquet --out work/snecko.json
python snecko_study.py build .. --sums work/snecko.json
```

### Ad-hoc study: Neow's Ironclad cards

Needs steps 2 and 7.

```
python neow_cards_study.py rows --options work/neow --index index --out work/neowcards
python neow_extract.py subs --options work/neow --index index --out work/neow_subs.pkl
python neow_cards_study.py build .. --rows work/neowcards --sums work/neow_sums.pkl --subs work/neow_subs.pkl
```

### Ad-hoc study: Ritual Dagger

Needs steps 2 and 3, and the DuckDB file. `gids.csv` lists part, seed and gid of the games that gained a Ritual Dagger.

```
python -I dagger_extract.py gids.csv work/dagger
python dagger_stats.py apotheosis.duckdb work/dagger work/dagger/stats.json
python dagger_study.py build .. --stats work/dagger/stats.json
```

## 10. Enemy guides

After `index_all.py` and `index_potions.py` (step 5):

```
python encounter_extract.py --index index --out work/enemies --workers 3
python encounter_guides.py --work work/enemies --clone .. --out ../enemies --images ../images
```

About 8 minutes for all 500 parts.

## Ad-hoc study: long-act4-fights

Needs the index (step 5).

```
python long_act4_study.py rows --index index --out work/long_act4.npz
python long_act4_study.py plays --data <dataset parts> --index index --out work/plays
python long_act4_study.py rows --index index --plays work/plays --long 110 --out work/long_act4_cards.npz
python long_act4_study.py build .. --sums work/long_act4.npz --cards work/long_act4_cards.npz
```

## 11. Card pages: tested in each fight

After `card_guides.py`, and before `charts.py`:

```
python card_fight_pages.py ..
```

## 12. Curse guides

Needs `index` (step 3). `curse_extract.py` takes a few minutes with 2 workers:

```
python curse_extract.py --index index --out work/curses --parts 0 500 --workers 2
python curse_stats.py work/curses curse_results.json
python curse_event_pay.py index curse_pay.json 100
python curse_guides.py --results curse_results.json --pay curse_pay.json --out built --events ../events
```

## Differences from the images in this repo

None known: the card, shop card and potion images are drawn by `make_tiers.py`, with the margin of error from the formula in
METHOD.md.
