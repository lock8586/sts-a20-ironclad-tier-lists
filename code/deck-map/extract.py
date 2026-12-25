"""STS-130 step 1: final decks of winning runs -> count matrix (gid x card base name).
Run:  STS_INDEX=<folder with the parquet tables> python extract.py <out.npz> [every_nth_part=20]
Final deck = sum of deck_changes deltas over all floors; upgrades folded into the base name."""
import sys, duckdb, numpy as np
out = sys.argv[1]; step = int(sys.argv[2]) if len(sys.argv) > 2 else 20
import os; IDX = os.environ.get('STS_INDEX', 'index')  # folder holding the published parquet tables
parts = range(0, 500, step)
c = duckdb.connect(); c.execute("SET threads=2"); c.execute("SET memory_limit='2GB'")
rows = []
for p in parts:
    f = lambda t: f"{IDX}/{t}/p{p:02d}.parquet" if p < 100 else f"{IDX}/{t}/p{p}.parquet"
    rows += c.execute(f"""
      WITH w AS (SELECT gid FROM read_parquet('{f('games')}') WHERE heart_killed)
      SELECT d.gid, regexp_replace(d.card, '\\+[0-9]*$', '') AS card, sum(d.delta) AS n
      FROM read_parquet('{f('deck_changes')}') d JOIN w USING (gid)
      GROUP BY 1, 2 HAVING sum(d.delta) > 0""").fetchall()
    print('part', p, len(rows), flush=True)
gids = sorted({r[0] for r in rows}); gi = {g: i for i, g in enumerate(gids)}
cards = sorted({r[1] for r in rows}); ci = {k: i for i, k in enumerate(cards)}
M = np.zeros((len(gids), len(cards)), np.uint8)
for g, k, n in rows: M[gi[g], ci[k]] = min(n, 255)
np.savez_compressed(out, M=M, gids=np.array(gids), cards=np.array(cards))
print('winners', len(gids), 'cards', len(cards))
