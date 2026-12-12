"""Shop-only relic tier lists (the relics sold nowhere else), with a Situational row.

S to F: extra Heart wins per 100 runs OFFERED the relic, as in the other lists. A relic bought under 10% of the time is not
given a tier. It is "Situational" if one purchase clearly adds wins: (offered X - empty slot) / buy rate, counting only
shops where the run could afford it, and only if at least 3% of those were bought. The relics the AI never buys stand in for the empty slot. Otherwise: "Skip".

    python shop_relics.py --index index --db work/offers.duckdb --out images
"""
import argparse

import duckdb
import numpy as np

from build_offers import tiers_sql
from tierdraw import CREDIT, draw, tiers, unclear_note

ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
ap.add_argument("--index", default="index")
ap.add_argument("--db", default="work/offers.duckdb")
ap.add_argument("--out", default="images")
ap.add_argument("--grey", action="store_true")
a = ap.parse_args()

db = duckdb.connect(a.db, read_only=True)
names = sorted(r[0] for r in db.execute("SELECT DISTINCT item FROM relic_offers WHERE tier = 'shop'").fetchall())
quote = lambda n: "'" + n.replace("'", "''") + "'"
con = duckdb.connect()
con.execute("SET threads=4; SET memory_limit='1500MB'")
con.execute(f"""CREATE TEMP TABLE s AS SELECT gid, floor, act, item, bought, affordable, least(gold_on_entry // 50, 12) AS gb
    FROM '{a.index}/shop_items/*.parquet' WHERE item_type = 'relic' AND item IN ({",".join(map(quote, names))})""")
# k = shop-only relics this run had been shown before (they never repeat)
con.execute(f"""CREATE TEMP TABLE sc AS SELECT s.*, g.heart_killed::INT AS y,
        row_number() OVER (PARTITION BY s.gid ORDER BY s.floor) - 1 AS k
    FROM s JOIN '{a.index}/games/*.parquet' g USING (gid)""")


def affordable_offer(act):
    """item -> (extra wins per 100 offered, its standard error, buy rate), in shops where the run could afford the relic."""
    out = {}
    for n in names:
        rows = con.execute(f"""WITH had AS (SELECT gid, min(floor) AS f FROM s WHERE item = {quote(n)} GROUP BY gid),
            t AS (SELECT floor, gb, k, y, item = {quote(n)} AS isx, bought FROM sc LEFT JOIN had USING (gid)
                  WHERE (had.f IS NULL OR sc.floor <= had.f) AND affordable{f" AND act = {act}" if act else ""})
            SELECT count(*) FILTER (isx), sum(y) FILTER (isx), count(*) FILTER (NOT isx), sum(y) FILTER (NOT isx),
                   count(*) FILTER (isx AND bought) FROM t GROUP BY floor, gb, k""").fetchall()
        v = np.array([[x or 0 for x in r] for r in rows], float)
        bought, offered = v[:, 4].sum(), v[:, 0].sum()
        v = v[(v[:, 0] > 0) & (v[:, 2] > 0)]
        n1, y1, n0, y0 = v[:, 0], v[:, 1], v[:, 2], v[:, 3]
        w = n1 * n0 / (n1 + n0)
        p = (y0 + y1) / (n0 + n1)
        out[n] = (100 * (w * (y1 / n1 - y0 / n0)).sum() / w.sum(),
                  100 * np.sqrt((w * w * p * (1 - p) * (1 / n1 + 1 / n0)).sum()) / w.sum(), bought / offered)
    return out


for act in range(5):
    rows = db.execute(tiers_sql("shop", "relic", act)).fetchall()
    items = [{"item": r[0], "extra": r[1], "take": r[2], "se": r[4]} for r in rows if r[0] in names]
    aff = affordable_offer(act)
    never = [n for n in names if aff[n][2] < .001]
    base = np.mean([aff[n][0] for n in never])
    bse = np.sqrt(sum(aff[n][1] ** 2 for n in never)) / len(never)
    rare = [x for x in items if x["take"] < .10]
    adds = {}
    for x in rare:
        e, se, rate = aff[x["item"]]
        if rate >= .03 and (e - base) > 2 * np.hypot(se, bse):
            adds[x["item"]] = (e - base) / rate
    bought = lambda x: f"bought {100 * x['take']:.0f}%"
    drawn = tiers([x for x in items if x["take"] >= .10], lambda x: (x["item"], f"{x['extra']:+.2f}  ·  {bought(x)}"), a.grey)
    situ = sorted((x for x in rare if x["item"] in adds), key=lambda x: -adds[x["item"]])
    rest = sorted((x for x in rare if x["item"] not in adds), key=lambda x: x["item"])
    if situ:
        drawn.append(("Situ-\national", [(x["item"], f"{bought(x)}  ·  {adds[x['item']]:+.1f} if bought", False) for x in situ]))
    if rest:
        drawn.append(("Skip", [(x["item"], bought(x), True) for x in rest]))
    tag, lab = (f"act{act}", f"Act {act}") if act else ("all", "All acts")
    draw(f"{a.out}/shop-only-relics-{tag}.jpg", f"Shop-only relics tier list: {lab}",
         "Extra Heart wins per 100 runs that were OFFERED it (0 = an average offer).", drawn,
         ["Situational: bought under 10% of the time, but clearly adds wins when the AI does buy it (\"if bought\": compared with an empty shop slot).",
          "Skip: the AI buys these under 10% of the time. That is its judgment, not a measured win rate.",
          f"Tiers are relative within this list. {unclear_note(a.grey)}", CREDIT], chip_w=196)
    print(f"{tag}: situational {[(n, round(float(v), 2)) for n, v in adds.items()]} | empty slot {never} {base:+.3f}")
