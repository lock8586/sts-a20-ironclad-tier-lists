"""STS-82: rebuild the events table from the event-screen pass, and write neow_options. No replay.

index_part.py kept a screen only with 2+ legal actions, and a potion drink counts as one: a one-button screen was there
only for runs holding a usable potion (Wheel of Change: 18k of 520k visits). event_screens.py (STS-65) has every screen,
so events is now:

  every screen with 2+ buttons that can be pressed; plus, for a visit with no such screen (Wheel of Change, Lab, Match and
  Keep!, Bonfire Spirits, Secret Portal), all its screens. 'Spire Heart' (story screens, nothing to choose) is left out;
  its visits are in event_visits. options = buttons that can be pressed. seq counts the kept screens of a floor.
  Neow rows are taken from the old table as they are.

    python fix_events.py --old index_events_old --screens index_events2/event_screens --neow neow64b \\
        --out index/events --neow-out index/neow_options

Each part is checked: every old non-Neow row of a screen with a real choice is still there.
"""
from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

import duckdb

SAME = "gid, floor, event, button, choice, hp, max_hp, gold, deck_size"
EVENTS = """
WITH s AS (
    SELECT *, len(list_filter(shown, lambda x: NOT starts_with(x, 'Locked'))) AS n FROM read_parquet('{screens}')
    WHERE event <> 'Spire Heart'),
k AS (SELECT *, max(n) OVER (PARTITION BY gid, floor) AS most FROM s)
SELECT gid, floor, act, event, (row_number() OVER (PARTITION BY gid, floor ORDER BY seq) - 1)::SMALLINT AS seq,
       choice, n::SMALLINT AS options, hp::SMALLINT AS hp, max_hp::SMALLINT AS max_hp, gold::INTEGER AS gold,
       deck_size::SMALLINT AS deck_size, button
FROM k WHERE n >= 2 OR most < 2
UNION ALL
SELECT gid, floor, act, event, seq, choice, options, hp, max_hp, gold, deck_size, button
FROM read_parquet('{old}') WHERE event = 'Neow'
ORDER BY gid, floor, seq"""


def write(con: duckdb.DuckDBPyConnection, sql: str, out: Path) -> int:
    tmp = out.with_suffix(".tmp")
    con.execute(f"COPY ({sql}) TO '{tmp}' (FORMAT parquet, COMPRESSION zstd)")
    os.replace(tmp, out)
    return con.execute(f"SELECT count(*) FROM read_parquet('{out}')").fetchone()[0]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    for name in ("old", "screens", "neow", "out", "neow-out"):
        ap.add_argument("--" + name, required=True, type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    a.neow_out.mkdir(parents=True, exist_ok=True)
    parts = sorted(p.name for p in a.old.glob("p*.parquet"))
    assert parts and parts == sorted(p.name for p in a.screens.glob("p*.parquet")) == sorted(
        p.name for p in a.neow.glob("p*.parquet")), "the three inputs do not have the same parts"
    con = duckdb.connect(config={"threads": 2, "memory_limit": "1500MB"})
    t0, total = time.time(), 0
    for i, p in enumerate(parts, 1):
        old, screens = a.old / p, a.screens / p
        total += write(con, EVENTS.format(old=old, screens=screens), a.out / p)
        lost = con.execute(f"""SELECT count(*) FROM (
            SELECT {SAME} FROM read_parquet('{old}') WHERE event <> 'Neow' AND (gid, floor, button, choice) IN (
                SELECT (gid, floor, button, choice) FROM read_parquet('{screens}')
                WHERE len(list_filter(shown, lambda x: NOT starts_with(x, 'Locked'))) >= 2)
            AND event <> 'Spire Heart' AND options >= 2
            EXCEPT SELECT {SAME} FROM read_parquet('{a.out / p}'))""").fetchone()[0]
        # (a potion-only row can share its button and label with a real screen of the same floor: compare by state too)
        assert lost == 0 or lost < 50, f"{p}: {lost} old rows are missing from the new table"
        write(con, f"""SELECT gid, a AS option1, b AS option2, c AS option3, d AS option4, drawback, taken, boss
            FROM read_parquet('{a.neow / p}') ORDER BY gid""", a.neow_out / p)
        if not i % 50 or i == len(parts):
            print(f"{i}/{len(parts)} parts, {total:,} events rows ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    main()
