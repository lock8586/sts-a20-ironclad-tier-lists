"""STS-147: the sums behind the Curses tier list and the curse guides, one pickle per part.

    python curse_extract.py --index index --out work/curses --parts 0 500 --workers 2

Needs duckdb + numpy (about 1.5 GB per worker). Heart kill = games.heart_killed. A "curse" is one of the 12 below;
Ascender's Bane is in every run and is left out. For each run and curse the first arrival floor is used. The state a run
had when the curse came is the floors row of the floor before (hp quarter, deck size band of 5, gold band of 100).
Tables written (each a dict of numpy columns, n = runs, w = Heart kills):

  ctrl    runs that never got any curse, by floor x hp x deck x gold (what a run looked like at that floor)
  tr      runs that got the curse at that floor, same cells, split by source / later removal / neutralising relic held
  neow    Neow's 'a curse' options: which curse came (random) by option taken
  event   event visits: with the curse against without, by event x act x hp x deck x gold; plus what else the event gave
  boss    act boss fights: curse holders against no-curse runs, deaths and HP lost
  remove  how and whether each curse left the deck
  item    cards / relics / potions held when the curse came, against the same on no-curse runs, by act
  blocked Calling Bell / Necronomicon runs where Omamori took the curse (relic given, curse never in the deck)
"""
from __future__ import annotations

import argparse
import pickle
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import duckdb
import numpy as np

CURSES = ["Clumsy", "Curse of the Bell", "Decay", "Doubt", "Injury", "Necronomicurse", "Normality", "Pain", "Parasite",
          "Regret", "Shame", "Writhe"]
NEUT = {"Omamori": 1, "Darkstone Periapt": 2, "Blue Candle": 3, "Medical Kit": 4, "Peace Pipe": 5}
BASE = r"regexp_replace({}, '\+[0-9]*$', '')"
BOSSES = ["Slime Boss", "The Guardian", "Hexaghost", "Bronze Automaton", "The Champ", "The Collector", "Awakened One",
          "Time Eater", "Donu and Deca"]
CTRL_FLOORS = {1: 8, 2: 25, 3: 42}  # item control: state at one floor per act
ACT_SQL = "CASE WHEN {f} <= 17 THEN 1 WHEN {f} <= 34 THEN 2 WHEN {f} <= 51 THEN 3 ELSE 4 END"
CELL = "least(3, (4 * coalesce(p.hp, 0)) // greatest(1, coalesce(p.max_hp, 1))) AS hpq, least(8, coalesce(p.deck_size, 10) // 5) AS deckb, least(4, coalesce(p.gold, 0) // 100) AS goldb"


def vocab(index: str) -> tuple[list[str], list[str], list[str]]:
    con = duckdb.connect()
    cards = [r[0] for r in con.execute(f"SELECT DISTINCT {BASE.format('card')} FROM read_parquet('{index}/deck_changes/p00*.parquet') ORDER BY 1").fetchall()]
    relics = [r[0] for r in con.execute(f"SELECT DISTINCT relic FROM read_parquet('{index}/relics/p00*.parquet') ORDER BY 1").fetchall()]
    pots = [r[0] for r in con.execute(f"""SELECT DISTINCT p FROM (SELECT unnest(potions) p FROM read_parquet('{index}/potions_held/p00*.parquet'))
        WHERE p IS NOT NULL ORDER BY 1""").fetchall()]
    skip = set(CURSES) | {"Ascender's Bane", "Pride", "Burn", "Dazed", "Slimed", "Void", "Wound"}
    return [c for c in cards if c not in skip], relics, pots


def one(part: str, index: str, cards: list[str], relics: list[str], pots: list[str], out: str) -> str:
    dest = Path(out) / f"{part}.pkl"
    if dest.exists():
        return part
    con = duckdb.connect(config={"threads": 2, "memory_limit": "1500MB"})
    for t in ("deck_changes", "games", "floors", "relics", "fights", "event_visits", "card_selects", "potions_held"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/{part}.parquet')")
    cl = ",".join("'" + c.replace("'", "''") + "'" for c in CURSES)
    con.execute("CREATE TABLE cv(curse VARCHAR)")
    con.executemany("INSERT INTO cv VALUES (?)", [(c,) for c in CURSES])
    # first arrival of each curse, the state the run was in the floor before, how it came, whether and how it left
    con.execute(f"""CREATE TABLE arr AS SELECT gid, {BASE.format('card')} AS curse, min(floor) AS floor FROM deck_changes
        WHERE delta > 0 AND {BASE.format('card')} IN ({cl}) GROUP BY ALL""")
    con.execute("""CREATE TABLE nocurse AS SELECT gid, heart_killed::INT AS win FROM games WHERE gid NOT IN (SELECT gid FROM arr)""")
    # relic held before the arrival: the first of the five neutralisers by priority (0 = none)
    nv = " ".join(f"WHEN r.relic = '{k}' THEN {v}" for k, v in NEUT.items())
    con.execute(f"""CREATE TABLE neut AS SELECT a.gid, a.curse, min(CASE {nv} END) AS neut FROM arr a JOIN relics r
        ON r.gid = a.gid AND r.first_floor < a.floor AND r.relic IN ({",".join("'" + k + "'" for k in NEUT)}) GROUP BY ALL""")
    con.execute(f"""CREATE TABLE evsrc AS SELECT a.gid, a.curse, any_value(v.event) AS event FROM arr a JOIN event_visits v
        ON v.gid = a.gid AND v.floor BETWEEN a.floor - 1 AND a.floor AND list_contains(v.cards_in, a.curse)
        AND v.event <> 'Neow' GROUP BY ALL""")
    con.execute(f"""CREATE TABLE rem AS SELECT d.gid, {BASE.format('d.card')} AS curse, min(d.floor) AS rfloor FROM deck_changes d
        JOIN arr a ON a.gid = d.gid AND a.curse = {BASE.format('d.card')} WHERE d.delta < 0 GROUP BY ALL""")
    con.execute(f"""CREATE TABLE remsrc AS SELECT r.gid, r.curse, any_value(s.source) AS rsrc FROM rem r LEFT JOIN card_selects s
        ON s.gid = r.gid AND s.floor BETWEEN r.rfloor - 1 AND r.rfloor AND s.purpose = 'REMOVE' AND {BASE.format('s.card')} = r.curse GROUP BY ALL""")
    con.execute("""CREATE TABLE prev AS SELECT gid, floor + 1 AS nxt, hp, max_hp, deck_size, gold FROM floors""")
    out_tabs: dict = {}
    out_tabs["ctrl"] = con.execute(f"""SELECT p.nxt AS floor, {CELL}, count(*) AS n, sum(g.win) AS w FROM prev p JOIN nocurse g USING (gid)
        GROUP BY ALL""").fetchnumpy()
    out_tabs["tr"] = con.execute(f"""SELECT a.curse, a.floor, {CELL},
        CASE WHEN a.floor <= 1 AND gm.neow LIKE '%(a curse)%' THEN 'Neow' WHEN e.event IS NOT NULL THEN e.event
             WHEN a.curse = 'Curse of the Bell' THEN 'Calling Bell' WHEN a.curse = 'Necronomicurse' THEN 'Necronomicon' ELSE 'other' END AS src,
        CASE WHEN rm.curse IS NULL THEN 'kept' ELSE coalesce(rs.rsrc, 'removed') END AS rem,
        coalesce(nt.neut, 0) AS neut, count(*) AS n, sum(gm.heart_killed::INT) AS w
        FROM arr a JOIN games gm USING (gid) LEFT JOIN prev p ON p.gid = a.gid AND p.nxt = a.floor
        LEFT JOIN evsrc e ON e.gid = a.gid AND e.curse = a.curse LEFT JOIN rem rm ON rm.gid = a.gid AND rm.curse = a.curse
        LEFT JOIN remsrc rs ON rs.gid = a.gid AND rs.curse = a.curse LEFT JOIN neut nt ON nt.gid = a.gid AND nt.curse = a.curse
        GROUP BY ALL""").fetchnumpy()
    out_tabs["neow"] = con.execute(f"""SELECT gm.neow, a.curse, count(*) AS n, sum(gm.heart_killed::INT) AS w FROM arr a JOIN games gm USING (gid)
        WHERE a.floor <= 1 AND gm.neow LIKE '%(a curse)%' GROUP BY ALL""").fetchnumpy()
    # events: visits with / without each curse, by event x act x cell; cell from the floor before the visit
    out_tabs["event"] = con.execute(f"""SELECT v.event, coalesce(c.curse, 'none') AS curse, {ACT_SQL.format(f='v.floor')} AS act, {CELL},
        count(*) AS n, sum(gm.heart_killed::INT) AS w FROM event_visits v JOIN games gm USING (gid)
        LEFT JOIN prev p ON p.gid = v.gid AND p.nxt = v.floor
        LEFT JOIN LATERAL (SELECT curse FROM cv WHERE list_contains(v.cards_in, curse) LIMIT 1) c ON true
        WHERE v.event <> 'Neow' AND v.event IN (SELECT DISTINCT e.event FROM evsrc e) GROUP BY ALL""").fetchnumpy()
    out_tabs["gave"] = con.execute(f"""SELECT v.event, c.curse, 'relic' AS kind, x AS item, count(*) AS n FROM event_visits v
        JOIN LATERAL (SELECT curse FROM cv WHERE list_contains(v.cards_in, curse) LIMIT 1) c ON true, unnest(v.relics_in) t(x)
        WHERE v.event <> 'Neow' GROUP BY ALL UNION ALL
        SELECT v.event, c.curse, 'card', regexp_replace(x, '\\+[0-9]*$', ''), count(*) FROM event_visits v
        JOIN LATERAL (SELECT curse FROM cv WHERE list_contains(v.cards_in, curse) LIMIT 1) c ON true, unnest(v.cards_in) t(x)
        WHERE v.event <> 'Neow' AND regexp_replace(x, '\\+[0-9]*$', '') <> c.curse GROUP BY ALL""").fetchnumpy()
    # act bosses: holders (curse arrived before the boss floor) against no-curse runs
    bl = ",".join("'" + b + "'" for b in BOSSES)
    boss = con.execute(f"""SELECT a.curse, f.encounter, count(*) AS n, sum(f.died::INT) AS died, sum(f.damage) AS dmg, sum(gm.heart_killed::INT) AS w
        FROM fights f JOIN arr a ON a.gid = f.gid AND a.floor < f.floor JOIN games gm ON gm.gid = f.gid
        WHERE f.encounter IN ({bl}) GROUP BY ALL""").fetchnumpy()
    bc = con.execute(f"""SELECT 'none' AS curse, f.encounter, count(*) AS n, sum(f.died::INT) AS died, sum(f.damage) AS dmg, sum(g.win) AS w
        FROM fights f JOIN nocurse g USING (gid) WHERE f.encounter IN ({bl}) GROUP BY ALL""").fetchnumpy()
    out_tabs["boss"] = {k: np.concatenate([boss[k], bc[k]]) for k in boss}
    out_tabs["remove"] = con.execute(f"""SELECT a.curse, CASE WHEN rm.curse IS NULL THEN 'kept' ELSE coalesce(rs.rsrc, 'removed') END AS how,
        {ACT_SQL.format(f='rm.rfloor')} AS ract, {ACT_SQL.format(f='a.floor')} AS aact, count(*) AS n, sum(gm.heart_killed::INT) AS w,
        sum(rm.rfloor - a.floor) AS gap FROM arr a JOIN games gm USING (gid) LEFT JOIN rem rm ON rm.gid = a.gid AND rm.curse = a.curse
        LEFT JOIN remsrc rs ON rs.gid = a.gid AND rs.curse = a.curse GROUP BY ALL""").fetchnumpy()
    # Omamori took the curse: the bundle relic is held, the curse never entered the deck
    out_tabs["blocked"] = con.execute("""SELECT r.relic, count(*) AS n, sum(gm.heart_killed::INT) AS w, sum((a.gid IS NULL)::INT) AS curse_missing,
        sum((a.gid IS NULL)::INT * gm.heart_killed::INT) AS w_missing FROM relics r JOIN games gm USING (gid)
        LEFT JOIN arr a ON a.gid = r.gid AND a.curse = CASE r.relic WHEN 'Calling Bell' THEN 'Curse of the Bell' ELSE 'Necronomicurse' END
        WHERE r.relic IN ('Calling Bell', 'Necronomicon') GROUP BY ALL""").fetchnumpy()

    # items held when the curse came (before it) against the same on no-curse runs at one floor per act
    ci = {c: i for i, c in enumerate(cards)}
    ri = {c: len(cards) + i for i, c in enumerate(relics)}
    pi = {c: len(cards) + len(relics) + i for i, c in enumerate(pots)}
    ny = len(cards) + len(relics) + len(pots)
    con.execute("CREATE TABLE vc(card VARCHAR, c INTEGER)")
    con.executemany("INSERT INTO vc VALUES (?, ?)", list(ci.items()))
    con.execute("CREATE TABLE vr(relic VARCHAR, c INTEGER)")
    con.executemany("INSERT INTO vr VALUES (?, ?)", list(ri.items()))
    con.execute("CREATE TABLE vp(potion VARCHAR, c INTEGER)")
    con.executemany("INSERT INTO vp VALUES (?, ?)", list(pi.items()))
    cf = ",".join(f"({a}, {f})" for a, f in CTRL_FLOORS.items())
    con.execute(f"""CREATE TABLE sc AS SELECT row_number() OVER () - 1 AS sid, a.gid, a.curse, a.floor - 1 AS at, {ACT_SQL.format(f='a.floor')} AS act,
        gm.heart_killed::INT AS win, 0 AS ctrl FROM arr a JOIN games gm USING (gid) WHERE a.floor > 1""")
    con.execute(f"""INSERT INTO sc SELECT (SELECT count(*) FROM sc) + row_number() OVER () - 1, g.gid, 'none', k.f, k.a, g.win, 1
        FROM nocurse g, (VALUES {cf}) k(a, f) WHERE g.gid IN (SELECT gid FROM floors WHERE floor = k.f)""")
    n = con.execute("SELECT count(*) FROM sc").fetchone()[0]
    S = con.execute("SELECT sid, curse, act, win, ctrl FROM sc ORDER BY sid").fetchnumpy()
    held = np.zeros((n, ny), bool)
    d = con.execute(f"""SELECT s.sid, vc.c FROM sc s JOIN (SELECT gid, floor, {BASE.format('card')} AS card, delta FROM deck_changes) d
        ON d.gid = s.gid AND d.floor <= s.at JOIN vc ON vc.card = d.card GROUP BY ALL HAVING sum(d.delta) > 0""").fetchnumpy()
    held[d["sid"], d["c"]] = True
    d = con.execute("SELECT s.sid, vr.c FROM sc s JOIN relics r ON r.gid = s.gid AND r.first_floor <= s.at JOIN vr USING (relic)").fetchnumpy()
    held[d["sid"], d["c"]] = True
    pot = con.execute("""SELECT sid, potion FROM (SELECT s.sid, unnest(h.potions) AS potion FROM sc s JOIN LATERAL (SELECT potions FROM potions_held h
        WHERE h.gid = s.gid AND h.floor <= s.at ORDER BY h.floor DESC LIMIT 1) h(potions) ON true) WHERE potion IS NOT NULL""").fetchall()
    for sid, p in pot:
        if p in pi:
            held[sid, pi[p]] = True
    win = S["win"].astype(np.float32)
    items: dict = {}
    keys = [(S["curse"][i], int(S["act"][i])) for i in range(n)]
    grp: dict = {}
    for i, k in enumerate(keys):
        grp.setdefault(k, []).append(i)
    for k, ix in grp.items():
        ix = np.array(ix)
        h = held[ix].astype(np.float32)
        items[k] = {"n": len(ix), "w": float(win[ix].sum()), "hn": h.sum(0), "hw": win[ix] @ h}
    out_tabs["item"] = items
    out_tabs["names"] = (cards, relics, pots)
    with open(dest, "wb") as f:
        pickle.dump(out_tabs, f)
    return part


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--parts", type=int, nargs=2, default=[0, 500])
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    Path(a.out).mkdir(parents=True, exist_ok=True)
    cards, relics, pots = vocab(a.index)
    names = [f"p{p:02d}" if (Path(a.index) / "deck_changes" / f"p{p:02d}.parquet").exists() else f"p{p:03d}" for p in range(*a.parts)]
    names = [x for x in names if (Path(a.index) / "deck_changes" / f"{x}.parquet").exists()]
    with ProcessPoolExecutor(a.workers) as ex:
        futs = [ex.submit(one, p, a.index, cards, relics, pots, a.out) for p in names]
        for i, fu in enumerate(futs):
            print(fu.result(), i + 1, "/", len(futs), flush=True)


if __name__ == "__main__":
    main()
