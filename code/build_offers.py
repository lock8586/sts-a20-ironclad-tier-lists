"""One row per item OFFERED (card rewards, boss relics, relic drops, shops), plus saved totals, so tier lists are
counting over a small table instead of re-reading 100M+ reward screens.

Parts are independent, so any machine can build any range; then `merge` once.

    build_offers.py build --index DIR --out DIR --parts 0 500 [--workers 4 --threads 2 --memory 1GB]
    build_offers.py pool  (same arguments as build, after it)   # relic lists: what was still possible to offer
    build_offers.py copies (same arguments)          # for the how-many-copies lists
    build_offers.py merge --out DIR                  # -> DIR/offers.duckdb (totals + a view `offers` over DIR/offers/)
    build_offers.py tiers --out DIR --source reward --kind card [--act 2]

offers        gid, source (reward|boss|drop|shop), kind (card|relic|potion), item (upgrade stripped), upgraded, taken,
              floor, act, room, n_offered, hp, max_hp, gold, deck_size (before the offer), win (Heart killed)
screen_totals per source, kind, act, floor, room, stratum columns, half (gid % 2): screens, wins
offer_totals  the same plus item: offers, wins, takes, wins_taken
Offers are the game's RNG, so 'offered it' vs 'offered something else' within a stratum is a randomised comparison
(../METHOD.md).
"""
from __future__ import annotations

import argparse
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import duckdb

KEYS = "source, kind, act, floor, room, n_band, hp_band, deck_band, gold_band, half"
BASE = r"regexp_replace({}, '\+[0-9]*$', '')"

# every offer screen as (sid, source, kind, gid, floor, act, room, n_offered, state...) and its items (sid, raw, taken)
SCREENS = [
    """CREATE TEMP TABLE r AS SELECT row_number() OVER () AS k, * FROM read_parquet('{d}/card_rewards/{p}.parquet')""",
    """CREATE TEMP TABLE b AS SELECT row_number() OVER () AS k, * FROM read_parquet('{d}/boss_relics/{p}.parquet')""",
    """CREATE TEMP TABLE dr AS SELECT row_number() OVER () AS k, * FROM read_parquet('{d}/relic_rewards/{p}.parquet')""",
    """CREATE TEMP TABLE sh AS SELECT dense_rank() OVER (ORDER BY gid, floor, item_type) AS k, *
       FROM read_parquet('{d}/shop_items/{p}.parquet') WHERE item_type IN ('card', 'relic', 'potion')""",
    """CREATE TEMP TABLE st AS SELECT gid, floor, any_value(hp) AS hp, any_value(max_hp) AS max_hp,
       any_value(gold) AS gold, any_value(deck_size) AS deck_size FROM read_parquet('{d}/floors/{p}.parquet') GROUP BY gid, floor""",
    """CREATE TEMP TABLE sc AS
       SELECT 'reward' AS source, k, 'card' AS kind, gid, floor, act, room, len(offered) AS n_offered, hp, max_hp, gold, deck_size FROM r
       UNION ALL
       SELECT 'boss', b.k, 'relic', b.gid, b.floor, b.act, 'BOSS', len(b.offered), s.hp, s.max_hp, s.gold, s.deck_size
         FROM b LEFT JOIN st s ON s.gid = b.gid AND s.floor = b.floor - 1
       UNION ALL
       SELECT 'drop', d.k, 'relic', d.gid, d.floor, d.act, d.room, 1, s.hp, s.max_hp, s.gold, s.deck_size
         FROM dr d LEFT JOIN st s ON s.gid = d.gid AND s.floor = d.floor - 1
       UNION ALL
       SELECT 'shop', h.k, h.item_type, h.gid, h.floor, h.act, 'SHOP', NULL, s.hp, s.max_hp, h.gold, s.deck_size
         FROM (SELECT k, item_type, gid, floor, any_value(act) AS act, any_value(gold_on_entry) AS gold FROM sh GROUP BY ALL) h
         LEFT JOIN st s ON s.gid = h.gid AND s.floor = h.floor - 1""",
    """CREATE TEMP TABLE it AS
       SELECT source, k, raw, taken FROM (
         SELECT 'reward' AS source, k, raw, {base_raw} = {base_choice} AS taken FROM (SELECT k, choice, unnest(offered) AS raw FROM r)
         UNION ALL SELECT 'boss', k, raw, raw = choice FROM (SELECT k, choice, unnest(offered) AS raw FROM b)
         UNION ALL SELECT 'drop', k, relic, taken FROM dr
         UNION ALL SELECT 'shop', k, item, bought FROM sh)""",
    """CREATE TEMP TABLE o AS
       SELECT sc.*, i.item, i.upgraded, i.taken, g.heart_killed AS win
       FROM (SELECT source, k, {base_raw} AS item, bool_or(raw <> {base_raw}) AS upgraded, bool_or(taken) AS taken
             FROM it GROUP BY ALL) i
       JOIN sc USING (source, k) JOIN read_parquet('{d}/games/{p}.parquet') g USING (gid)""",
]

# the stratum a comparison is made in (NULL where a source does not stratify on it)
BANDS = """CASE WHEN source = 'reward' THEN n_offered END AS n_band,
    CASE WHEN source = 'reward' THEN least(floor(hp * 4.0 / nullif(max_hp, 0)), 3)::INT END AS hp_band,
    CASE WHEN source = 'reward' THEN least(deck_size // 5, 8) END AS deck_band,
    CASE WHEN source = 'shop' THEN least(gold // 75, 8) END AS gold_band, (gid % 2)::INT AS half"""


def build_part(job: tuple) -> int:
    index, out, part, threads, memory = job
    name = f"p{part:02d}"
    done = Path(out) / "totals" / f"screen-{name}.parquet"
    if done.exists():
        return part
    con = duckdb.connect()
    con.execute(f"SET threads TO {threads}")
    con.execute(f"SET memory_limit = '{memory}'")
    for sql in SCREENS:
        con.execute(sql.format(d=index, p=name, base_raw=BASE.format("raw"), base_choice=BASE.format("choice")))
    con.execute(f"""COPY (SELECT gid, source, kind, item, upgraded, taken, floor, act, room, n_offered, hp, max_hp, gold,
        deck_size, win FROM o ORDER BY source, kind, item) TO '{out}/offers/{name}.parquet' (FORMAT parquet, COMPRESSION zstd)""")
    con.execute(f"""COPY (SELECT {KEYS}, item, count(*) AS offers, count(*) FILTER (win) AS wins,
        count(*) FILTER (taken) AS takes, count(*) FILTER (taken AND win) AS wins_taken
        FROM (SELECT *, {BANDS} FROM o) GROUP BY ALL) TO '{out}/totals/offer-{name}.parquet' (FORMAT parquet)""")
    # (screens last: its file marks the part as done)
    con.execute(f"""COPY (SELECT {KEYS}, count(*) AS screens, count(*) FILTER (win) AS wins
        FROM (SELECT *, {BANDS} FROM (SELECT sc.*, g.heart_killed AS win
              FROM sc JOIN read_parquet('{index}/games/{name}.parquet') g USING (gid)))
        GROUP BY ALL) TO '{done}.tmp' (FORMAT parquet)""")
    os.replace(f"{done}.tmp", done)
    return part


# Relics never repeat: a run that has already seen X (dropped, on a shelf, on a boss screen or held) cannot be offered it
# again. Comparing with ALL screens therefore credits X with "did not already get X". So relic lists compare only screens
# where X was still possible: all screens minus the `relic_gone` ones, within the same count of relics seen so far.
def pool_part(job: tuple) -> int:
    index, out, part, threads, memory = job
    name = f"p{part:02d}"
    done = Path(out) / "totals" / f"tscreen-{name}.parquet"
    if done.exists():
        return part
    con = duckdb.connect()
    con.execute(f"SET threads TO {threads}")
    con.execute(f"SET memory_limit = '{memory}'")
    con.execute(f"""CREATE TEMP TABLE o AS SELECT row_number() OVER () AS oid, *, {BANDS}
        FROM read_parquet('{out}/offers/{name}.parquet') WHERE kind = 'relic'""")
    con.execute(f"""CREATE TEMP TABLE seen AS SELECT gid, item, min(floor) AS floor FROM (
        SELECT gid, item, floor FROM o UNION ALL SELECT gid, relic, first_floor FROM read_parquet('{index}/relics/{name}.parquet'))
        GROUP BY gid, item""")
    # a relic's rarity pool, from the data: boss screens; never dropped but sold = shop tier; else by shop price.
    # (four drop relics are never sold in shops, so their rarity is written here)
    con.execute(f"""CREATE TEMP TABLE price AS SELECT item, median(price) AS p
        FROM read_parquet('{index}/shop_items/{name}.parquet') WHERE item_type = 'relic' GROUP BY item""")
    con.execute("""CREATE TEMP TABLE tier AS SELECT i.item, CASE
          WHEN i.item IN ('Smiling Mask', 'Maw Bank') THEN 'common' WHEN i.item = 'The Courier' THEN 'uncommon'
          WHEN i.item = 'Old Coin' THEN 'rare' WHEN i.boss THEN 'boss' WHEN price.p IS NULL THEN 'other'
          WHEN NOT i.dropped THEN 'shop' WHEN price.p < 200 THEN 'common' WHEN price.p < 275 THEN 'uncommon'
          ELSE 'rare' END AS tier
        FROM (SELECT item, bool_or(source = 'boss') AS boss, bool_or(source = 'drop') AS dropped FROM o GROUP BY item) i
        LEFT JOIN price USING (item)""")
    # one row per relic screen (a drop is one row; a boss screen / shop shelf is one per game and floor)
    con.execute("""CREATE TEMP TABLE sc0 AS SELECT row_number() OVER () AS sid, * FROM (
        SELECT oid, source, kind, gid, floor, act, room, n_band, hp_band, deck_band, gold_band, half, win FROM o WHERE source = 'drop'
        UNION ALL
        SELECT DISTINCT NULL, source, kind, gid, floor, act, room, n_band, hp_band, deck_band, gold_band, half, win FROM o WHERE source <> 'drop')""")
    con.execute("CREATE TEMP TABLE ts AS SELECT gid, item, floor, tier FROM seen JOIN tier USING (item)")
    con.execute("""CREATE TEMP TABLE sc AS SELECT sc0.*, t.tier, least(count(s.item), 40)::INT AS seen_band
        FROM sc0 CROSS JOIN (SELECT DISTINCT tier FROM tier) t
        LEFT JOIN ts s ON s.gid = sc0.gid AND s.tier = t.tier AND s.floor < sc0.floor GROUP BY ALL""")
    keys = KEYS + ", tier, seen_band"
    con.execute(f"""COPY (SELECT {", ".join("sc." + k for k in keys.split(", "))}, s.item, count(*) AS screens,
          count(*) FILTER (sc.win) AS wins
        FROM sc JOIN ts s ON s.gid = sc.gid AND s.tier = sc.tier AND s.floor < sc.floor GROUP BY ALL)
        TO '{out}/totals/tgone-{name}.parquet' (FORMAT parquet)""")
    con.execute(f"""COPY (SELECT {", ".join("sc." + k for k in keys.split(", "))}, o.item, count(*) AS offers,
          count(*) FILTER (sc.win) AS wins, count(*) FILTER (o.taken) AS takes,
          count(*) FILTER (s.floor < sc.floor) AS repeats
        FROM o JOIN tier USING (item) JOIN sc ON sc.tier = tier.tier AND sc.source = o.source AND sc.gid = o.gid AND sc.floor = o.floor
          AND (o.source <> 'drop' OR sc.oid = o.oid)
        LEFT JOIN seen s ON s.gid = o.gid AND s.item = o.item GROUP BY ALL)
        TO '{out}/totals/toffer-{name}.parquet' (FORMAT parquet)""")
    con.execute(f"""COPY (SELECT {keys}, count(*) AS screens, count(*) FILTER (win) AS wins FROM sc GROUP BY ALL)
        TO '{done}.tmp' (FORMAT parquet)""")
    os.replace(f"{done}.tmp", done)
    return part


# "How many copies?": among runs already holding k copies of X (0, 1, 2+), being offered X vs not. The offer is random, so
# both sides start with the same k. copy_held = reward screens reached with k >= 1 copies (k = 0 is all screens minus these).
def copies_part(job: tuple) -> int:
    index, out, part, threads, memory = job
    name = f"p{part:02d}"
    done = Path(out) / "totals" / f"choffer-{name}.parquet"
    if done.exists():
        return part
    con = duckdb.connect()
    con.execute(f"SET threads TO {threads}")
    con.execute(f"SET memory_limit = '{memory}'")
    con.execute(f"""CREATE TEMP TABLE sc AS SELECT *, {BANDS} FROM (
        SELECT row_number() OVER () AS sid, 'reward' AS source, 'card' AS kind, r.gid, r.floor, r.act, r.room,
               len(r.offered) AS n_offered, r.hp, r.max_hp, r.gold, r.deck_size, r.choice, r.offered, g.heart_killed AS win
        FROM read_parquet('{index}/card_rewards/{name}.parquet') r
        JOIN (SELECT gid, heart_killed FROM read_parquet('{index}/games/{name}.parquet')) g USING (gid)
        WHERE r.room IN ('MONSTER', 'ELITE', 'BOSS'))""")
    con.execute(f"""CREATE TEMP TABLE dc AS SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta
        FROM read_parquet('{index}/deck_changes/{name}.parquet') GROUP BY ALL""")
    # (a floor's own reward lands on the next floor, so copies gained up to and including this floor are held)
    con.execute("""CREATE TEMP TABLE held AS SELECT sc.sid, d.item, least(sum(d.delta), 2)::INT AS k
        FROM sc JOIN dc d ON d.gid = sc.gid AND d.floor <= sc.floor GROUP BY sc.sid, d.item HAVING sum(d.delta) > 0""")
    keys = ", ".join("sc." + k for k in KEYS.split(", "))
    con.execute(f"""COPY (SELECT {keys}, h.item, h.k, count(*) AS screens, count(*) FILTER (sc.win) AS wins
        FROM held h JOIN sc USING (sid) GROUP BY ALL) TO '{out}/totals/cheld-{name}.parquet' (FORMAT parquet)""")
    con.execute(f"""CREATE TEMP TABLE of AS SELECT sid, {BASE.format("raw")} AS item,
          bool_or({BASE.format("raw")} = {BASE.format("choice")}) AS taken
        FROM (SELECT sid, choice, unnest(offered) AS raw FROM sc) GROUP BY ALL""")
    con.execute(f"""COPY (SELECT {keys}, o.item, coalesce(h.k, 0) AS k, count(*) AS offers, count(*) FILTER (sc.win) AS wins,
          count(*) FILTER (o.taken) AS takes
        FROM of o JOIN sc USING (sid) LEFT JOIN held h ON h.sid = o.sid AND h.item = o.item GROUP BY ALL)
        TO '{done}.tmp' (FORMAT parquet)""")
    os.replace(f"{done}.tmp", done)
    return part


COPIES = """
WITH s AS (SELECT * EXCLUDE (half, screens, wins), sum(screens) AS n, sum(wins) AS y FROM screen_totals WHERE {w} GROUP BY ALL),
     h AS (SELECT * EXCLUDE (half, screens, wins), sum(screens) AS n, sum(wins) AS y FROM copy_held WHERE {w} GROUP BY ALL),
     o AS (SELECT * EXCLUDE (half, offers, wins, takes), sum(offers) AS n1, sum(wins) AS y1, sum(takes) AS takes
           FROM copy_offers WHERE {w} GROUP BY ALL),
     h_all AS (SELECT * EXCLUDE (k, n, y), sum(n) AS n, sum(y) AS y FROM h GROUP BY ALL),
     j AS (SELECT o.item, o.k, o.n1, o.y1, o.takes,
             CASE WHEN o.k = 0 THEN s.n - coalesce(a.n, 0) ELSE h.n END - o.n1 AS n0,
             CASE WHEN o.k = 0 THEN s.y - coalesce(a.y, 0) ELSE h.y END - o.y1 AS y0
           FROM o JOIN s ON {on_s}
           LEFT JOIN h ON {on_h} AND h.item = o.item AND h.k = o.k
           LEFT JOIN h_all a ON {on_a} AND a.item = o.item)
SELECT item, k, 100 * sum(n1 * n0 / (n1 + n0) * (y1 / n1 - y0 / n0)) / sum(n1 * n0 / (n1 + n0)) AS extra,
       sqrt(sum(pow(n1 * n0 / (n1 + n0), 2) * (y0 + y1) / (n0 + n1) * (1 - (y0 + y1) / (n0 + n1)) * (1 / n1 + 1 / n0)))
         / sum(n1 * n0 / (n1 + n0)) * 100 AS se,
       sum(takes) / sum(n1) AS take_rate, sum(n1)::BIGINT AS offered
FROM j WHERE n0 > 0 GROUP BY item, k HAVING sum(n1) >= {least} ORDER BY item, k
"""


def copies_sql(act: int = 0, least: int = 3000) -> str:
    w = "source = 'reward' AND kind = 'card' AND room IN ('MONSTER', 'ELITE', 'BOSS')" + (f" AND act = {act}" if act else "")
    cols = ("act", "floor", "room", "n_band", "hp_band", "deck_band")
    on = lambda t: " AND ".join(f"{t}.{c} IS NOT DISTINCT FROM o.{c}" for c in cols)
    return COPIES.format(w=w, least=least, on_s=on("s"), on_h=on("h"), on_a=on("a"))


def build(a) -> None:
    for sub in ("offers", "totals"):
        (Path(a.out) / sub).mkdir(parents=True, exist_ok=True)
    jobs = [(a.index, a.out, p, a.threads, a.memory) for p in range(*a.parts)]
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, p in enumerate(pool.map({'pool': pool_part, 'copies': copies_part}.get(a.cmd, build_part), jobs), 1):
            if i % 10 == 0 or i == len(jobs):
                print(f"{i}/{len(jobs)} parts ({time.time() - t0:.0f} s)", flush=True)


def merge(a) -> None:
    out = Path(a.out).resolve()
    db = out / "offers.duckdb"
    tmp = out / "offers.duckdb.new"
    tmp.unlink(missing_ok=True)
    con = duckdb.connect(str(tmp))
    con.execute(f"SET threads TO {a.threads}")
    con.execute(f"SET memory_limit = '{a.memory}'")
    t = out / "totals"
    n = len(list(t.glob("screen-*.parquet")))
    con.execute(f"""CREATE TABLE screen_totals AS SELECT {KEYS}, sum(screens)::BIGINT AS screens, sum(wins)::BIGINT AS wins
        FROM read_parquet('{t}/screen-*.parquet') GROUP BY ALL ORDER BY source, kind, act, floor""")
    con.execute(f"""CREATE TABLE offer_totals AS SELECT {KEYS}, item, sum(offers)::BIGINT AS offers, sum(wins)::BIGINT AS wins,
        sum(takes)::BIGINT AS takes, sum(wins_taken)::BIGINT AS wins_taken
        FROM read_parquet('{t}/offer-*.parquet') GROUP BY ALL ORDER BY source, kind, item, act, floor""")
    for tab, prefix, cols in (("relic_screens", "tscreen", ""), ("relic_gone", "tgone", "item, "), ("relic_offers", "toffer", "item, ")):
        if not list(t.glob(prefix + "-*.parquet")):
            continue
        extra = ", sum(takes)::BIGINT AS takes, sum(repeats)::BIGINT AS repeats" if prefix == "toffer" else ""
        n_col = "offers" if prefix == "toffer" else "screens"
        con.execute(f"""CREATE TABLE {tab} AS SELECT {KEYS}, tier, seen_band, {cols}sum({n_col})::BIGINT AS {n_col},
            sum(wins)::BIGINT AS wins{extra} FROM read_parquet('{t}/{prefix}-*.parquet') GROUP BY ALL ORDER BY source, act, floor""")
    for tab, prefix, val in (("copy_held", "cheld", "sum(screens)::BIGINT AS screens"),
                             ("copy_offers", "choffer", "sum(offers)::BIGINT AS offers, sum(takes)::BIGINT AS takes")):
        if list(t.glob(prefix + "-*.parquet")):
            con.execute(f"""CREATE TABLE {tab} AS SELECT {KEYS}, item, k, {val}, sum(wins)::BIGINT AS wins
                FROM read_parquet('{t}/{prefix}-*.parquet') GROUP BY ALL""")
    con.execute(f"CREATE VIEW offers AS SELECT * FROM read_parquet('{out}/offers/*.parquet')")
    for tab in ("screen_totals", "offer_totals"):
        print(tab, f"{con.execute(f'SELECT count(*) FROM {tab}').fetchone()[0]:,} rows")
    con.close()
    os.replace(tmp, db)
    print(f"{db}: {db.stat().st_size / 1e6:.0f} MB from {n} parts")


TIERS = """
WITH s AS (SELECT * EXCLUDE (half, screens, wins), sum(screens) AS screens, sum(wins) AS swins
           FROM screen_totals WHERE {w} GROUP BY ALL),
     o AS (SELECT * EXCLUDE (half, offers, wins, takes, wins_taken), sum(offers) AS offers, sum(wins) AS wins, sum(takes) AS takes
           FROM offer_totals WHERE {w} GROUP BY ALL),
     j AS (SELECT o.item, o.offers AS n1, o.wins AS y1, s.screens - o.offers AS n0, s.swins - o.wins AS y0, o.takes
           FROM o JOIN s ON s.source = o.source AND s.kind = o.kind AND s.act = o.act AND s.floor = o.floor
             AND s.room IS NOT DISTINCT FROM o.room AND s.n_band IS NOT DISTINCT FROM o.n_band
             AND s.hp_band IS NOT DISTINCT FROM o.hp_band AND s.deck_band IS NOT DISTINCT FROM o.deck_band
             AND s.gold_band IS NOT DISTINCT FROM o.gold_band)
SELECT item, round(100 * sum(n1 * n0 / (n1 + n0) * (y1 / n1 - y0 / n0)) / sum(n1 * n0 / (n1 + n0)), 3) AS extra_wins_per_100,
       round(sum(takes) / sum(n1), 3) AS take_rate, sum(n1)::BIGINT AS offered,
       sqrt(sum(pow(n1 * n0 / (n1 + n0), 2) * (y0 + y1) / (n0 + n1) * (1 - (y0 + y1) / (n0 + n1)) * (1 / n1 + 1 / n0)))
         / sum(n1 * n0 / (n1 + n0)) * 100 AS se
FROM j WHERE n0 > 0 GROUP BY item HAVING sum(n1) >= {least} ORDER BY 2 DESC
"""


RELIC_TIERS = """
WITH k AS (SELECT * EXCLUDE (half, offers, wins, takes, repeats), sum(offers) AS n1, sum(wins) AS y1, sum(takes) AS takes
           FROM relic_offers WHERE {w} GROUP BY ALL),
     s AS (SELECT * EXCLUDE (half, screens, wins), sum(screens) AS n, sum(wins) AS y FROM relic_screens WHERE {w} GROUP BY ALL),
     g AS (SELECT * EXCLUDE (half, screens, wins), sum(screens) AS n, sum(wins) AS y FROM relic_gone WHERE {w} GROUP BY ALL),
     j AS (SELECT k.item, k.n1, k.y1, s.n - coalesce(g.n, 0) - k.n1 AS n0, s.y - coalesce(g.y, 0) - k.y1 AS y0, k.takes
           FROM k JOIN s ON {on_s} LEFT JOIN g ON {on_g} AND g.item = k.item)
SELECT item, round(100 * sum(n1 * n0 / (n1 + n0) * (y1 / n1 - y0 / n0)) / sum(n1 * n0 / (n1 + n0)), 3) AS extra_wins_per_100,
       round(sum(takes) / sum(n1), 3) AS take_rate, sum(n1)::BIGINT AS offered,
       sqrt(sum(pow(n1 * n0 / (n1 + n0), 2) * (y0 + y1) / (n0 + n1) * (1 - (y0 + y1) / (n0 + n1)) * (1 / n1 + 1 / n0)))
         / sum(n1 * n0 / (n1 + n0)) * 100 AS se
FROM j WHERE n0 > 0 GROUP BY item HAVING sum(n1) >= {least} ORDER BY 2 DESC
"""


def tiers_sql(source: str, kind: str, act: int = 0, least: int = 3000) -> str:
    w = f"source = '{source}' AND kind = '{kind}'"
    if source == "reward":
        w += " AND room IN ('MONSTER', 'ELITE', 'BOSS')"  # (shop / event card screens are not random draws of the same kind)
    if act:
        w += f" AND act = {act}"
    if kind == "relic":
        cols = ("source", "kind", "act", "floor", "room", "n_band", "hp_band", "deck_band", "gold_band", "tier", "seen_band")
        on = lambda t: " AND ".join(f"{t}.{c} IS NOT DISTINCT FROM k.{c}" for c in cols)
        return RELIC_TIERS.format(w=w, least=least, on_s=on("s"), on_g=on("g"))
    return TIERS.format(w=w, least=least)


def tiers(a) -> None:
    con = duckdb.connect(str(Path(a.out) / "offers.duckdb"), read_only=True)
    t0 = time.time()
    rows = con.execute(tiers_sql(a.source, a.kind, a.act)).fetchall()
    ms = 1000 * (time.time() - t0)
    for r in rows:
        print(f"{r[0]:28} {r[1]:+7.2f}  taken {100 * r[2]:3.0f}%  offered {r[3]:,}")
    print(f"({len(rows)} items in {ms:.0f} ms)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cmd", choices=["build", "pool", "copies", "merge", "tiers"])
    ap.add_argument("--index")
    ap.add_argument("--out", required=True)
    ap.add_argument("--parts", nargs=2, type=int, default=[0, 500])
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--memory", default="1GB")
    ap.add_argument("--source", default="reward", choices=["reward", "boss", "drop", "shop"])
    ap.add_argument("--kind", default="card", choices=["card", "relic", "potion"])
    ap.add_argument("--act", type=int, default=0)
    a = ap.parse_args()
    {"build": build, "pool": build, "copies": build, "merge": merge, "tiers": tiers}[a.cmd](a)
