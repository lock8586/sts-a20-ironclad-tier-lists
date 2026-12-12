"""Event tier list. Which event you run into is random: compare runs that got event X with runs that got another event at
the same act, floor, HP band, gold band (edges = entry prices) and number of events of X's pool already seen, counting only
screens where X was still possible (events do not repeat; shrines only across acts). Act 4 has no events.

    python events.py --index index --out images [--grey]
"""
import argparse
from collections import defaultdict
from pathlib import Path

import duckdb
import numpy as np

from tierdraw import CREDIT, draw, tiers, unclear_note

ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
ap.add_argument("--index", default="index")
ap.add_argument("--out", default="images")
ap.add_argument("--grey", action="store_true")
a = ap.parse_args()

SHRINES = ["Match and Keep!", "Golden Shrine", "Transmogrifier", "Purifier", "Upgrade Shrine", "Wheel of Change"]
SPECIAL = ["Ominous Forge", "Bonfire Spirits", "Designer In-Spire", "Duplicator", "Face Trader", "The Divine Fountain",
           "Knowing Skull", "Lab", "N'loth", "A Note For Yourself", "Secret Portal", "The Joust", "We Meet Again!", "The Woman in Blue"]
NEEDS = {"The Moai Head", "The Divine Fountain", "N'loth", "Knowing Skull", "Secret Portal"}  # entry rules not matched on
q = lambda xs: "(" + ",".join("'" + x.replace("'", "''") + "'" for x in xs) + ")"
con = duckdb.connect()
con.execute("set threads=4; set memory_limit='1500MB'")
KEY = "act, floor, hpb, goldb, pool, seen"
sc_t, gone_t, off_t = defaultdict(lambda: np.zeros(2)), defaultdict(lambda: np.zeros(2)), defaultdict(lambda: np.zeros(3))
repeats = offers = 0
parts = sorted((Path(a.index) / "events").glob("p*.parquet"))
for i in range(0, len(parts), 25):
    names = [p.name for p in parts[i:i + 25]]
    files = lambda t: "[" + ",".join(f"'{a.index}/{t}/{n}'" for n in names) + "]"
    con.execute(f"""create or replace temp table e as select e.gid, e.floor, e.act, e.event, e.deck_size, g.heart_killed::int y,
        case when e.hp*2 <= e.max_hp then 0 when e.hp*4 <= e.max_hp*3 then 1 else 2 end hpb,
        case when e.gold<35 then 0 when e.gold<50 then 1 when e.gold<75 then 2 when e.gold<150 then 3 when e.gold<300 then 4 else 5 end goldb,
        case when event in {q(SHRINES)} then 'shrine' when event in {q(SPECIAL)} then 'special' else 'act' end pool
      from read_parquet({files('events')}) e join read_parquet({files('games')}) g using (gid)
      where e.seq = 0 and e.floor > 0 and e.event <> 'Spire Heart'""")
    # what each screen had seen: shrines come back in a new act
    con.execute("""create or replace temp table had as select s.gid, s.floor, e.event, e.pool from e s join e
        on e.gid = s.gid and e.floor < s.floor and (e.pool <> 'shrine' or e.act = s.act)""")
    con.execute("""create or replace temp table sc as select e.gid, e.floor, e.act, e.hpb, e.goldb, e.y, p.pool,
        least(count(h.event), 15) seen from e cross join (select distinct pool from e) p
        left join had h on h.gid = e.gid and h.floor = e.floor and h.pool = p.pool group by all""")
    for r in con.execute(f"select {KEY}, count(*), sum(y) from sc group by all").fetchall():
        sc_t[r[:6]] += r[6:]
    for r in con.execute(f"""select {KEY}, h.event, count(*), sum(y) from sc join had h using (gid, floor, pool) group by all""").fetchall():
        gone_t[r[:7]] += r[7:]
    for r in con.execute(f"""select {', '.join('sc.' + k for k in KEY.split(', '))}, e.event, count(*), sum(sc.y), sum(e.deck_size)
        from e join sc on sc.gid = e.gid and sc.floor = e.floor and sc.pool = e.pool group by all""").fetchall():
        off_t[r[:7]] += r[7:]
    hit, total = con.execute("""select count(h.event), count(*) from e left join (select distinct gid, floor, event from had) h
        using (gid, floor, event)""").fetchone()
    repeats += hit
    offers += total
    print("parts", i + len(names), flush=True)
print("offered although already seen:", repeats, "of", offers)
for act in (0, 1, 2, 3):
    acc = defaultdict(lambda: [0.0, 0.0, 0.0, 0])
    for k, (n1, y1, _) in off_t.items():
        if act and k[0] != act:
            continue
        s, g = sc_t[k[:6]], gone_t.get(k, (0, 0))
        n0, y0 = s[0] - g[0] - n1, s[1] - g[1] - y1
        if n0 <= 0:
            continue
        w = n1 * n0 / (n1 + n0)
        p = (y0 + y1) / (n0 + n1)
        v = acc[k[6]]
        v[0] += w * (y1 / n1 - y0 / n0)
        v[1] += w
        v[2] += w * w * p * (1 - p) * (1 / n1 + 1 / n0)
        v[3] += int(n1)
    rows = [{"item": e, "extra": 100 * v[0] / v[1], "se": 100 * v[2] ** .5 / v[1], "offers": v[3], "needs": e in NEEDS}
            for e, v in acc.items() if v[3] >= 3000]
    tag, lab = (f"act{act}", f"Act {act}") if act else ("all", "All acts")
    draw(f"{a.out}/events-{tag}.jpg", f"Event tier list: {lab}",
         "Extra Heart wins per 100 runs that GOT this event instead of another one (0 = an average event).",
         tiers(rows, lambda x: (x["item"] + (" *" if x["needs"] else ""), f"{x['extra']:+.2f}  ·  seen {x['offers'] / 1000:,.0f}k"), a.grey),
         ["How the AI plays each event. Only compared with runs that could still have got it, at the same floor, gold and HP.",
          "* has an entry requirement that is not matched on (curse, relics, HP or time), so trust it less. " + unclear_note(a.grey), CREDIT],
         chip_w=216)
    print(f"events-{tag}: {len(rows)} events")
