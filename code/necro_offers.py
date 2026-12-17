"""Necronomicon study: one row per Cursed Tome book offer, from the indexed 5M games (see README.md).

State at the offer (deck, relics, HP, gold), the book, take or skip, and the AI's own chance of taking it.
"""
import sys
from pathlib import Path

import duckdb

BOOKS = "('Necronomicon','Enchiridion','Nilry''s Codex')"
TAKE, PROCEED = 207, 239  # action ids on the reward screen
COMBAT_REWARD = 9         # decision kind
OUT = Path("necro/offers")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    c = duckdb.connect()
    c.execute("SET threads=2; SET memory_limit='1GB'")
    first, last = (int(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (0, 500)
    for n in range(first, last):
        part = f"p{n:02d}"
        out = OUT / f"{part}.parquet"
        if out.exists():
            continue

        def t(table: str) -> str:
            return f"read_parquet('index/{table}/{part}.parquet')"

        def raw(table: str) -> str:
            return f"read_parquet('data/{part}/{table}.parquet')"

        c.execute(f"""CREATE OR REPLACE TEMP TABLE o AS
            SELECT r.gid, r.floor, r.relic AS book, r.taken, e.hp, e.max_hp, e.gold, e.deck_size,
                   g.seed, g.win, g.floor AS end_floor
            FROM {t('relic_rewards')} r
            JOIN {t('events')} e ON e.gid=r.gid AND e.floor=r.floor AND e.event='Cursed Tome' AND e.button=5
            JOIN {t('games')} g ON g.gid=r.gid
            WHERE r.relic IN {BOOKS}""")
        c.execute(f"""CREATE OR REPLACE TEMP TABLE deck AS
            SELECT gid, list(card ORDER BY card) AS deck FROM (
              SELECT d.gid, d.card, unnest(range(sum(d.delta)::BIGINT)) AS i
              FROM {t('deck_changes')} d JOIN o ON o.gid=d.gid AND d.floor<=o.floor
              GROUP BY d.gid, d.card HAVING sum(d.delta)>0)
            GROUP BY gid""")
        c.execute(f"""CREATE OR REPLACE TEMP TABLE rel AS
            SELECT r.gid, list(r.relic ORDER BY r.relic) AS relics
            FROM {t('relics')} r JOIN o ON o.gid=r.gid AND r.first_floor<=o.floor
            WHERE r.relic NOT IN {BOOKS} GROUP BY r.gid""")
        # the reward screen's decision rows, then only those rows of the (large) policy file
        c.execute(f"""CREATE OR REPLACE TEMP TABLE scr AS
            SELECT o.gid, d.game, d.t, d.action
            FROM {raw('decisions')} d
            JOIN {raw('games')} g ON g.game=d.game
            JOIN o ON o.seed=g.seed AND o.floor=d.floor
            WHERE d.kind={COMBAT_REWARD}""")
        c.execute(f"""CREATE OR REPLACE TEMP TABLE pol AS
            SELECT s.gid, s.t, q.legal_idx, q.pi FROM {raw('policy')} q
            JOIN scr s ON s.game=q.game AND s.t=q.t
            WHERE list_contains(q.legal_idx, {TAKE})""")
        c.execute(f"""CREATE OR REPLACE TEMP TABLE pt AS
            SELECT gid, arg_min(exp(pi[list_position(legal_idx, {TAKE})]), t) AS p_take FROM pol GROUP BY gid""")
        c.execute(f"""COPY (SELECT o.*, deck.deck, coalesce(rel.relics, []) AS relics, pt.p_take
            FROM o JOIN deck USING (gid) LEFT JOIN rel USING (gid) LEFT JOIN pt USING (gid))
            TO '{out}.tmp' (FORMAT parquet, COMPRESSION zstd)""")
        Path(f"{out}.tmp").rename(out)
        print(part, c.execute(f"SELECT count(*), count(p_take) FROM read_parquet('{out}')").fetchone(), flush=True)


if __name__ == "__main__":
    main()
