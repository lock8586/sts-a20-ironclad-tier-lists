"""Colorless card tier lists (shop), with Situational and Skip rows.

S to F: extra Heart wins per 100 runs whose shop OFFERED the card, for cards bought at least 10% of the time. The rest are
"Situational" if one purchase clearly adds wins: (offered X - empty slot) / buy rate, counting only shops where the run
could afford it, and only if at least 3% of those offers were bought (below that, noise is multiplied too much). A shop has
one uncommon and one rare colorless slot, so cards are compared within their slot, and the never-bought cards of that slot
stand in for the empty slot. Everything else is "Skip": the AI almost never buys it.

    python colorless.py --index index --db work/offers.duckdb --out images
"""
import argparse

import duckdb
import numpy as np

from build_offers import tiers_sql
from tierdraw import CREDIT, draw, tiers, unclear_note

UNCOMMON = ["Bandage Up", "Blind", "Dark Shackles", "Deep Breath", "Discovery", "Dramatic Entrance", "Enlightenment", "Finesse",
            "Flash of Steel", "Forethought", "Good Instincts", "Impatience", "Jack of All Trades", "Madness", "Mind Blast",
            "Panacea", "Panic Button", "Purity", "Swift Strike", "Trip"]
RARE = ["Apotheosis", "Chrysalis", "Hand of Greed", "Magnetism", "Master of Strategy", "Mayhem", "Metamorphosis", "Panache",
        "Sadistic Nature", "Secret Technique", "Secret Weapon", "The Bomb", "Thinking Ahead", "Transmutation", "Violence"]
ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
ap.add_argument("--index", default="index")
ap.add_argument("--db", default="work/offers.duckdb")
ap.add_argument("--out", default="images")
ap.add_argument("--grey", action="store_true")
a = ap.parse_args()

db = duckdb.connect(a.db, read_only=True)
con = duckdb.connect()
con.execute("SET threads=4; SET memory_limit='1500MB'")
con.execute("CREATE TEMP TABLE r(item VARCHAR, slot VARCHAR)")
con.executemany("INSERT INTO r VALUES (?, ?)", [(n, "uncommon") for n in UNCOMMON] + [(n, "rare") for n in RARE])
con.execute(rf"""CREATE TEMP TABLE cell AS SELECT s.act, s.floor, least(s.gold_on_entry // 50, 12) AS gb, r.slot, r.item,
        count(*) AS n, sum(g.heart_killed::INT) AS y, count(*) FILTER (s.bought) AS b
    FROM '{a.index}/shop_items/*.parquet' s JOIN r ON r.item = regexp_replace(s.item, '\+[0-9]*$', '')
    JOIN '{a.index}/games/*.parquet' g USING (gid) WHERE s.item_type = 'card' AND s.affordable GROUP BY ALL""")


def affordable_offer(act):
    """item -> (slot, extra wins per 100 offered vs its slot, standard error, buy rate) where the run could afford it."""
    where = f"WHERE act = {act}" if act else ""
    rows = con.execute(f"""WITH cc AS (SELECT * FROM cell {where}),
        t AS (SELECT act, floor, gb, slot, sum(n) AS tn, sum(y) AS ty FROM cc GROUP BY ALL),
        j AS (SELECT item, slot, n AS n1, y AS y1, tn - n AS n0, ty - y AS y0, b FROM cc JOIN t USING (act, floor, gb, slot)),
        w AS (SELECT *, n1 * n0 / (n1 + n0) AS w, (y0 + y1) / (n0 + n1) AS p FROM j WHERE n0 > 0)
        SELECT item, slot, 100 * sum(w * (y1 / n1 - y0 / n0)) / sum(w),
               100 * sqrt(sum(w * w * p * (1 - p) * (1 / n1 + 1 / n0))) / sum(w), sum(b) / sum(n1)
        FROM w GROUP BY item, slot""").fetchall()
    return {r[0]: (r[1], float(r[2]), float(r[3]), float(r[4])) for r in rows}


for act in range(5):
    rows = db.execute(tiers_sql("shop", "card", act)).fetchall()
    items = [{"item": r[0], "extra": r[1], "take": r[2], "se": r[4]} for r in rows if r[0] in UNCOMMON + RARE]
    aff = affordable_offer(act)
    empty = {}
    for slot in ("uncommon", "rare"):
        never = [v for v in aff.values() if v[0] == slot and v[3] < .001]
        empty[slot] = (np.mean([v[1] for v in never]), np.sqrt(sum(v[2] ** 2 for v in never)) / len(never))
    adds = {}
    for x in items:
        slot, e, se, rate = aff[x["item"]]
        base, bse = empty[slot]
        if x["take"] < .10 and rate >= .03 and (e - base) > 2 * np.hypot(se, bse):
            adds[x["item"]] = (e - base) / rate
    bought = lambda x: f"bought {100 * x['take']:.0f}%"
    drawn = tiers([x for x in items if x["take"] >= .10], lambda x: (x["item"], f"{x['extra']:+.2f}  ·  {bought(x)}"), a.grey)
    situ = sorted((x for x in items if x["item"] in adds), key=lambda x: -adds[x["item"]])
    rest = sorted((x for x in items if x["take"] < .10 and x["item"] not in adds), key=lambda x: x["item"])
    if situ:
        drawn.append(("Situ-\national", [(x["item"], f"{bought(x)}  ·  {adds[x['item']]:+.1f} if bought", False) for x in situ]))
    if rest:
        drawn.append(("Skip", [(x["item"], bought(x), True) for x in rest]))
    tag, lab = (f"act{act}", f"Act {act}") if act else ("all", "All acts")
    draw(f"{a.out}/colorless-{tag}.jpg", f"Colorless cards (shop) tier list: {lab}",
         "Extra Heart wins per 100 runs that were OFFERED it (0 = an average shop card).", drawn,
         ["Situational: bought under 10% of the time, but clearly adds wins when the AI does buy it (\"if bought\": compared with an empty shop slot).",
          "Skip: the AI buys these under 10% of the time. That is its judgment, not a measured win rate.",
          f"Tiers are relative within this list. {unclear_note(a.grey)}", CREDIT], chip_w=196)
    print(f"{tag}: rated {sum(x['take'] >= .10 for x in items)} | situational {[(n, round(float(v), 2)) for n, v in adds.items()]} | skip {len(rest)}")
