"""STS-107: deck size in the 5M games. Run (one chunk = 25 parts = 250k games, resumable):

    python extract.py out [first_chunk] [last_chunk]

Writes out/c<NN>.pkl per chunk:
  offers  {(universe, checkpoint): {item: {metric: [numerator, denominator]}}}: offered vs not offered, within strata
          of (floor, room, deck size before, number offered). numerator = sum over strata of offered total minus
          offered count x the not-offered mean; denominator = offered count.
  skip / purge / events / deck: counts by floor and deck size for "what the AI does".
"""
import os
import pickle
import sys
import time

import duckdb
import numpy as np

IDX = os.environ.get("STS_INDEX", "index")
PARTS = 25
CPS = (16, 33, 50)
METRICS = ("deck", "adds", "removes", "skips", "screens", "got")
BASE = r"regexp_replace(card, '\+[0-9]*$', '')"

# universe -> (checkpoints, SQL giving gid, floor, room, deck, items (list)). `deck` is the size before the offer.
UNIVERSES = {
    "card1": (CPS, "SELECT gid, floor, room, deck_size deck, list_transform(offered, lambda x: 'c:' || regexp_replace(x, '\\+[0-9]*$', '')) items FROM card_rewards WHERE act=1 AND floor<16"),
    "card2": (CPS[1:], "SELECT gid, floor, room, deck_size deck, list_transform(offered, lambda x: 'c:' || regexp_replace(x, '\\+[0-9]*$', '')) items FROM card_rewards WHERE act=2 AND floor<33"),
    "boss1": (CPS[1:], "SELECT b.gid, 16 floor, 'BOSS' room, f.deck_size deck, list_transform(b.offered, lambda x: 'r:' || x) items FROM boss_relics b JOIN floors f ON f.gid=b.gid AND f.floor=16 WHERE b.act=1"),
    "boss2": (CPS[2:], "SELECT b.gid, 33 floor, 'BOSS' room, f.deck_size deck, list_transform(b.offered, lambda x: 'r:' || x) items FROM boss_relics b JOIN floors f ON f.gid=b.gid AND f.floor=33 WHERE b.act=2"),
    "relic1": (CPS, "SELECT r.gid, r.floor, r.room, f.deck_size deck, ['r:' || r.relic] items FROM relic_rewards r JOIN floors f USING (gid, floor) WHERE r.act=1"),
    "relic2": (CPS[1:], "SELECT r.gid, r.floor, r.room, f.deck_size deck, ['r:' || r.relic] items FROM relic_rewards r JOIN floors f USING (gid, floor) WHERE r.act=2"),
    "shop1": (CPS, "SELECT s.gid, s.floor, 'SHOP' room, any_value(f.deck_size) deck, list(CASE item_type WHEN 'relic' THEN 'r:' || item ELSE 'c:' || regexp_replace(item, '\\+[0-9]*$', '') END) items FROM shop_items s JOIN floors f USING (gid, floor) WHERE s.act=1 AND item_type IN ('relic','card') GROUP BY s.gid, s.floor"),
    "shop2": (CPS[1:], "SELECT s.gid, s.floor, 'SHOP' room, any_value(f.deck_size) deck, list(CASE item_type WHEN 'relic' THEN 'r:' || item ELSE 'c:' || regexp_replace(item, '\\+[0-9]*$', '') END) items FROM shop_items s JOIN floors f USING (gid, floor) WHERE s.act=2 AND item_type IN ('relic','card') GROUP BY s.gid, s.floor"),
    "event1": (CPS, "SELECT gid, floor, 'EVENT' room, deck_size deck, ['e:' || event] items FROM events WHERE act=1 AND floor>0 AND seq=0"),
    "event2": (CPS[1:], "SELECT gid, floor, 'EVENT' room, deck_size deck, ['e:' || event] items FROM events WHERE act=2 AND seq=0"),
    "act1boss": (CPS, "SELECT gid, 1 floor, 'BOSS' room, 0 deck, ['b:' || encounter] items FROM fights WHERE act=1 AND room='BOSS'"),
    "act2boss": (CPS[1:], "SELECT x.gid, 17 floor, 'BOSS' room, f.deck_size deck, ['b:' || x.encounter] items FROM fights x JOIN floors f ON f.gid=x.gid AND f.floor=17 WHERE x.act=2 AND x.room='BOSS'"),
    "act3boss": (CPS[2:], "SELECT x.gid, 34 floor, 'BOSS' room, f.deck_size deck, ['b:' || x.encounter] items FROM fights x JOIN floors f ON f.gid=x.gid AND f.floor=34 WHERE x.act=3 AND x.room='BOSS' QUALIFY row_number() OVER (PARTITION BY x.gid ORDER BY x.fid)=1"),
}
# a run that already has / has already met X cannot be offered it: leave it out of X's "not offered" runs
ONCE = ("boss2", "relic1", "relic2", "shop1", "shop2", "event1", "event2")


def views(con, chunk):
    parts = range(chunk * PARTS, (chunk + 1) * PARTS)
    for t in ("games", "floors", "fights", "card_rewards", "boss_relics", "relic_rewards", "shop_items", "events",
              "deck_changes", "relics"):
        files = ",".join(f"'{IDX}/{t}/p{p:02d}.parquet'" for p in parts)
        con.execute(f"CREATE OR REPLACE VIEW {t} AS SELECT * FROM read_parquet([{files}])")


def chunk_run(con, chunk):
    views(con, chunk)
    first = chunk * PARTS * 10000
    n_games = PARTS * 10000
    g_of = lambda gid: np.asarray(gid, np.int64) - first
    # every item a run got, with the floor and how many times
    con.execute(f"""CREATE OR REPLACE TEMP TABLE got AS
        SELECT gid, 'c:' || {BASE} item, floor, sum(delta) n FROM deck_changes GROUP BY ALL HAVING sum(delta) > 0
        UNION ALL SELECT gid, 'r:' || relic, first_floor, 1 FROM relics
        UNION ALL SELECT gid, 'e:' || event, floor, 1 FROM events WHERE seq=0 AND floor>0
        UNION ALL SELECT gid, 'b:' || encounter, CASE act WHEN 1 THEN 1 WHEN 2 THEN 17 ELSE 34 END, 1 FROM fights WHERE room='BOSS'""")
    names = [r[0] for r in con.execute("SELECT DISTINCT item FROM got ORDER BY 1").fetchall()]
    iid = {n: i for i, n in enumerate(names)}
    con.execute("CREATE OR REPLACE TEMP TABLE ids (item VARCHAR, i INTEGER)")
    con.executemany("INSERT INTO ids VALUES (?, ?)", list(iid.items()))
    ni = len(names)
    g = con.execute("SELECT g.gid, floor, i, n FROM got g JOIN ids USING (item)").fetchnumpy()
    gg, gf, gi, gn = g_of(g["gid"]), np.asarray(g["floor"]), np.asarray(g["i"]), np.asarray(g["n"], np.float32)
    first_floor = np.full((n_games, ni), 127, np.int8)
    np.minimum.at(first_floor, (gg, gi), gf.astype(np.int8))

    # per run at each checkpoint: deck size, cards added, cards removed, rewards skipped, reward screens
    state, held = {}, {}
    for c in CPS:
        m = np.zeros((n_games, 5), np.float32)
        reached = np.zeros(n_games, bool)
        r = con.execute(f"SELECT gid, deck_size d FROM floors WHERE floor={c} AND deck_size IS NOT NULL").fetchnumpy()
        m[g_of(r["gid"]), 0], reached[g_of(r["gid"])] = r["d"], True
        r = con.execute(f"""SELECT gid, sum(greatest(d,0)) a, sum(greatest(-d,0)) rm FROM (
              SELECT gid, floor, {BASE} b, sum(delta) d FROM deck_changes WHERE floor BETWEEN 1 AND {c} GROUP BY ALL)
              GROUP BY gid""").fetchnumpy()
        m[g_of(r["gid"]), 1], m[g_of(r["gid"]), 2] = r["a"], r["rm"]
        r = con.execute(f"""SELECT gid, count(*) FILTER (choice IN ('(skip)','(Singing Bowl)')) s, count(*) n
              FROM card_rewards WHERE floor<{c} GROUP BY gid""").fetchnumpy()
        m[g_of(r["gid"]), 3], m[g_of(r["gid"]), 4] = r["s"], r["n"]
        state[c] = (m, reached)
        h = np.zeros((n_games, ni), np.float32)
        keep = gf <= c
        np.add.at(h, (gg[keep], gi[keep]), gn[keep])
        held[c] = h

    offers = {}
    for uni, (cps, sql) in UNIVERSES.items():
        con.execute(f"CREATE OR REPLACE TEMP TABLE u AS SELECT row_number() OVER () rid, * FROM ({sql}) WHERE deck IS NOT NULL")
        r = con.execute("""SELECT rid, gid, floor,
              dense_rank() OVER (ORDER BY floor, room, deck, len(items)) - 1 s FROM u ORDER BY rid""").fetchnumpy()
        rg, rf, rs = g_of(r["gid"]), np.asarray(r["floor"], np.int8), np.asarray(r["s"], np.int64)
        o = con.execute("""SELECT DISTINCT rid - 1 row, i FROM (SELECT rid, unnest(items) item FROM u)
              JOIN ids USING (item)""").fetchnumpy()
        orow, oi = np.asarray(o["row"], np.int64), np.asarray(o["i"], np.int64)
        offered_items = np.unique(oi)
        ns = int(rs.max()) + 1
        for c in cps:
            m, reached = state[c]
            keep = reached[rg]
            s, gm = rs[keep], rg[keep]
            newrow = np.cumsum(keep) - 1
            ko = keep[orow]
            orw, oit = newrow[orow[ko]], oi[ko]
            key = s[orw] * ni + oit
            cnt = lambda w=None: np.bincount(key, weights=w, minlength=ns * ni).reshape(ns, ni)[:, offered_items]
            n = np.bincount(s, minlength=ns).astype(float)[:, None]
            n1 = cnt()
            before = None
            if uni in ONCE:
                before = first_floor[gm] < rf[keep][:, None]
                before[orw, oit] = False  # an offered row is never also "already had"
                nb = np.stack([np.bincount(s, weights=before[:, x], minlength=ns) for x in offered_items], 1)
            else:
                nb = np.zeros_like(n1)
            n0 = n - n1 - nb
            use = (n1 > 0) & (n0 > 0)
            res = {names[x]: {} for x in offered_items}
            ms = m[gm]
            for k, metric in enumerate(METRICS):
                if metric == "got":
                    col = held[c][gm]
                    y_off = cnt(col[orw, oit])
                    cols = (col[:, x] for x in offered_items)
                else:
                    y = ms[:, k].astype(np.float64)
                    y_off = cnt(y[orw])
                    total = np.bincount(s, weights=y, minlength=ns)
                    cols = None
                if metric == "got":
                    y_all, y_b = [], []
                    for j, v in enumerate(cols):
                        y_all.append(np.bincount(s, weights=v, minlength=ns))
                        y_b.append(np.bincount(s, weights=v * before[:, offered_items[j]], minlength=ns)
                                   if before is not None else np.zeros(ns))
                    y_all, y_b = np.stack(y_all, 1), np.stack(y_b, 1)
                else:
                    y_all = total[:, None]
                    y_b = (np.stack([np.bincount(s, weights=y * before[:, x], minlength=ns) for x in offered_items], 1)
                           if before is not None else 0)
                diff = y_off - n1 * (y_all - y_off - y_b) / np.maximum(n0, 1)
                num, den = (diff * use).sum(0), (n1 * use).sum(0)
                for j, x in enumerate(offered_items):
                    res[names[x]][metric] = [float(num[j]), float(den[j])]
            # does the offer change who gets to the checkpoint? all rows, not only the runs that got there
            key_all = rs[orow] * ni + oi
            cnt_all = lambda w=None: np.bincount(key_all, weights=w, minlength=ns * ni).reshape(ns, ni)[:, offered_items]
            y = reached[rg].astype(np.float64)
            n = np.bincount(rs, minlength=ns).astype(float)[:, None]
            n1, y1 = cnt_all(), cnt_all(y[orow])
            nb = yb = 0
            if uni in ONCE:
                had = first_floor[rg] < rf[:, None]
                had[orow, oi] = False
                nb = np.stack([np.bincount(rs, weights=had[:, x], minlength=ns) for x in offered_items], 1)
                yb = np.stack([np.bincount(rs, weights=y * had[:, x], minlength=ns) for x in offered_items], 1)
            n0 = n - n1 - nb
            use = (n1 > 0) & (n0 > 0)
            diff = y1 - n1 * (np.bincount(rs, weights=y, minlength=ns)[:, None] - y1 - yb) / np.maximum(n0, 1)
            for j, x in enumerate(offered_items):
                res[names[x]]["reached"] = [float((diff * use).sum(0)[j]), float((n1 * use).sum(0)[j])]
            offers[(uni, c)] = res
        print(f"  {uni} rows={len(rg)} items={len(offered_items)}", flush=True)

    q = lambda sql: con.execute(sql).fetchall()
    return {
        "offers": offers,
        "skip": q("""SELECT act, floor, room, deck_size, count(*), count(*) FILTER (choice='(skip)'),
                     count(*) FILTER (choice='(Singing Bowl)') FROM card_rewards GROUP BY ALL"""),
        "purge": q("""SELECT s.floor, f.deck_size, count(*) FILTER (affordable), count(*) FILTER (bought), count(*)
                      FROM shop_items s JOIN floors f USING (gid, floor) WHERE item_type='purge' GROUP BY ALL"""),
        "events": q("SELECT event, choice, floor, deck_size, count(*) FROM events WHERE seq=0 AND floor>0 GROUP BY ALL"),
        "deck": q("SELECT floor, deck_size, count(*) FROM floors WHERE deck_size IS NOT NULL GROUP BY ALL"),
        "games": q("SELECT count(*) FROM games")[0][0],
    }


def main(out, lo=0, hi=19):
    os.makedirs(out, exist_ok=True)
    con = duckdb.connect()
    con.execute("SET threads=2; SET memory_limit='2500MB'")
    con.execute(f"SET temp_directory='{os.path.abspath(out)}/tmp'")
    for chunk in range(int(lo), int(hi) + 1):
        path = f"{out}/c{chunk:02d}.pkl"
        if os.path.exists(path):
            continue
        t = time.time()
        res = chunk_run(con, chunk)
        with open(path + ".part", "wb") as fh:
            pickle.dump(res, fh)
        os.replace(path + ".part", path)
        print(f"chunk {chunk} done in {time.time() - t:.0f}s", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
