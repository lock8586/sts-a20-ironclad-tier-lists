"""STS-73: the numbers behind the Ritual Dagger study. Runs where the index is (needs duckdb and numpy).

    python dagger_extract.py gids.csv work/dagger          # replay the games that held a dagger (sts-trace venv, -I)
    python dagger_stats.py apotheosis.duckdb work/dagger work/dagger/stats.json

A "take" is "Stay in Line" at The Nest (6 HP for Ritual Dagger), a "pass" is "Smash and Grab". Takes are compared with
passes made in the same situation (floor, HP, deck size, HP lost in Act 1). Ranges come from resampling whole games.
"""
from __future__ import annotations

import json
import sys

import duckdb
import numpy as np

RNG = np.random.default_rng(73)
BOOT = 2000
CARDS = ("Armaments", "Apotheosis", "Dual Wield", "Exhume", "Feed", "Reaper", "Corruption", "Dark Embrace", "Feel No Pain",
         "Limit Break", "Demon Form", "Offering", "Headbutt", "Whirlwind")
RELICS = ("Dead Branch", "Charon's Ashes", "Strange Spoon", "Molten Egg", "Snecko Eye", "Runic Pyramid", "Black Blood",
          "Question Card", "Kunai", "Pen Nib")
BOSSES = ("Bronze Automaton", "The Champ", "The Collector")


def ratio(num, den) -> dict:
    """sum(num) / sum(den) over games, with a 95% range from resampling the games."""
    num, den = np.asarray(num, float), np.asarray(den, float)
    n = len(num)
    if not n or not den.sum():
        return dict(v=None, lo=None, hi=None, games=0, n=0)
    out = []
    for _ in range(BOOT // 100):
        i = RNG.integers(0, n, (100, n))
        out.extend(num[i].sum(1) / np.maximum(den[i].sum(1), 1e-9))
    lo, hi = np.percentile(out, [2.5, 97.5])
    return dict(v=num.sum() / den.sum(), lo=lo, hi=hi, games=n, n=float(den.sum()))


def by_game(gid, *cols):
    """Sums each column per game."""
    u, i = np.unique(gid, return_inverse=True)
    return [np.bincount(i, np.asarray(c, float), len(u)) for c in cols]


def main(db: str, work: str, out: str) -> None:
    con = duckdb.connect()
    con.execute("SET threads TO 2")
    con.execute("SET memory_limit = '3GB'")
    con.execute(f"SET temp_directory = '{work}/duck.tmp'")
    con.execute(f"ATTACH '{db}' AS d (READ_ONLY)")
    q = con.execute

    q("""CREATE TEMP TABLE nest AS SELECT gid, any_value(floor) AS floor, any_value(hp) AS hp, any_value(max_hp) AS max_hp,
            any_value(deck_size) AS deck, bool_or(choice = 'Stay in Line') AS took
         FROM d.events WHERE event = 'The Nest' AND choice IN ('Stay in Line', 'Smash and Grab') GROUP BY gid""")
    q("""CREATE TEMP TABLE act1 AS SELECT gid, sum(hp_in - coalesce(hp_after, hp_min)) AS lost
         FROM d.fights SEMI JOIN nest USING (gid) WHERE act = 1 GROUP BY gid""")
    q("""CREATE TEMP TABLE n AS SELECT nest.*, g.heart_killed::INT AS win,
            CASE WHEN nest.floor <= 21 THEN 0 WHEN nest.floor <= 26 THEN 1 ELSE 2 END AS fb,
            CASE WHEN nest.hp < .75 * nest.max_hp THEN 0 WHEN nest.hp < .9 * nest.max_hp THEN 1 WHEN nest.hp < nest.max_hp THEN 2 ELSE 3 END AS hb,
            CASE WHEN deck <= 22 THEN 0 WHEN deck <= 27 THEN 1 ELSE 2 END AS db,
            CASE WHEN coalesce(a.lost, 0) <= 30 THEN 0 WHEN a.lost <= 70 THEN 1 ELSE 2 END AS lb
         FROM nest JOIN d.games g USING (gid) LEFT JOIN act1 a USING (gid)""")
    q("""CREATE TEMP TABLE cell AS SELECT fb, hb, db, lb, avg(win) AS exp_win, count(*) AS k FROM n WHERE NOT took
         GROUP BY ALL""")
    J = {}
    J["totals"] = dict(zip(("takes", "passes", "take_win", "pass_win"), q(
        "SELECT count(*) FILTER (took), count(*) FILTER (NOT took), avg(win) FILTER (took), avg(win) FILTER (NOT took) FROM n"
    ).fetchone()))

    # ---- when it takes it
    rate = {}
    for name, expr, labels in (("floor", "fb", ["floor 18-21", "floor 22-26", "floor 27-32"]),
                               ("hp", "hb", ["HP under 75%", "HP 75-89%", "HP 90-99%", "HP full"]),
                               ("deck", "db", ["deck up to 22", "deck 23-27", "deck 28+"]),
                               ("act1", "lb", ["lost up to 30 HP in Act 1", "lost 31-70", "lost over 70"])):
        rate[name] = [(labels[k], t, all_) for k, t, all_ in
                      q(f"SELECT {expr}, count(*) FILTER (took), count(*) FROM n GROUP BY 1 ORDER BY 1").fetchall()]

    # ---- takes against matched passes: win rate
    t = q("""SELECT n.gid, win, exp_win, floor, hb, fb FROM n JOIN cell USING (fb, hb, db, lb) WHERE took ORDER BY gid""").fetchnumpy()
    one = np.ones(len(t["gid"]))
    J["win"] = dict(all=ratio(t["win"] - t["exp_win"], one), take=float(t["win"].mean()), expected=float(t["exp_win"].mean()))
    J["win_by"] = {}
    for name, expr in (("floor", "fb"), ("hp", "hb")):
        J["win_by"][name] = []
        for k, (label, *_) in enumerate(rate[name]):
            m = t[expr] == k
            J["win_by"][name].append((label, ratio((t["win"] - t["exp_win"])[m], one[m]), float(t["win"][m].mean())))

    # ---- by card / relic held at the Nest, and by the Act 2 boss: matched within the group
    q("""CREATE TEMP TABLE held AS
         SELECT gid, 'c:' || regexp_replace(card, '\\+[0-9]*$', '') AS item FROM d.deck_changes c JOIN n USING (gid)
           WHERE c.floor < n.floor GROUP BY 1, 2 HAVING sum(delta) > 0
         UNION ALL SELECT gid, 'r:' || relic FROM d.relics r JOIN n USING (gid) WHERE first_floor < n.floor
         UNION ALL SELECT gid, 'b:' || encounter FROM d.fights f SEMI JOIN n USING (gid) WHERE room = 'BOSS' AND act = 2
           GROUP BY 1, 2""")
    J["groups"] = []
    for kind, prefix, names in (("card", "c:", CARDS), ("relic", "r:", RELICS), ("boss", "b:", BOSSES)):
        for name in names:
            item = (prefix + name).replace("'", "''")
            r = q(f"""WITH has AS (SELECT DISTINCT gid FROM held WHERE item = '{item}'),
                        m AS (SELECT n.* FROM n SEMI JOIN has USING (gid)),
                        c AS (SELECT fb, hb, db, lb, avg(win) AS e FROM m WHERE NOT took GROUP BY ALL)
                      SELECT m.win, c.e, (SELECT count(*) FROM m) AS offered FROM m JOIN c USING (fb, hb, db, lb)
                      WHERE m.took ORDER BY m.gid""").fetchnumpy()
            k = len(r["win"])
            if k >= 60:
                J["groups"].append(dict(kind=kind, name=name, takes=k, take_rate=k / int(r["offered"][0]),
                                        win=float(r["win"].mean()), diff=ratio(r["win"] - r["e"], np.ones(k))))

    # ---- fights after the Nest: takes against matched passes of the same encounter
    q("""CREATE TEMP TABLE after AS SELECT f.gid, f.act, f.encounter, f.room, f.floor, n.took, n.fb, n.hb, n.db, n.lb,
            (f.hp_in - f.hp_min)::DOUBLE AS lost,
            (f.hp_in - coalesce(f.hp_after, f.hp_min))::DOUBLE AS net, f.turns::DOUBLE AS turns, f.died::INT AS died
         FROM d.fights f JOIN n USING (gid) WHERE f.floor > n.floor""")
    f = q("""WITH c AS (SELECT fb, hb, db, lb, act, encounter, avg(lost) AS el, avg(net) AS en, avg(turns) AS et, avg(died) AS ed FROM after
                        WHERE NOT took GROUP BY ALL)
             SELECT a.gid, a.act, a.room, net - en AS net, en, lost - el AS lost, turns - et AS turns, died - ed AS died, el, et, ed
             FROM after a JOIN c USING (fb, hb, db, lb, act, encounter) WHERE took ORDER BY a.gid, a.floor""").fetchnumpy()
    J["fights"] = []
    for label, m in [(f"Act {a}" if a < 4 else "Act 4", f["act"] == a) for a in (2, 3, 4)] + [
            ("Hallway fights", f["room"] == "MONSTER"), ("Elites", f["room"] == "ELITE"), ("Bosses", f["room"] == "BOSS"),
            ("All fights after the Nest", np.ones(len(f["gid"]), bool))]:
        row = dict(name=label)
        for k in ("lost", "net", "turns", "died"):
            s, c = by_game(f["gid"][m], f[k][m], np.ones(m.sum()))
            row[k] = ratio(s, c)
            row["pass_" + k] = float(f["en" if k == "net" else "e" + k[0]][m].mean())
        J["fights"].append(row)

    # ---- the replayed dagger games
    F = q(f"SELECT * FROM '{work}/fights.parquet' ORDER BY gid, floor").fetchnumpy()
    S = q(f"SELECT * FROM '{work}/snaps.parquet' WHERE n > 0 ORDER BY gid, floor").fetchnumpy()
    F = {k: (np.asarray(v.filled(0)) if np.ma.isMaskedArray(v) else np.asarray(v)) for k, v in F.items()}
    wins = dict(q("SELECT gid, win FROM n WHERE took").fetchall())
    held = F["n"] > 0
    quart = lambda x: [float(v) for v in np.percentile(x, [10, 25, 50, 75, 90])] + [float(np.max(x))] if len(x) else None

    # size at the end of the run and at each boss
    last = {}
    for g, dmg, up, floor in zip(S["gid"], S["dmg"], S["up"], S["floor"]):
        last[int(g)] = (int(dmg), int(up))
    end = np.array([v[0] for v in last.values()])
    end_up = np.array([v[1] for v in last.values()])
    end_win = np.array([wins.get(g, 0) for g in last])
    J["size"] = [dict(name=n, runs=int(m.sum()), q=quart(end[m])) for n, m in (
        ("End of run, all", np.ones(len(end), bool)), ("End of run, upgraded", end_up > 0), ("End of run, not upgraded", end_up == 0),
        ("End of run, won", end_win == 1), ("End of run, lost", end_win == 0))]
    J["hist"] = [int(((end >= a) & (end < b)).sum()) for a, b in
                 ((15, 16), (16, 30), (30, 45), (45, 60), (60, 80), (80, 100), (100, 10000))]
    J["at_boss"] = []
    boss_floor = {}
    for label, names in (("Act 2 boss", BOSSES), ("first Act 3 boss", ("Awakened One", "Time Eater", "Donu and Deca")),
                         ("the Heart", ("The Heart",))):
        m = held & np.isin(F["encounter"], names)
        _, first = np.unique(F["gid"][m], return_index=True)
        J["at_boss"].append(dict(name=label, runs=len(first), q=quart(F["dmg"][m][first])))
    fed, = by_game(F["gid"], F["kills"])
    J["kills"] = dict(q=quart(fed), mean=float(fed.mean()), none=float((fed == 0).mean()))
    J["feed_rate"] = []
    for act in (2, 3, 4):
        m = held & (F["act"] == act) & (F["drawn_turns"] > 0)
        J["feed_rate"].append(dict(name=f"Act {act}", fights=int(m.sum()), fed=float((F["kills"][m] > 0).mean()),
                                   played=float((F["plays"][m] > 0).mean())))

    # ---- what feeding costs: the first chance another card had to finish the last enemy
    sizes = ((0, 30, "15-29"), (30, 50, "30-49"), (50, 80, "50-79"), (80, 10000, "80+"))
    O = F["opp"] != ""
    turn_band = np.minimum(np.maximum(F["opp_turn"], 1), 12)
    _, cell = np.unique(np.char.add(np.char.add(F["encounter"].astype(str), "|"), turn_band.astype(str)), return_inverse=True)
    wait = (~F["opp_now"].astype(bool)).astype(float)
    extra = (F["turns"] - F["opp_turn"]).astype(float)
    lost = np.maximum(F["opp_hp"] - F["hp_min"], 0).astype(float)
    gone, hand = O & (F["opp"] == "gone"), O & (F["opp"] == "hand")
    base_n = np.bincount(cell, gone.astype(float), cell.max() + 1)
    ok = base_n[cell] >= 5  # cells with enough exhausted-dagger fights to compare with
    J["wait"] = dict(chances=int(hand.sum()), used=float((ok & hand).sum() / hand.sum()), baseline=int(gone.sum()), rows=[])
    masks = [("All sizes", hand & ok)] + [(f"Dagger at {lab}", hand & ok & (F["dmg"] >= a) & (F["dmg"] < b)) for a, b, lab in sizes]
    for label, m in masks:
        row = dict(name=label, chances=int(m.sum()))
        for key, y in (("wait", wait), ("extra", extra), ("lost", lost)):
            base = np.bincount(cell, np.where(gone, y, 0), cell.max() + 1) / np.maximum(base_n, 1)
            s, c = by_game(F["gid"][m], (y - base[cell])[m], np.ones(m.sum()))
            row[key] = ratio(s, c)
            row[key + "_with"] = float(y[m].mean())
            row[key + "_without"] = float(base[cell][m].mean())
        J["wait"]["rows"].append(row)

    # ---- how a dagger of each size is used
    J["use"] = []
    for a, b, lab in sizes:
        m = held & (F["n"] == 1) & (F["dmg"] >= a) & (F["dmg"] < b) & (F["drawn_turns"] > 0)
        J["use"].append(dict(name=lab, fights=int(m.sum()), plays=float(F["plays"][m].sum() / F["drawn_turns"][m].sum()),
                             killing=float(F["kills"][m].sum() / max(F["plays"][m].sum(), 1)),
                             fed=float((F["kills"][m] > 0).mean())))

    # ---- does a bigger dagger pay off later? Same point for every run: its first Act 3 fight
    m = held & (F["act"] == 3)
    g3, first = np.unique(F["gid"][m], return_index=True)
    dmg3 = F["dmg"][m][first]
    fl = {k: v for k, v in zip(("gid", "act", "lost", "turns", "died", "el", "et", "ed"),
                               (f[k] for k in ("gid", "act", "lost", "turns", "died", "el", "et", "ed")))}
    late = fl["act"] >= 3
    lg = np.unique(fl["gid"][late])
    ls, lc = by_game(fl["gid"][late], fl["lost"][late], np.ones(late.sum()))
    wt = {int(g): w - e for g, w, e in zip(t["gid"], t["win"], t["exp_win"])}
    w3 = {int(g): w for g, w in zip(t["gid"], t["win"])}
    act3hp = {int(g): h for g, h in zip(F["gid"][m][first], F["hp_in"][m][first])}
    extra3 = {int(g): (h, mh, feed) for g, h, mh, feed in q(
        """SELECT a.gid, arg_min(a.hp_in, a.floor), arg_min(a.max_hp, a.floor),
                  bool_or(h.gid IS NOT NULL)
           FROM d.fights a JOIN n t ON t.gid = a.gid AND t.took
           LEFT JOIN (SELECT DISTINCT gid FROM held WHERE item = 'c:Feed') h ON h.gid = a.gid
           WHERE a.act = 3 GROUP BY a.gid""").fetchall()}
    J["copies"] = len({int(g) for g, k in zip(S["gid"], S["n"]) if k > 1})
    J["payoff"], J["payoff_no_feed"] = [], []
    nofeed = np.array([not extra3[int(g)][2] for g in g3])
    for key, keep in (("payoff", np.ones(len(g3), bool)), ("payoff_no_feed", nofeed)):
        q1, q2 = np.percentile(dmg3[keep], [33.3, 66.7])
        for label, sel in ((f"{q1:.0f} or less", dmg3 <= q1), (f"{q1 + 1:.0f}-{q2:.0f}", (dmg3 > q1) & (dmg3 <= q2)),
                           (f"over {q2:.0f}", dmg3 > q2)):
            ids = g3[sel & keep]
            k = np.isin(lg, ids)
            J[key].append(dict(name=label, runs=len(ids), lost=ratio(ls[k], lc[k]),
                               win=ratio([wt[int(g)] for g in ids if int(g) in wt], [1 for g in ids if int(g) in wt]),
                               raw_win=float(np.mean([w3[int(g)] for g in ids if int(g) in w3])),
                               hp=float(np.mean([act3hp[int(g)] for g in ids])),
                               max_hp=float(np.mean([extra3[int(g)][1] for g in ids])),
                               hp_pct=float(np.mean([extra3[int(g)][0] / extra3[int(g)][1] for g in ids])),
                               feed=float(np.mean([extra3[int(g)][2] for g in ids]))))

    J["rate"] = rate
    json.dump(J, open(out, "w"), indent=1, default=float)
    print(json.dumps(J, default=lambda x: round(float(x), 4)))


if __name__ == "__main__":
    main(*sys.argv[1:4])
