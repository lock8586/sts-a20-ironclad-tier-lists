"""STS-65: the sums the event guides are built from (needs duckdb + numpy, about 1 GB per worker).

Which event a ? room turns into is the game's RNG, so "drew event X" against "drew another event while X was still
possible" is close to an experiment. "Still possible": X's acts and conditions hold (RULES) and the run has not had it
(shrines: not this act). Which BUTTON was pressed is the AI's choice, so option sums are only ever matched, not random.

    got / elig   per (event X, stratum, half): visits / Heart wins / state and change sums, for the visits that drew X, and for every
                 visit where X was possible (the comparison group is elig - got)
    bgot / belig the same, for the act boss fought after the visit: HP lost and deaths
    held         per (X, stratum): the same two groups split by every card or relic the run held on arrival
    options      per (event, screen = the buttons that could be pressed, button pressed, state band, half): screens, wins,
                 state changes, and the fight on that floor if the button started one
    sub / subn   what a visit happened to give (SUB): visits and wins per item, and for every visit that gave anything
got / elig are also split by the act's boss, which the map shows from the start of the act.

    python event_extract.py --events index_events --index index --db offers/offers.duckdb --out work --parts 0 500
Each group of 20 parts writes work/eNNN.pkl; event_guides.py adds them up. Finished chunks are skipped on a rerun.
"""
from __future__ import annotations

import argparse
import os
import pickle
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

BASE = r"regexp_replace({}, '\+[0-9]*$', '')"
CHUNK = 20
NOT_EVENTS = ("Neow", "Spire Heart")
SHRINES = ("Match and Keep!", "Golden Shrine", "Transmogrifier", "Purifier", "Upgrade Shrine", "Wheel of Change")

# event -> (acts, extra condition on a visit v, in words). v: floor_in_act, gold, hp, max_hp, n_relics, has_idol
ACT1 = ("Big Fish", "The Cleric", "Dead Adventurer", "Golden Idol", "Wing Statue", "World of Goop", "The Ssssserpent",
        "Living Wall", "Mushrooms", "Scrap Ooze", "Shining Light")
ACT2 = ("Pleading Vagrant", "Ancient Writing", "Old Beggar", "The Colosseum", "Cursed Tome", "Augmenter",
        "Forgotten Altar", "Council of Ghosts", "Masked Bandits", "The Nest", "The Library", "The Mausoleum", "Vampires(?)")
ACT3 = ("Falling", "Mind Bloom", "The Moai Head", "Mysterious Sphere", "Sensory Stone", "Tomb of Lord Red Mask",
        "Winding Halls")
ANY = SHRINES + ("Bonfire Spirits", "Lab", "Ominous Forge", "We Meet Again!", "The Divine Fountain", "The Woman in Blue")
RULES: dict[str, tuple] = {
    **{e: ((1,), "TRUE", "") for e in ACT1}, **{e: ((2,), "TRUE", "") for e in ACT2},
    **{e: ((3,), "TRUE", "") for e in ACT3}, **{e: ((1, 2, 3), "TRUE", "") for e in ANY},
    "Dead Adventurer": ((1,), "floor_in_act >= 7", "floor 7 or later"),
    "Mushrooms": ((1,), "floor_in_act >= 7", "floor 7 or later"),
    "The Cleric": ((1,), "gold >= 35", "35+ gold"),
    "Old Beggar": ((2,), "gold >= 75", "75+ gold"),
    "The Colosseum": ((2,), "floor_in_act >= 10", "the second half of the act"),
    "The Moai Head": ((3,), "has_idol OR hp * 2 <= max_hp", "holding the Golden Idol or at half HP or less"),
    "The Woman in Blue": ((1, 2, 3), "gold >= 50", "50+ gold"),
    "Designer In-Spire": ((2, 3), "gold >= 75", "75+ gold"),
    "Duplicator": ((2, 3), "TRUE", ""),
    "Face Trader": ((1, 2), "TRUE", ""),
    "Knowing Skull": ((2,), "hp > 12", "more than 12 HP"),
    "N'loth": ((2,), "n_relics >= 2", "2+ relics"),
    "The Joust": ((2,), "gold >= 50", "50+ gold"),
    "Secret Portal": ((3,), "TRUE", ""),
    # (the game also asks for a removable curse; that is checked from the deck below)
    "The Divine Fountain": ((1, 2, 3), "has_curse", "a removable curse in the deck"),
}
# event -> (what to rank, button that has to be pressed or None). The item is the game's draw, not the AI's choice.
SUB: dict[str, tuple] = {
    "Living Wall": ("cards_in", "Change"), "Transmogrifier": ("cards_in", "Pray"), "Augmenter": ("cards_in", "Become Test Subject"),
    "Shining Light": ("cards_in", "Enter"), "Match and Keep!": ("cards_in", None), "Falling": ("cards_out", None),
    "Big Fish": ("relics_in", "Box"), "Scrap Ooze": ("relics_in", None), "Dead Adventurer": ("relics_in", None),
    "The Mausoleum": ("relics_in", "Open Coffin"), "Pleading Vagrant": ("relics_in", None), "We Meet Again!": ("relics_in", None),
    "Mysterious Sphere": ("relics_in", "Open Sphere"), "Mind Bloom": ("relics_in", "I am War"), "Face Trader": ("relics_in", "Trade"),
    "Cursed Tome": ("relics_in", "Take"), "Wheel of Change": ("prize", None),
}
EVENTS = sorted(RULES)
STRATA = "act, floor, hp_band, gold_band, seen_act, seen_special, half"


def vocab(db: str, index: str) -> dict:
    """The cards and relics the synergy splits look at (relic_extract.py's lists)."""
    from relic_extract import vocab as relic_vocab

    v = relic_vocab(db, index)
    return dict(cards=v["cards"], relics=v["relics"])


def chunk(job: tuple) -> int:
    events, index, out, c, parts, V = job
    done = Path(out) / f"e{c:03d}.pkl"
    if done.exists():
        return c
    tot: dict = {k: {} for k in ("got", "elig", "bgot", "belig", "options", "held", "sub", "subn", "bvisit")}
    for p in parts:
        part(events, index, p, V, tot)
    with open(f"{done}.tmp", "wb") as fh:
        pickle.dump(dict(V, events=EVENTS, chunk=c, **tot), fh, protocol=4)
    os.replace(f"{done}.tmp", done)
    return c


def tally(d: dict, found: list, keys: int) -> None:
    for r in found:
        k = r[:keys]
        v = [x or 0 for x in r[keys:]]
        d[k] = [a + b for a, b in zip(d[k], v)] if k in d else v


def part(events: str, index: str, p: int, V: dict, tot: dict) -> None:
    import duckdb  # (only here, so that event_guides.py can read RULES without it)

    con = duckdb.connect()
    con.execute("SET threads TO 1")
    con.execute("SET memory_limit = '900MB'")
    name = f"p{p:02d}"
    con.execute(f"CREATE VIEW screens AS SELECT * FROM read_parquet('{events}/event_screens/{name}.parquet')")
    for t in ("games", "relics", "fights", "deck_changes"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/{name}.parquet')")
    quoted = lambda names: ",".join("'" + n.replace("'", "''") + "'" for n in names)
    con.execute(f"CREATE VIEW visits AS SELECT * FROM read_parquet('{events}/event_visits/{name}.parquet')")
    skip = quoted(NOT_EVENTS)
    specials = quoted(e for e in ANY + ("Designer In-Spire", "Duplicator", "Face Trader", "Knowing Skull",
                                                  "N'loth", "The Joust", "Secret Portal") if e not in SHRINES)

    # ---- one row per ? room that turned into an event ----
    con.execute(f"""CREATE TEMP TABLE v0 AS SELECT row_number() OVER (ORDER BY gid, floor) - 1 AS vid, gid, floor, act,
        event, floor - (act - 1) * 17 AS floor_in_act, hp, max_hp, gold, deck_size
        FROM (SELECT * FROM screens WHERE event NOT IN ({skip}) QUALIFY row_number() OVER (PARTITION BY gid, floor ORDER BY seq) = 1)""")
    con.execute("""CREATE TEMP TABLE curses AS SELECT v.vid FROM v0 v JOIN deck_changes d ON d.gid = v.gid AND d.floor <= v.floor
        WHERE regexp_replace(d.card, '\\+[0-9]*$', '') IN ('Regret','Injury','Pain','Parasite','Shame','Doubt','Writhe',
        'Decay','Normality','Clumsy') GROUP BY v.vid, d.card HAVING sum(d.delta) > 0""")
    con.execute(f"""CREATE TEMP TABLE v AS SELECT v0.*, g.heart_killed::INT AS win, v0.gid % 2 AS half,
        CASE WHEN v0.hp * 100 < v0.max_hp * 35 THEN 0 WHEN v0.hp * 100 < v0.max_hp * 60 THEN 1 WHEN v0.hp * 100 < v0.max_hp * 85 THEN 2 ELSE 3 END AS hp_band,
        CASE WHEN v0.gold < 35 THEN 0 WHEN v0.gold < 50 THEN 1 WHEN v0.gold < 75 THEN 2 WHEN v0.gold < 150 THEN 3 WHEN v0.gold < 300 THEN 4 ELSE 5 END AS gold_band,
        (SELECT count(*) FROM relics r WHERE r.gid = v0.gid AND r.first_floor <= v0.floor) AS n_relics,
        EXISTS (SELECT 1 FROM relics r WHERE r.gid = v0.gid AND r.first_floor <= v0.floor AND r.relic = 'Golden Idol') AS has_idol,
        v0.vid IN (SELECT vid FROM curses) AS has_curse,
        least((SELECT count(*) FROM v0 e WHERE e.gid = v0.gid AND e.act = v0.act AND e.floor < v0.floor AND e.event NOT IN ({specials})), 3) AS seen_act,
        least((SELECT count(*) FROM v0 e WHERE e.gid = v0.gid AND e.floor < v0.floor AND e.event IN ({specials})), 2) AS seen_special
        FROM v0 JOIN games g USING (gid)""")
    con.execute("ALTER TABLE v ADD COLUMN boss VARCHAR")
    con.execute("UPDATE v SET boss = s.boss FROM visits s WHERE s.gid = v.gid AND s.floor = v.floor")
    con.execute("CREATE TEMP TABLE ev (x INTEGER, event VARCHAR, shrine BOOLEAN)")
    con.executemany("INSERT INTO ev VALUES (?, ?, ?)", [(i, e, e in SHRINES) for i, e in enumerate(EVENTS)])
    cond = " OR ".join(f"""(ev.x = {i} AND v.act IN ({','.join(map(str, RULES[e][0]))}) AND ({RULES[e][1]}))"""
                       for i, e in enumerate(EVENTS))
    # seen before: shrines come back each act, everything else once per run
    con.execute(f"""CREATE TEMP TABLE el AS SELECT v.vid, ev.x, v.event = ev.event AS got FROM v JOIN ev ON ({cond})
        WHERE v.event = ev.event OR NOT EXISTS (SELECT 1 FROM v0 s WHERE s.gid = v.gid AND s.floor < v.floor
            AND s.event = ev.event AND (NOT ev.shrine OR s.act = v.act))""")

    # net change over the whole visit: arrival -> the decision after the event's last button
    con.execute(f"""CREATE TEMP TABLE chg AS SELECT gid, floor, arg_max(hp2, seq) AS hp2, arg_max(max_hp2, seq) AS max_hp2,
        arg_max(gold2, seq) AS gold2, arg_max(deck_size2, seq) AS deck_size2 FROM screens WHERE event NOT IN ({skip})
        GROUP BY gid, floor""")
    con.execute("""CREATE TEMP TABLE vc AS SELECT v.*, c.hp2 - v.hp AS dhp, c.max_hp2 - v.max_hp AS dmax,
        c.gold2 - v.gold AS dgold, len(e.cards_in) - len(e.cards_out) AS ddeck
        FROM v JOIN chg c USING (gid, floor) JOIN visits e ON e.gid = v.gid AND e.floor = v.floor""")
    sums = """count(*), sum(v.win), sum(v.hp * 1.0 / v.max_hp), sum(v.gold), sum(v.deck_size), sum(v.n_relics),
        sum(v.dhp), sum(v.dmax), sum(v.dgold), sum(v.ddeck)"""
    keys = "el.x, v.act, v.floor, v.hp_band, v.gold_band, v.boss, v.seen_act, v.seen_special"
    tally(tot["elig"], con.execute(f"SELECT {keys}, {sums} FROM el JOIN vc v USING (vid) GROUP BY ALL").fetchall(), 8)
    tally(tot["got"], con.execute(f"SELECT {keys}, {sums} FROM el JOIN vc v USING (vid) WHERE got GROUP BY ALL").fetchall(), 8)

    # ---- the act boss fought afterwards ----
    con.execute("""CREATE TEMP TABLE b AS SELECT v.vid, f.encounter, f.damage, f.died::INT AS died FROM v
        JOIN fights f ON f.gid = v.gid AND f.act = v.act AND f.room = 'BOSS' AND f.floor > v.floor""")
    bkeys = "el.x, b.encounter, v.act, v.floor, v.hp_band"
    bsums = "count(*), sum(b.damage), sum(b.damage * b.damage), sum(b.died)"
    for tname, where in (("belig", ""), ("bgot", "WHERE got")):
        tally(tot[tname], con.execute(f"SELECT {bkeys}, {bsums} FROM el JOIN b USING (vid) JOIN v USING (vid) {where} GROUP BY ALL").fetchall(), 5)

    # ---- what was pressed: every screen with two or more buttons that could be pressed ----
    con.execute(f"""CREATE TEMP TABLE s AS SELECT *, list_sort(list_distinct(list_filter(
        list_transform(shown, lambda x: regexp_replace(x, '^button [0-9]+/[0-9]+ ', 'Trade ')), lambda x: NOT starts_with(x, 'Locked')))) AS screen,
        regexp_replace(choice, '^button [0-9]+/[0-9]+ ', 'Trade ') AS pressed FROM screens WHERE event NOT IN ({skip})""")
    # (N'loth's buttons are named after the relic asked for: one button, "Trade a relic")
    con.execute("""UPDATE s SET screen = ['Leave', 'Trade a relic'],
        pressed = CASE WHEN pressed = 'Leave' THEN 'Leave' ELSE 'Trade a relic' END
        WHERE event = 'N''loth' AND len(screen) > 1""")
    opt = con.execute("""SELECT s.event, array_to_string(s.screen, ' | '), s.pressed, s.act,
        CASE WHEN s.floor - (s.act - 1) * 17 >= 9 THEN 1 ELSE 0 END,
        CASE WHEN s.hp * 100 < s.max_hp * 35 THEN 0 WHEN s.hp * 100 < s.max_hp * 60 THEN 1 WHEN s.hp * 100 < s.max_hp * 85 THEN 2 ELSE 3 END,
        CASE WHEN s.gold < 75 THEN 0 WHEN s.gold < 200 THEN 1 ELSE 2 END,
        CASE WHEN s.deck_size < 20 THEN 0 WHEN s.deck_size < 28 THEN 1 ELSE 2 END, s.gid % 2,
        count(*), sum(g.heart_killed::INT), sum(s.hp2 - s.hp), sum(s.max_hp2 - s.max_hp), sum(s.gold2 - s.gold),
        sum(s.deck_size2 - s.deck_size), count(f.gid), sum(f.damage), sum(f.died::INT)
        FROM s JOIN games g USING (gid) LEFT JOIN fights f ON f.gid = s.gid AND f.floor = s.floor AND f.room = 'EVENT'
        WHERE len(s.screen) > 1 GROUP BY ALL""").fetchall()
    tally(tot["options"], opt, 9)
    # cards and relics, from arrival to the next floor (a card pick comes after the press, so the press alone misses it)
    tally(tot["bvisit"], con.execute("""SELECT p.event, p.pressed, count(*), sum(len(e.cards_in) - len(e.cards_out)),
        sum(len(e.relics_in)) FROM (SELECT DISTINCT gid, floor, event, pressed FROM s WHERE len(screen) > 1) p
        JOIN visits e ON e.gid = p.gid AND e.floor = p.floor WHERE e.cards_in IS NOT NULL GROUP BY ALL""").fetchall(), 2)

    # ---- what the visit happened to give: each item against the other items from the same event ----
    strata = "v.act, CASE WHEN v.floor_in_act >= 9 THEN 1 ELSE 0 END, v.hp_band, v.boss"
    for event, (column, button) in SUB.items():
        e = event.replace("'", "''")
        pressed = "" if button is None else (" AND EXISTS (SELECT 1 FROM screens s WHERE s.gid = v.gid AND s.floor = v.floor "
                                             "AND s.choice = '" + button.replace("'", "''") + "')")
        if column == "prize":
            rows = f"""SELECT v.vid, s.choice AS item FROM v JOIN screens s ON s.gid = v.gid AND s.floor = v.floor
                WHERE v.event = '{e}' AND starts_with(s.choice, 'Prize')"""
        else:
            rows = f"""SELECT DISTINCT vid, {BASE.format("raw")} AS item FROM (SELECT v.vid, unnest(e.{column}) AS raw
                FROM v JOIN visits e ON e.gid = v.gid AND e.floor = v.floor WHERE v.event = '{e}'{pressed})"""
        con.execute(f"CREATE OR REPLACE TEMP TABLE gave AS {rows}")
        tally(tot["sub"], con.execute(f"""SELECT '{e}', gave.item, {strata}, count(*), sum(v.win) FROM gave JOIN v USING (vid)
            GROUP BY ALL""").fetchall(), 6)
        tally(tot["subn"], con.execute(f"""SELECT '{e}', {strata}, count(*), sum(v.win) FROM v
            WHERE vid IN (SELECT vid FROM gave) GROUP BY ALL""").fetchall(), 5)

    # ---- synergies: the same two groups, split by what the run held ----
    cards, relics = V["cards"], V["relics"]
    NC, NY, NX = len(cards), len(cards) + len(relics), len(EVENTS)
    con.execute("CREATE TEMP TABLE y (y INTEGER, item VARCHAR, relic BOOLEAN)")
    con.executemany("INSERT INTO y VALUES (?, ?, ?)", [(i, n, False) for i, n in enumerate(cards)]
                    + [(NC + i, n, True) for i, n in enumerate(relics)])
    S = con.execute("SELECT act, win, seen_act, floor_in_act >= 9 AS late, half FROM v ORDER BY vid").fetchnumpy()
    n = len(S["win"])
    h = con.execute(f"""SELECT v.vid, y.y FROM v
        JOIN (SELECT gid, {BASE.format("card")} AS item, floor, sum(delta) AS delta FROM deck_changes GROUP BY ALL) d
          ON d.gid = v.gid AND d.floor <= v.floor
        JOIN y ON y.item = d.item AND NOT y.relic GROUP BY v.vid, y.y HAVING sum(d.delta) > 0
        UNION ALL SELECT v.vid, y.y FROM v JOIN relics r ON r.gid = v.gid AND r.first_floor <= v.floor
        JOIN y ON y.item = r.relic AND y.relic""").fetchnumpy()
    H = np.zeros((n, NY), dtype=np.float32)
    H[np.asarray(h["vid"], np.int64), np.asarray(h["y"], np.int64)] = 1
    e = con.execute("SELECT vid, x, got FROM el").fetchnumpy()
    P, O = np.zeros((n, NX), np.float32), np.zeros((n, NX), np.float32)
    vid, x, got = np.asarray(e["vid"], np.int64), np.asarray(e["x"], np.int64), np.asarray(e["got"], bool)
    P[vid, x] = 1
    O[vid[got], x[got]] = 1
    win = np.asarray(S["win"], np.float32)
    key = ((np.asarray(S["act"], np.int64) * 4 + np.asarray(S["seen_act"], np.int64)) * 2
           + np.asarray(S["late"], np.int64)) * 2 + np.asarray(S["half"], np.int64)
    for k in np.unique(key):
        at = np.nonzero(key == k)[0]
        Hs, Ps, Os, w = H[at], P[at], O[at], win[at][:, None]
        cell = [Ps.T @ Hs, (Ps * w).T @ Hs, Os.T @ Hs, (Os * w).T @ Hs,  # holding Y: possible n, wins, got n, wins
                Ps.sum(0), (Ps * w).sum(0), Os.sum(0), (Os * w).sum(0)]  # everyone
        if int(k) in tot["held"]:
            for a, b in zip(tot["held"][int(k)], cell):
                a += b
        else:
            tot["held"][int(k)] = [b.astype(np.float64) for b in cell]
    con.close()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--events", required=True, help="event_screens.py's output folder")
    ap.add_argument("--index", required=True)
    ap.add_argument("--db", required=True, help="offers.duckdb (for the card and relic lists)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--parts", type=int, nargs=2, default=(0, 500))
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    V = vocab(a.db, a.index)
    parts = [p for p in range(*a.parts) if Path(f"{a.events}/event_screens/p{p:02d}.parquet").exists()]
    groups: dict[int, list[int]] = {}
    for p in parts:
        groups.setdefault(p // CHUNK, []).append(p)
    jobs = [(a.events, a.index, a.out, c, ps, V) for c, ps in sorted(groups.items())]
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as pool:
        for i, c in enumerate(pool.map(chunk, jobs)):
            print(f"chunk {c} done ({i + 1}/{len(jobs)}, {time.time() - t0:.0f} s)", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
