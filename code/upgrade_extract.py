"""STS-89: the sums behind the upgrade tier list and the "Upgrade" section of each card guide, one file per part.

    python upgrade_extract.py --index index --offers work/offers --types upgrade_text.json --out work/upgrades --workers 2

Needs duckdb + numpy. The deck at a floor is the sum of deck_changes up to that floor (the snapshot is taken at the floor's
first out-of-combat screen, so it is the deck a campfire or an event starts with). What each part holds:

  opt / pick     per source (CAMPFIRE, EVENT, NEOW) x act x card: upgrade screens where it could be picked, and was
  boss_*         campfire screens by the act's boss (random, and visible from the start of the act)
  held_*         campfire screens by what else the run held (card or relic) x card
  smith_*        campfire screens by act, floor and HP band: runs that upgraded this card against runs that upgraded
                 another card while it could have been this one (correlation: the AI chose)
  rand           random upgrades (War Paint, Whetstone, Tiny House, Shining Light): which of the cards that could be
                 upgraded were, and how the run ended
  offer          card rewards offered already upgraded against plain (random)
  sample         every 10th game's campfire screens, to rank the cards from the choices"""
from __future__ import annotations

import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import duckdb
import numpy as np

CURSES = ("Ascender's Bane", "Clumsy", "Curse of the Bell", "Decay", "Doubt", "Injury", "Necronomicurse", "Normality", "Pain",
          "Parasite", "Pride", "Regret", "Shame", "Writhe", "Burn", "Dazed", "Slimed", "Void", "Wound")
SOURCES = ("CAMPFIRE", "EVENT", "NEOW")
# random upgrades: name -> (card type it takes, how many)
RANDOM = {"War Paint": ("Skill", 2), "Whetstone": ("Attack", 2), "Tiny House": (None, 1), "Shining Light": (None, 2)}
EGGS = {"Attack": "Molten Egg", "Skill": "Toxic Egg", "Power": "Frozen Egg"}
BOSSES = {1: ["Slime Boss", "The Guardian", "Hexaghost"], 2: ["Bronze Automaton", "The Champ", "The Collector"],
          3: ["Awakened One", "Time Eater", "Donu and Deca"]}
BASE = r"regexp_replace(card, '\+[0-9]*$', '')"


def vocab(index: Path) -> tuple[list[str], list[str]]:
    """Every card (curses and statuses left out) and every relic, from the first part."""
    con = duckdb.connect()
    cards = [r[0] for r in con.execute(f"SELECT DISTINCT {BASE} FROM read_parquet('{index}/deck_changes/p0*.parquet') ORDER BY 1").fetchall()]
    relics = [r[0] for r in con.execute(f"SELECT DISTINCT relic FROM read_parquet('{index}/relics/p0*.parquet') ORDER BY 1").fetchall()]
    return [c for c in cards if c not in CURSES], relics


def one(part: str, index: str, offers: str, cards: list[str], relics: list[str], types: dict, out: str) -> str:
    dest = Path(out) / f"{part}.npz"
    if dest.exists():
        return part
    nc, ny = len(cards), len(cards) + len(relics)
    ci = {c: i for i, c in enumerate(cards)}
    con = duckdb.connect(config={"threads": 2, "memory_limit": "1500MB"})
    q = lambda sql: con.execute(sql).fetchnumpy()
    for t in ("deck_changes", "games", "card_selects", "relics", "fights", "events"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/{part}.parquet')")
    con.execute("CREATE TABLE vc(card VARCHAR, c INTEGER)")
    con.executemany("INSERT INTO vc VALUES (?, ?)", list(ci.items()))
    con.execute("CREATE TABLE vr(relic VARCHAR, r INTEGER)")
    con.executemany("INSERT INTO vr VALUES (?, ?)", [(r, i) for i, r in enumerate(relics)])
    save: dict[str, np.ndarray] = {}

    # ---- the upgrade screens and the deck each one started with ----
    con.execute(f"""CREATE TABLE scr AS SELECT row_number() OVER (ORDER BY s.gid, s.floor, s.source) - 1 AS sid, s.gid,
        s.floor, s.act, s.source, vc.c AS pick, g.heart_killed::INT AS win
        FROM card_selects s JOIN games g USING (gid) JOIN vc ON vc.card = {BASE.replace('card', 's.card')}
        WHERE s.purpose = 'UPGRADE'""")
    con.execute(f"""CREATE TABLE deck AS SELECT s.sid, {BASE.replace('card', 'd.card')} AS base,
        d.card AS card, sum(d.delta) AS n
        FROM scr s JOIN deck_changes d ON d.gid = s.gid AND d.floor <= s.floor GROUP BY ALL HAVING sum(d.delta) > 0""")
    n = con.execute("SELECT count(*) FROM scr").fetchone()[0]
    S = q("SELECT sid, gid, floor, act, source, pick, win FROM scr ORDER BY sid")
    opt = np.zeros((n, nc), bool)
    held = np.zeros((n, ny), bool)
    d = q("""SELECT sid, c, bool_or(NOT contains(deck.card, '+') OR base = 'Searing Blow') AS can
             FROM deck JOIN vc ON vc.card = base GROUP BY ALL""")
    held[d["sid"], d["c"]] = True
    opt[d["sid"][d["can"].astype(bool)], d["c"][d["can"].astype(bool)]] = True
    d = q("""SELECT s.sid, vr.r FROM scr s JOIN relics r ON r.gid = s.gid AND r.first_floor <= s.floor JOIN vr USING (relic)""")
    held[d["sid"], nc + d["r"]] = True
    hp = np.full(n, 2)
    d = q(f"""SELECT s.sid, c.hp * 100.0 / c.max_hp AS pct FROM scr s
              JOIN read_parquet('{index}/campfires/{part}.parquet') c ON c.gid = s.gid AND c.floor = s.floor
              WHERE s.source = 'CAMPFIRE'""")
    hp[d["sid"]] = np.digitize(d["pct"], [50, 75])
    pick, act, win = S["pick"].astype(int), np.clip(S["act"].astype(int), 0, 4), S["win"].astype(np.int64)
    src = np.array([SOURCES.index(s) for s in S["source"]])
    found = opt[np.arange(n), pick]
    save["screens"] = np.array([n, int(found.sum())])
    S_ = {k: v[found] for k, v in dict(pick=pick, act=act, win=win, src=src, hp=hp, floor=S["floor"].astype(int),
                                        gid=S["gid"].astype(np.int64), sid=S["sid"].astype(int)).items()}
    opt, held = opt[found], held[found]
    pick, act, win, src, hp = S_["pick"], S_["act"], S_["win"], S_["src"], S_["hp"]
    n = len(pick)

    def add(rows: np.ndarray, m: np.ndarray) -> np.ndarray:
        return m[rows].sum(0, dtype=np.int64)

    save["opt"] = np.stack([[add((src == s) & (act == a), opt) for a in range(5)] for s in range(3)])
    save["pick"] = np.stack([[np.bincount(pick[(src == s) & (act == a)], minlength=nc) for a in range(5)] for s in range(3)])

    camp = src == 0
    # held: per act, how often X could be picked / was picked while holding Y
    ho, hk = np.zeros((5, nc, ny), np.int64), np.zeros((5, nc, ny), np.int64)
    for a in range(1, 5):
        m = camp & (act == a)
        if not m.any():
            continue
        o, h = opt[m].astype(np.float32), held[m].astype(np.float32)
        ho[a] = np.rint(o.T @ h).astype(np.int64)
        p = np.zeros_like(o)
        p[np.arange(len(o)), pick[m]] = 1
        hk[a] = np.rint(p.T @ h).astype(np.int64)
    save["held_opt"], save["held_pick"] = ho, hk

    # boss: the act's (first) boss, known only for runs that reached it
    d = q("""SELECT gid, act, arg_min(encounter, floor) AS boss FROM fights WHERE room = 'BOSS' AND act <= 3 GROUP BY ALL""")
    boss = {(g, a): b for g, a, b in zip(d["gid"], d["act"], d["boss"])}
    bi = np.array([BOSSES[a].index(boss[g, a]) if (g, a) in boss and boss[g, a] in BOSSES.get(a, ()) else -1
                   for g, a in zip(S_["gid"], act)])
    bo, bk = np.zeros((4, 3, nc), np.int64), np.zeros((4, 3, nc), np.int64)
    for a in (1, 2, 3):
        for b in range(3):
            m = camp & (act == a) & (bi == b)
            bo[a, b], bk[a, b] = add(m, opt), np.bincount(pick[m], minlength=nc)
    save["boss_opt"], save["boss_pick"] = bo, bk

    # smith: strata (act, floor, hp band)
    key = act * 1000 + S_["floor"] * 4 + hp
    keys = np.unique(key[camp])
    cols = {k: np.zeros((len(keys), nc), np.int64) for k in ("o", "ow", "p", "pw")}
    for i, k in enumerate(keys):
        m = camp & (key == k)
        o, w = opt[m], win[m]
        cols["o"][i], cols["ow"][i] = o.sum(0, dtype=np.int64), o[w == 1].sum(0, dtype=np.int64)
        cols["p"][i] = np.bincount(pick[m], minlength=nc)
        cols["pw"][i] = np.bincount(pick[m], weights=w, minlength=nc).astype(np.int64)
    save["smith_key"] = keys
    for k, v in cols.items():
        save[f"smith_{k}"] = v

    s = camp & (S_["gid"] % 10 == 0)
    save["sample_opt"], save["sample_pick"], save["sample_act"] = np.packbits(opt[s], axis=1), pick[s].astype(np.int16), act[s].astype(np.int8)

    # ---- random upgrades ----
    con.execute("CREATE TABLE ty(card VARCHAR, type VARCHAR)")
    con.executemany("INSERT INTO ty VALUES (?, ?)", list(types.items()))
    con.execute("""CREATE TABLE ev AS
        SELECT relic AS what, gid, first_floor AS at, first_floor - 1 AS before FROM relics
          WHERE relic IN ('War Paint', 'Whetstone', 'Tiny House') AND first_floor >= 1
        UNION ALL
        SELECT 'Shining Light', gid, floor + 1, floor FROM events
          WHERE event = 'Shining Light' AND seq = 0 AND choice = 'Enter'""")
    con.execute("CREATE TABLE eid AS SELECT row_number() OVER () AS e, * FROM ev")
    # per event and base card: unupgraded copies before, and copies that changed to upgraded at `at`
    rows = con.execute(f"""
        WITH before AS (SELECT e, base, sum(n) AS c FROM (
                SELECT e.e, {BASE.replace('card', 'd.card')} AS base, d.card, sum(d.delta) AS n
                FROM eid e JOIN deck_changes d ON d.gid = e.gid AND d.floor <= e.before GROUP BY ALL)
              WHERE n > 0 AND NOT contains(card, '+') GROUP BY ALL),
          changed AS (SELECT e.e, {BASE.replace('card', 'd.card')} AS base,
                least(coalesce(-sum(d.delta) FILTER (d.delta < 0 AND NOT contains(d.card, '+')), 0),
                      coalesce(sum(d.delta) FILTER (d.delta > 0 AND contains(d.card, '+')), 0)) AS t
              FROM eid e JOIN deck_changes d ON d.gid = e.gid AND d.floor = e.at GROUP BY ALL)
        SELECT e.what, e.e, e.at, vc.c, b.base, b.c AS copies, coalesce(x.t, 0) AS t, g.heart_killed::INT AS win,
               EXISTS (SELECT 1 FROM deck_changes z WHERE z.gid = e.gid AND z.floor >= e.at) AS seen
        FROM eid e JOIN before b USING (e) JOIN vc ON vc.card = b.base JOIN games g ON g.gid = e.gid
        LEFT JOIN changed x ON x.e = e.e AND x.base = b.base
        WHERE b.base <> 'Searing Blow'""").fetchall()
    events: dict = {}
    for what, e, at, c, base, copies, t, w, seen in rows:
        kind = RANDOM[what][0]
        if kind is None or types.get(base) == kind:
            events.setdefault((what, e), [at, w, []])[2].append((c, int(copies), int(t)))
    acc: dict = {}
    used = dict.fromkeys(RANDOM, 0)
    dropped = dict.fromkeys(RANDOM, 0)
    for (what, _), (at, w, cs) in events.items():
        k = sum(copies for _, copies, _ in cs)
        if sum(t for _, _, t in cs) != min(RANDOM[what][1], k):
            dropped[what] += 1  # nothing to see (the run ended first) or another upgrade on the same floor
            continue
        used[what] += 1
        si = list(RANDOM).index(what)
        for c, copies, t in cs:
            key = (si, min(at // 9, 6), min(k, 16), min(copies, 6), c)
            v = acc.setdefault(key, [0, 0, 0, 0])
            j = 0 if t else 2
            v[j] += 1
            v[j + 1] += w
    save["rand"] = np.array([(*k, *v) for k, v in acc.items()], np.int64).reshape(-1, 9)
    save["rand_used"] = np.array([used[w] for w in RANDOM] + [dropped[w] for w in RANDOM])

    # ---- offered upgraded against plain (rewards) ----
    egg = "UNION ALL ".join(f"SELECT '{t}' AS type, gid, first_floor AS f FROM relics WHERE relic = '{r}' " for t, r in EGGS.items())
    rows = con.execute(f"""
        SELECT vc.c, o.act, o.room, o.floor, o.upgraded::INT, count(*), sum(o.win::INT), sum(o.taken::INT)
        FROM read_parquet('{offers}/{part}.parquet') o JOIN vc ON vc.card = o.item JOIN ty ON ty.card = o.item
        LEFT JOIN ({egg}) e ON e.gid = o.gid AND e.type = ty.type AND e.f <= o.floor
        WHERE o.source = 'reward' AND o.kind = 'card' AND o.act >= 2 AND e.gid IS NULL
        GROUP BY ALL""").fetchall()
    rooms = ("MONSTER", "ELITE", "BOSS", "EVENT")
    save["offer"] = np.array([(c, a, rooms.index(r) if r in rooms else 4, f, u, n_, w, t) for c, a, r, f, u, n_, w, t in rows],
                             np.int64).reshape(-1, 8)

    tmp = dest.with_suffix(".tmp.npz")
    np.savez_compressed(tmp, **save)
    tmp.rename(dest)
    return part


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--index", required=True)
    ap.add_argument("--offers", required=True)
    ap.add_argument("--types", default=str(Path(__file__).parent / "upgrade_text.json"))
    ap.add_argument("--out", default="work/upgrades")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--parts", type=int, default=0, help="first N parts only (testing)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cards, relics = vocab(Path(a.index))
    types = {name: c["type"] for name, c in json.loads(Path(a.types).read_text(encoding="utf-8")).items()}
    (out / "vocab.json").write_text(json.dumps(dict(cards=cards, relics=relics)), encoding="utf-8")
    parts = sorted((p.stem for p in (Path(a.index) / "deck_changes").glob("p*.parquet")), key=lambda s: int(s[1:]))
    parts = parts[:a.parts or None]
    with ProcessPoolExecutor(a.workers) as ex:
        for i, p in enumerate(ex.map(one, parts, *([x] * len(parts) for x in (a.index, a.offers, cards, relics, types, str(out))))):
            if i % 25 == 0:
                print(f"{i + 1}/{len(parts)} {p}", flush=True)
    print("done", len(parts))


if __name__ == "__main__":
    main()
