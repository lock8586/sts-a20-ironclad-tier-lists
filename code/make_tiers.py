"""Every offer-based tier list, from offers.duckdb (build_offers.py).

    python make_tiers.py --db work/offers.duckdb --out images [--grey]
"""
import argparse

import duckdb

from build_offers import copies_sql, tiers_sql
from tierdraw import CREDIT, draw, tiers, unclear_note

COLORLESS = {"Apotheosis", "Bandage Up", "Blind", "Chrysalis", "Dark Shackles", "Deep Breath", "Discovery", "Dramatic Entrance",
             "Enlightenment", "Finesse", "Flash of Steel", "Forethought", "Good Instincts", "Hand of Greed", "Impatience",
             "Jack of All Trades", "Madness", "Magnetism", "Master of Strategy", "Mayhem", "Metamorphosis", "Mind Blast",
             "Panacea", "Panache", "Panic Button", "Purity", "Sadistic Nature", "Secret Technique", "Secret Weapon",
             "Swift Strike", "The Bomb", "Thinking Ahead", "Transmutation", "Trip", "Violence"}
# file name, title, source, kind, acts (0 = all)
LISTS = [("cards", "Card rewards", "reward", "card", (0, 1, 2, 3, 4)),
         ("boss-relics", "Boss relics", "boss", "relic", (0, 1, 2)),  # (no relic choice after the last boss)
         ("relic-drops", "Elite and chest relics", "drop", "relic", (0, 1, 2, 3, 4)),
         ("shop-cards", "Shop cards", "shop", "card", (0, 1, 2, 3, 4)),
         ("shop-only-relics", "Shop-only relics", "shop", "relic", (0, 1, 2, 3, 4)),
         ("shop-potions", "Shop potions", "shop", "potion", (0, 1, 2, 3, 4))]


def label(act):
    return (f"act{act}", f"Act {act}") if act else ("all", "All acts")


def offer_list(con, a, name, title, source, kind, act, only=None):
    rows = con.execute(tiers_sql(source, kind, act)).fetchall()
    items = [{"item": r[0], "extra": r[1], "take": r[2], "se": r[4]} for r in rows if only is None or r[0] in only]
    if len(items) < 3:
        return
    rare = []
    if source == "shop" and kind == "relic":  # relics do not repeat: a rarely bought one's number is mostly leftover bias
        rare = sorted((x for x in items if x["take"] < .10), key=lambda x: x["item"])
        items = [x for x in items if x["take"] >= .10]
    word = "bought" if source == "shop" else "taken"
    drawn = tiers(items, lambda x: (x["item"], f"{x['extra']:+.2f}  ·  {word} {100 * x['take']:.0f}%"), a.grey)
    if rare:
        drawn.append(("?", [(x["item"], f"bought {100 * x['take']:.0f}%", True) for x in rare]))
    tag, lab = label(act)
    extra = " (after Shield and Spear: only the Heart left)" if act == 4 and source != "shop" else ""
    draw(f"{a.out}/{name}-{tag}.jpg", f"{title} tier list: {lab}{extra}",
         "Extra Heart wins per 100 runs that were OFFERED it (0 = an average offer)." + ("  ? = bought too rarely to rate." if rare else ""),
         drawn, [f"Tiers are relative within this list. {unclear_note(a.grey)} Rarely taken items bunch at the bottom.", CREDIT])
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
    # relics sold nowhere but in shops (Membership Card, Orrery, ...): the shop relic lists cover only these
    shop_only = {r[0] for r in con.execute("SELECT DISTINCT item FROM relic_offers WHERE tier = 'shop'").fetchall()}
    for name, title, source, kind, acts in LISTS:
        for act in acts:
            offer_list(con, a, name, title, source, kind, act, only=shop_only if name == "shop-only-relics" else None)
    for act in range(5):
        offer_list(con, a, "colorless", "Colorless cards (shop)", "shop", "card", act, only=COLORLESS)
    if con.execute("SELECT count(*) FROM duckdb_tables() WHERE table_name = 'copy_offers'").fetchone()[0]:
        for act in range(5):
            copies_list(con, a, act)
