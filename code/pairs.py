"""Card + card pairs from random offers. X = a card offered on this screen (random). Y = a card the run was offered on an
EARLIER floor (random too). Synergy = how much more X's offer lowers losses in runs that had been offered Y, beyond X's
effect without Y scaled to the room left (loss rate with / without Y). Strata: act x room. Two halves of the games are kept
apart to check that a pair repeats. Needs about 2 GB of memory.

    python pairs.py --index index --db work/offers.duckdb --out images
"""
import argparse
from pathlib import Path

import duckdb
import numpy as np

from build_offers import tiers_sql
from tierdraw import CREDIT, draw

ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
ap.add_argument("--index", default="index")
ap.add_argument("--db", default="work/offers.duckdb")
ap.add_argument("--out", default="images")
a = ap.parse_args()

db = duckdb.connect(a.db, read_only=True)
take = {r[0]: r[2] for r in db.execute(tiers_sql("reward", "card")).fetchall()}
cards = sorted(take)
ci, NC = {n: i for i, n in enumerate(cards)}, len(cards)
con = duckdb.connect()
con.execute("SET threads=4; SET memory_limit='1500MB'")
ROOMS = {"MONSTER": 0, "ELITE": 1, "BOSS": 2}
KEYS = ("n11", "s11", "nh", "sh", "nx", "sx", "n", "s")
tot = {}  # (half, act, room) -> sums
parts = sorted((Path(a.index) / "card_rewards").glob("p*.parquet"))
for i in range(0, len(parts), 10):
    names = [p.name for p in parts[i:i + 10]]
    files = lambda t: "[" + ",".join(f"'{a.index}/{t}/{n}'" for n in names) + "]"
    g = con.execute(f"SELECT gid, heart_killed FROM read_parquet({files('games')})").fetchnumpy()
    lo = int(g["gid"].min())
    ng = int(g["gid"].max()) - lo + 1
    loss = np.zeros(ng, np.float32)
    loss[g["gid"] - lo] = ~np.asarray(g["heart_killed"], dtype=bool)
    con.execute(f"""CREATE OR REPLACE TEMP TABLE sc AS SELECT row_number() OVER () - 1 AS sid, gid, floor, act, room, offered
        FROM read_parquet({files('card_rewards')}) WHERE room IN ('MONSTER','ELITE','BOSS')""")
    S = con.execute("SELECT gid, floor, act, room FROM sc ORDER BY sid").fetchnumpy()
    flat = con.execute(r"""SELECT sid, regexp_replace(c, '\+[0-9]*$', '') AS c
        FROM (SELECT sid, unnest(offered) AS c FROM sc)""").fetchnumpy()
    rows = np.asarray(flat["sid"], np.int64)
    cols = np.fromiter((ci.get(n, -1) for n in flat["c"]), np.int64, len(rows))
    gid = np.asarray(S["gid"], np.int64) - lo
    floor = np.asarray(S["floor"], np.int16)
    act = np.asarray(S["act"], np.int8)
    room = np.fromiter((ROOMS.get(r, 3) for r in S["room"]), np.int8, len(gid))
    first = np.full((ng, NC), 255, np.uint8)  # floor each card was first offered to the game
    ok = cols >= 0
    np.minimum.at(first, (gid[rows[ok]], cols[ok]), floor[rows[ok]].astype(np.uint8))
    pos = np.empty(len(gid), np.int64)
    for k in ((x, rm, h) for x in (1, 2, 3) for rm in range(3) for h in (0, 1)):
        sel = np.nonzero((act == k[0]) & (room == k[1]) & ((gid + lo) % 2 == k[2]))[0]
        if len(sel) < 1000:
            continue
        pos.fill(-1)
        pos[sel] = np.arange(len(sel))
        X = np.zeros((len(sel), NC), np.float32)
        m = (pos[rows] >= 0) & ok
        X[pos[rows][m], cols[m]] = 1
        y = loss[gid[sel]]
        H = (first[gid[sel]] < floor[sel, None]).astype(np.float32)
        Xy = X * y[:, None]
        t = tot.setdefault((k[2], k[0], k[1]), dict.fromkeys(KEYS, 0.0))
        for key, val in zip(KEYS, (X.T @ H, Xy.T @ H, H.sum(0, dtype=np.float64), y @ H, X.sum(0, dtype=np.float64),
                                   Xy.sum(0, dtype=np.float64), len(sel), float(y.sum(dtype=np.float64)))):
            t[key] = t[key] + np.asarray(val, dtype=np.float64)
    print("parts", i + len(names), flush=True)


def estimate(halves):
    """(synergy in win points, its variance) per X x Y, per offer (not yet divided by take rates)."""
    num = den = var = 0.0
    for act_room in {k[1:] for k in tot}:
        t = dict.fromkeys(KEYS, 0.0)
        for h in halves:
            for key, v in tot.get((h, *act_room), {}).items():
                t[key] = t[key] + v
        n11, s11 = t["n11"], t["s11"]
        n10, s10 = t["nh"][None, :] - n11, t["sh"][None, :] - s11  # had Y, X not offered
        n01, s01 = t["nx"][:, None] - n11, t["sx"][:, None] - s11  # no Y, X offered
        n00 = (t["n"] - t["nh"])[None, :] - n01
        s00 = (t["s"] - t["sh"])[None, :] - s01
        with np.errstate(all="ignore"):
            p11, p10, p01, p00 = s11 / n11, s10 / n10, s01 / n01, s00 / n00
            k = p10 / p00  # room left with Y relative to without
            syn = (p10 - p11) - (p00 - p01) * k
            v = p10 * (1 - p10) * (1 / n11 + 1 / n10) + k * k * p00 * (1 - p00) * (1 / n01 + 1 / n00)
            w = n11 * n10 / (n11 + n10)
        good = (n11 >= 50) & (n10 >= 50) & (n01 >= 50) & (n00 >= 50) & np.isfinite(syn) & np.isfinite(v)
        w = np.where(good, w, 0.0)
        num += w * np.where(good, syn, 0)
        var += w * w * np.where(good, v, 0)
        den += w
    with np.errstate(all="ignore"):
        return 100 * num / den, 1e4 * var / den ** 2


ests = [estimate(h) for h in ((0, 1), (0,), (1,))]
pairs = {}
for i, x in enumerate(cards):
    for j, y in enumerate(cards):
        if x == y or take[x] < 0.4 or take[y] < 0.4:
            continue
        d = take[x] * take[y]  # per run that takes BOTH
        vals = [(e[0][i, j] / d, e[1][i, j] / d ** 2) for e in ests]
        if all(np.isfinite(v[0]) and v[1] > 0 for v in vals):
            pairs.setdefault(tuple(sorted([x, y])), []).append(vals)
out = []
for pair, both in pairs.items():  # both orders (X after Y, Y after X), weighted by precision
    comb = []
    for k in range(3):
        w = np.array([1 / d[k][1] for d in both])
        comb.append((float((w @ [d[k][0] for d in both]) / w.sum()), float(1 / w.sum())))
    syn, se, h0, h1 = comb[0][0], comb[0][1] ** 0.5, comb[1][0], comb[2][0]
    if abs(syn / se) >= 4 and h0 * h1 > 0:  # clearly non-zero, same sign in both halves
        out.append((syn, pair))
out.sort(reverse=True)
chip = lambda p: (f"{p[1][0]} + {p[1][1]}", f"{p[0]:+.2f} beyond the two alone", False)
good, bad = [p for p in out if p[0] > 0], [p for p in out if p[0] < 0]
rows = [(t, [chip(p) for p in good[lo:hi]]) for t, lo, hi in (("S", 0, 8), ("A", 8, 20), ("B", 20, 36))]
rows.append(("BAD", [chip(p) for p in bad[::-1][:12]]))
draw(f"{a.out}/pairs-card-card.jpg", "Best pairs: Card + card", "Extra Heart wins per 100 from having BOTH, on top of what each does alone.",
     [r for r in rows if r[1]], ["Only pairs that are clearly non-zero and agree between two halves of the games. BAD = together they add less than the two do separately.", CREDIT], chip_w=312)
print(len(out), "clear pairs; top:", [(p[1], round(p[0], 2)) for p in out[:3]])
