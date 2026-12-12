"""Every offer-based tier list, from offers.duckdb (build_offers.py).

    python make_tiers.py --db work/offers.duckdb --out images [--grey]
"""
import argparse

import duckdb

from build_offers import copies_sql, tiers_sql
from tierdraw import CREDIT, draw, tiers, unclear_note

UNCOMMON = ["Bandage Up", "Blind", "Dark Shackles", "Deep Breath", "Discovery", "Dramatic Entrance", "Enlightenment", "Finesse",
            "Flash of Steel", "Forethought", "Good Instincts", "Impatience", "Jack of All Trades", "Madness", "Mind Blast",
            "Panacea", "Panic Button", "Purity", "Swift Strike", "Trip"]
RARE = ["Apotheosis", "Chrysalis", "Hand of Greed", "Magnetism", "Master of Strategy", "Mayhem", "Metamorphosis", "Panache",
        "Sadistic Nature", "Secret Technique", "Secret Weapon", "The Bomb", "Thinking Ahead", "Transmutation", "Violence"]
COLORLESS = set(UNCOMMON + RARE)  # (they have their own list: colorless.py)
# file name, title, source, kind, acts (0 = all)
LISTS = [("cards", "Card rewards", "reward", "card", (0, 1, 2, 3, 4)),
         ("boss-relics", "Boss relics", "boss", "relic", (0, 1, 2)),  # (no relic choice after the last boss)
         ("relic-drops", "Elite and chest relics", "drop", "relic", (0, 1, 2, 3, 4)),
         ("shop-cards", "Shop cards", "shop", "card", (0, 1, 2, 3, 4)),
         ("shop-potions", "Shop potions", "shop", "potion", (0, 1, 2, 3, 4))]


def label(act):
    return (f"act{act}", f"Act {act}") if act else ("all", "All acts")


def offer_list(con, a, name, title, source, kind, act):
    rows = con.execute(tiers_sql(source, kind, act)).fetchall()
    items = [{"item": r[0], "extra": r[1], "take": r[2], "se": r[4]} for r in rows]
    if len(items) < 3:
        return
    word = "bought" if source == "shop" else "taken"
    skip = []
    if source == "shop" and kind == "card":  # class cards only; those bought under 10% of the time are not tiered
        items = [x for x in items if x["item"] not in COLORLESS]
        skip = sorted((x for x in items if x["take"] < .10), key=lambda x: x["item"])
        items = [x for x in items if x["take"] >= .10]
    drawn = tiers(items, lambda x: (x["item"], f"{x['extra']:+.2f}  ·  {word} {100 * x['take']:.0f}%"), a.grey)
    notes = [f"Tiers are relative within this list. {unclear_note(a.grey)} Rarely taken items bunch at the bottom.", CREDIT]
    if skip:
        drawn.append(("Skip", [(x["item"], f"bought {100 * x['take']:.0f}%", True) for x in skip]))
        notes = ["Skip: the AI buys these in shops under 10% of the time. That is its judgment, not a measured win rate.",
                 f"Tiers are relative within this list. {unclear_note(a.grey)} Colorless cards have their own list.", CREDIT]
    tag, lab = label(act)
    extra = " (after Shield and Spear: only the Heart left)" if act == 4 and source != "shop" else ""
    draw(f"{a.out}/{name}-{tag}.jpg", f"{title} tier list: {lab}{extra}",
         "Extra Heart wins per 100 runs that were OFFERED it (0 = an average " + ("shop card" if skip else "offer") + ").",
         drawn, notes)
    print(f"{name}-{tag}: {len(items)} items")


def copies_list(con, a, act):
    by = {}
    for item, k, extra, se, _take, _n in con.execute(copies_sql(act)).fetchall():
        by.setdefault(item, {})[k] = (extra, se)
    rows = {t: [] for t in ("3+", "2", "1", "0", "?")}
    for card, v in sorted(by.items(), key=lambda x: -x[1].get(0, (-9, 0))[0]):
        if 0 not in v:
            continue
        clear = lambda k: k in v and v[k][0] > 2 * v[k][1]
        good = next((k for k in range(3) if not clear(k)), 3)
        row = ("3+" if good == 3 else str(good)) if good else ("0" if v[0][0] < -2 * v[0][1] else "?")
        num = lambda k: "–" if k not in v else (f"{v[k][0]:+.2f}" if abs(v[k][0]) > 2 * v[k][1] else f"({v[k][0]:+.2f})")
        rows[row].append((card, "  ·  ".join(num(k) for k in range(3)), row == "?"))
    tag, lab = label(act)
    extra = " (after Shield and Spear: only the Heart left)" if act == 4 else ""
    draw(f"{a.out}/copies-{tag}.jpg", f"How many copies? {lab}{extra}",
         "Row = how many copies are clearly better than an average offer. Numbers: 1st copy · 2nd copy · 3rd or later.",
         [(t, rows[t]) for t in rows if rows[t]],
         ["Extra Heart wins per 100 runs offered that copy, among runs already holding the same number. (brackets) = too close to zero to tell; – = too rare to measure.",
          "A minus means worse than an average card offer, not that taking it loses games. 0 row: even the 1st copy is below average. ? row: can't tell.",
          "Upgraded and plain copies count together. " + CREDIT], chip_w=232)
    print(f"copies-{tag}: {sum(map(len, rows.values()))} cards")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--db", default="work/offers.duckdb")
    ap.add_argument("--out", default="images")
    ap.add_argument("--grey", action="store_true", help="grey out unclear items in place instead of moving them to C")
    a = ap.parse_args()
    con = duckdb.connect(a.db, read_only=True)
    for name, title, source, kind, acts in LISTS:
        for act in acts:
            offer_list(con, a, name, title, source, kind, act)
    if con.execute("SELECT count(*) FROM duckdb_tables() WHERE table_name = 'copy_offers'").fetchone()[0]:
        for act in range(5):
            copies_list(con, a, act)
