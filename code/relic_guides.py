"""Writes one markdown guide per relic, plus relics/README.md (the tier-sorted index).

    python relic_guides.py --db work/offers.duckdb --work work/relics --card-work work/guides --cards <repo>/cards --out relics

--db from build_offers.py (build, pool, merge); --work from relic_extract.py; --card-work from extract.py (the card
guides' sums: how each card does while a relic is held); --cards is the folder of card guides, for links.
Needs duckdb + numpy.
"""
from __future__ import annotations

import argparse
import pickle
from collections import defaultdict
from pathlib import Path

import duckdb
import numpy as np

import card_guides
from build_offers import tiers_sql
from guidelib import STARTERS, TIER_ORDER, num, signed, slug, table, tiers

BOSSES = card_guides.BOSSES
MIN_SYN, Z_SYN = 20000, 4.0
SOURCE_NAME = {"boss": "Boss relic", "drop": "Elite or chest", "shop": "Shop"}
FLOORS = [(1, 8), (9, 16), (17, 25), (26, 33), (34, 42), (43, 60)]
GOLD = [("under 150", "gold_band <= 1"), ("150-224", "gold_band = 2"), ("225-299", "gold_band = 3"), ("300 or more", "gold_band >= 4")]
STARTING = "Burning Blood"
HEAD = "[All relic guides](README.md) · A20 Ironclad · played by an AI, not a human"


# ---- ratings ----

def rated(con, source: str, act: int = 0, where: str = "") -> dict[str, dict]:
    """item -> {extra, take, offered, se} in one source's list (METHOD.md: only runs still able to be offered it)."""
    sql = tiers_sql(source, "relic", act)
    if where:
        w = f"source = '{source}' AND kind = 'relic'"
        sql = sql.replace(w, f"{w} AND {where}")
    return {r[0]: dict(item=r[0], extra=r[1], take=r[2], offered=r[3], se=r[4]) for r in con.execute(sql).fetchall()}


def affordable(shop: dict, names: list, act: int) -> dict[str, tuple]:
    """shop_relics.py: item -> (extra wins per 100 offered, se, buy rate), in shops where the run could afford it."""
    cells = defaultdict(lambda: np.zeros(5))
    for (item, a, floor, gb, k), v in shop.items():
        if not act or a == act:
            cells[item, floor, gb, k] += v
    out = {}
    for n in names:
        v = np.array([x for key, x in cells.items() if key[0] == n])
        if not len(v):
            continue
        offered, bought = v[:, 0].sum(), v[:, 4].sum()
        v = v[(v[:, 0] > 0) & (v[:, 2] > 0)]
        n1, y1, n0, y0 = v[:, 0], v[:, 1], v[:, 2], v[:, 3]
        w = n1 * n0 / (n1 + n0)
        p = (y0 + y1) / (n0 + n1)
        out[n] = (100 * (w * (y1 / n1 - y0 / n0)).sum() / w.sum(),
                  100 * np.sqrt((w * w * p * (1 - p) * (1 / n1 + 1 / n0)).sum()) / w.sum(), bought / offered)
    return out


def list_tiers(rows: dict, source: str, shop: dict, only: list, act: int) -> dict[str, str]:
    """The tier letters of one list, as in the images (shop: shop-only relics, with Situational and Skip)."""
    if len(rows) < 3:
        return {}
    if source != "shop":
        return tiers(list(rows.values()))
    items = [rows[n] for n in only if n in rows]
    out = tiers([x for x in items if x["take"] >= .10])
    aff = affordable(shop, only, act)
    never = [n for n in aff if aff[n][2] < .001]
    base = np.mean([aff[n][0] for n in never])
    bse = np.sqrt(sum(aff[n][1] ** 2 for n in never)) / len(never)
    for x in items:
        if x["take"] < .10:
            e, se, rate = aff[x["item"]]
            out[x["item"]] = "Situational" if rate >= .03 and (e - base) > 2 * np.hypot(se, bse) else "Skip"
            if out[x["item"]] == "Situational":
                x["if_bought"] = (e - base) / rate
    return out


# ---- relic_extract.py's sums ----

def load(folder: str) -> dict:
    halves, boss = [{}, {}], {}
    rows = {k: defaultdict(lambda: 0) for k in ("gave", "took", "held", "visits", "had", "shop")}
    files = sorted(Path(folder).glob("r*.pkl"))
    if not files:
        raise SystemExit(f"no relic_extract.py output in {folder}")

    def into(tot, part):
        for k, v in part.items():
            if k not in tot:
                tot[k] = {a: b.astype(np.float64) for a, b in v.items()}
            else:
                for a, b in v.items():
                    tot[k][a] += b

    for f in files:
        d = pickle.loads(f.read_bytes())
        into(halves[d["chunk"] % 2], d["syn"])
        into(boss, d["boss"])
        for k in rows:
            for r in d[k]:
                if k in ("visits", "had"):
                    rows[k][r[0]] += r[1]
                elif k == "shop":
                    rows[k][r[:5]] += np.array(r[5:], float)
                else:
                    rows[k][r[0], r[1]] += r[2]
    return dict(cards=d["cards"], relics=d["relics"], tier=d["tier"], halves=halves, boss=boss, files=len(files), **rows)


def held_effects(strata: list[dict]) -> dict:
    """Effect of offering X (win points) among screens whose run held Y and those whose run did not: NX x NY arrays."""
    acc = {g: [np.float64(0)] * 5 for g in "yn"}  # (numpy, so an empty half divides to nan)
    for t in strata:
        cells = {"y": (t["oh"], t["soh"], t["nh"] - t["oh"], t["sh"] - t["soh"])}
        n1, s1 = t["o"][:, None] - t["oh"], t["so"][:, None] - t["soh"]
        cells["n"] = (n1, s1, (t["n"][:, None] - t["nh"]) - n1, (t["s"][:, None] - t["sh"]) - s1)
        for g, (a1, b1, a0, b0) in cells.items():
            with np.errstate(all="ignore"):
                ok = (a1 > 0) & (a0 > 0)
                w = np.where(ok, a1 * a0 / (a1 + a0), 0)
                p = np.where(ok, (b1 + b0) / (a1 + a0), 0)
                diff = np.where(ok, b1 / a1 - b0 / a0, 0)
                var = np.where(ok, w * w * p * (1 - p) * (1 / a1 + 1 / a0), 0)
                loss = np.where(ok, w * (1 - b0 / a0), 0)
            for i, v in enumerate((w * diff, w, var, loss, np.where(ok, a1, 0))):
                acc[g][i] = acc[g][i] + v
    out = {}
    for g, a in acc.items():
        with np.errstate(all="ignore"):
            out[g] = dict(extra=100 * a[0] / a[1], var=1e4 * a[2] / a[1] ** 2, loss=a[3] / a[1], n=a[4])
    return out


def synergies(work: dict, source: str, pool: str) -> dict:
    """The value of being offered X, split by what was held. Rows: the pool's relics; columns: cards then relics."""
    groups = [[v for k, v in half.items() if k[:2] == (source, pool)] for half in work["halves"]]
    full, h0, h1 = held_effects(groups[0] + groups[1]), held_effects(groups[0]), held_effects(groups[1])

    def diff(e):
        with np.errstate(all="ignore"):
            k = e["y"]["loss"] / e["n"]["loss"]  # holders of a strong item lose less, so there is less left to gain
            return e["y"]["extra"] - k * e["n"]["extra"], e["y"]["var"] + k * k * e["n"]["var"]

    d, v = diff(full)
    with np.errstate(all="ignore"):
        z = d / np.sqrt(v)
        clear = (np.abs(z) >= Z_SYN) & (diff(h0)[0] * diff(h1)[0] > 0) & (full["y"]["n"] >= MIN_SYN) & (full["n"]["n"] >= MIN_SYN)
    takes = {k: sum(t[k] for g in groups for t in g) for k in ("t", "o", "th", "oh")}
    with np.errstate(all="ignore"):
        take_y = takes["th"] / takes["oh"]
        take_n = (takes["t"][:, None] - takes["th"]) / (takes["o"][:, None] - takes["oh"])
    return dict(d=d, dv=v, clear=clear, y=full["y"], n=full["n"], take_y=take_y, take_n=take_n)


def boss_effects(work: dict, source: str, pool: str) -> dict:
    """(act, boss) -> arrays over the pool's relics: HP saved and deaths avoided per OFFER (with se), take rate, offers."""
    groups = defaultdict(list)
    for (s, t, act, enc, _), v in work["boss"].items():
        if (s, t) == (source, pool):
            groups[act, enc].append(v)
    out = {}
    for key, strata in groups.items():
        acc = [0.0] * 7
        for t in strata:
            n1, n0 = t["o"], t["n"] - t["o"]
            with np.errstate(all="ignore"):
                ok = (n1 > 0) & (n0 > 0)
                w = np.where(ok, n1 * n0 / (n1 + n0), 0)
                inv = np.where(ok, 1 / n1 + 1 / n0, 0)
                var_hp = np.where(ok, np.maximum(t["q"] / t["n"] - (t["s"] / t["n"]) ** 2, 0), 0)
                p = np.where(ok, t["d"] / t["n"], 0)
                hp = np.where(ok, t["so"] / n1 - (t["s"] - t["so"]) / n0, 0)
                dd = np.where(ok, t["do"] / n1 - (t["d"] - t["do"]) / n0, 0)
            for i, v in enumerate((w, w * hp, w * w * var_hp * inv, w * dd, w * w * p * (1 - p) * inv,
                                   np.where(ok, n1, 0), t["t"])):
                acc[i] = acc[i] + v
        w, hp, vhp, dd, vdd, n1, tx = acc
        with np.errstate(all="ignore"):
            out[key] = dict(hp=-hp / w, hp_se=np.sqrt(vhp) / w, deaths=-100 * dd / w, deaths_se=100 * np.sqrt(vdd) / w,
                            take=tx / n1, n=n1)
    return out


# ---- everything the pages read ----

class Data:
    def __init__(self, db: str, folder: str, card_folder: str, cards_dir: str):
        self.work = load(folder)
        self.tier_of = self.work["tier"]  # relic -> rarity pool (only relics that are offered at random)
        con = duckdb.connect(db, read_only=True)
        self.only = sorted(r for r, t in self.tier_of.items() if t == "shop")
        sources = [r[0] for r in con.execute("SELECT DISTINCT source FROM relic_offers").fetchall()]
        self.lists, self.tiers = {}, {}
        for s in sources:
            for a in range(5):
                rows = rated(con, s, a)
                self.lists[s, a] = rows
                self.tiers[s, a] = list_tiers(rows, s, self.work["shop"], self.only, a)
        self.floor = {s: [(f"{lo}-{hi}", rated(con, s, where=f"floor BETWEEN {lo} AND {hi}")) for lo, hi in FLOORS]
                      for s in ("drop", "shop")}
        self.gold = [(lab, rated(con, "shop", where=w)) for lab, w in GOLD]
        self.primary = {r: "boss" if t == "boss" else "shop" if t == "shop" else "drop" for r, t in self.tier_of.items()}
        self.primary = {r: s for r, s in self.primary.items() if r in self.lists[s, 0]}
        self.syn, self.boss = {}, {}
        for s, t in sorted({(s, self.tier_of[r]) for r, s in self.primary.items()}):
            self.syn[s, t] = synergies(self.work, s, t)
            self.boss[s, t] = boss_effects(self.work, s, t)
        self.row = {r: i for t in set(self.tier_of.values())
                    for i, r in enumerate(x for x in self.work["relics"] if self.tier_of.get(x) == t)}
        self.names = self.work["cards"] + self.work["relics"]
        cw = card_guides.load_work(card_folder)
        self.card_work, self.card_syn = cw, card_guides.synergies(cw)
        self.card_pages = {p.stem for p in Path(cards_dir).glob("*.md")}
        self.relics = sorted(set(self.work["relics"]) | set(self.primary))
        order = {t: i for i, t in enumerate(TIER_ORDER + ["Situational", "Skip"])}
        self.order = sorted(self.primary, key=lambda r: (order[self.tier(r)], -self.rating(r)["extra"]))

    def tier(self, relic: str) -> str:
        return self.tiers[self.primary[relic], 0][relic]

    def rating(self, relic: str) -> dict:
        return self.lists[self.primary[relic], 0][relic]


def link(D: Data, name: str, relic: bool) -> str:
    if relic:
        return f"[{name}]({slug(name)}.md)" if name in D.relics else name
    return f"[{name}](../cards/{slug(name)}.md)" if slug(name) in D.card_pages else name


def partners(D: Data, relic: str, held_relic: bool, good: bool, most: int) -> list[int]:
    """Held cards / relics that clearly raise (or lower) the value of being offered this relic."""
    if relic not in D.primary:
        return []
    S, x = D.syn[D.primary[relic], D.tier_of[relic]], D.row[relic]
    nc = len(D.work["cards"])
    ys = range(nc, len(D.names)) if held_relic else range(nc)
    # (a relic the AI takes under 10% of the time either way cannot really work with anything: such a hit is chance)
    ys = [y for y in ys if S["clear"][x, y] and (S["d"][x, y] > 0) == good and max(S["take_y"][x, y], S["take_n"][x, y]) >= .10
          and D.names[y] not in (relic, STARTING) and D.names[y] not in STARTERS]
    return sorted(ys, key=lambda y: -abs(S["d"][x, y]))[:most]


def cards_with(D: Data, relic: str, good: bool, most: int) -> list[tuple]:
    """(card, difference, value with the relic, value without, offers with it): cards that change once it is held."""
    W, S = D.card_work, D.card_syn
    if relic not in W["relics"]:
        return []
    y = len(W["cards"]) + W["relics"].index(relic)
    out = [(c, S["d"][x, y], S["y"]["extra"][x, y], S["n"]["extra"][x, y], S["y"]["n"][x, y],
            tuple(2 * v[x, y] ** .5 for v in (S["dv"], S["y"]["var"], S["n"]["var"])))
           for x, c in enumerate(W["cards"]) if S["clear"][x, y] and (S["d"][x, y] > 0) == good and c not in STARTERS]
    return sorted(out, key=lambda r: -abs(r[1]))[:most]


# ---- sections ----

def best_of(D: Data, relic: str) -> list[str]:
    s, r = D.primary[relic], D.rating(relic)
    e, se, take, tier = r["extra"], r["se"], r["take"], D.tier(relic)
    what = {"boss": "boss relic", "drop": "elite / chest relic", "shop": "shop-only relic"}[s]
    verb = "buys" if s == "shop" else "takes"
    group = [x for x in D.order if D.primary[x] == s]
    head = ("Being offered it makes no measurable difference." if abs(e) < 2 * se else
            f"Being offered it is worth {e:+.2f} Heart wins per 100 runs" +
            (" (better than an average offer)." if e > 0 else " (worse than an average offer)."))
    if tier in ("Skip", "Situational"):
        lead = f"**{tier}** {what}: the AI buys it only {100 * take:.0f}% of the time, so it gets no tier letter. {head}"
        if tier == "Situational":
            lead += (f" When the AI does buy it, it clearly pays off: about {r['if_bought']:+.1f} wins per 100 purchases "
                     "compared with an empty shop slot.")
    else:
        lead = f"**Tier {tier}** {what}, ranked {group.index(relic) + 1} of {len(group)}. {head}"
        lead += (f" The AI {verb} it only {100 * take:.0f}% of the time, so this mostly reflects a wasted offer, not how bad "
                 "taking it is." if take < .1 else f" The AI {verb} it {100 * take:.0f}% of the time.")
    bullets = []
    acts = {a: D.lists[s, a][relic] for a in (1, 2, 3, 4) if relic in D.lists.get((s, a), {})}
    if len(acts) >= 2 and take >= .1:
        hi = max(acts, key=lambda a: acts[a]["extra"])
        lo = min(acts, key=lambda a: acts[a]["extra"])
        if acts[hi]["extra"] - acts[lo]["extra"] > 2 * np.hypot(acts[hi]["se"], acts[lo]["se"]):
            bullets.append(f"**Timing:** worth most when offered in Act {hi} ({acts[hi]['extra']:+.2f}), "
                           f"least in Act {lo} ({acts[lo]['extra']:+.2f}).")
    for good, lab in ((True, "Better if you already have"), (False, "Worth less if you already have")):
        S, x = D.syn[s, D.tier_of[relic]], D.row[relic]
        ys = partners(D, relic, False, good, 3) + partners(D, relic, True, good, 2)
        ys.sort(key=lambda y: -abs(S["d"][x, y]))
        if ys:
            bullets.append(f"**{lab}:** " + ", ".join(D.names[y] for y in ys[:4]) + ".")
    for good, lab in ((True, "Cards that gain once you have it"), (False, "Cards that lose once you have it")):
        c = cards_with(D, relic, good, 4)
        if c:
            bullets.append(f"**{lab}:** " + ", ".join(x[0] for x in c) + ".")
    return [lead, ""] + [f"- {b}" for b in bullets] + [""]


def rating_section(D: Data, relic: str) -> list[str]:
    rows = []
    for s in ("boss", "drop", "shop"):
        for a in range(5):
            r = D.lists.get((s, a), {}).get(relic)
            if not r:
                continue
            if D.primary[relic] != s and a:  # (the second source: one line)
                continue
            rows.append([SOURCE_NAME[s], f"Act {a}" if a else "All", D.tiers[s, a].get(relic, "–"), signed(r["extra"], r["se"]),
                         f"{100 * r['take']:.0f}%", num(r["offered"])])
    return ["## Rating", "",
            table(["Offered as", "Act", "Tier", "Wins per 100", "Bought" if D.primary[relic] == "shop" else "Taken", "n offered"], rows), "",
            "Wins per 100 = extra Heart kills per 100 runs offered it. Each source has its own baseline, so do not compare "
            "across sources. Tiers are relative within one list, the same lists as the [images](../tier-lists/README.md); "
            "– = not ranked there. Act 4 has few offers and only the Heart left. ± = 2 standard errors. (Brackets) = cannot be told from zero.", ""]


def timing_section(D: Data, relic: str) -> list[str]:
    s = D.primary[relic]
    out = []
    if s != "boss":
        rows = [[lab, signed(l[relic]["extra"], l[relic]["se"]), f"{100 * l[relic]['take']:.0f}%", num(l[relic]["offered"])]
                for lab, l in D.floor[s] if relic in l]
        if rows:
            out += [table(["Floor", "Wins per 100", "Bought" if s == "shop" else "Taken", "n offered"], rows), ""]
    if relic in D.lists.get(("shop", 0), {}):
        rows = [[lab, signed(l[relic]["extra"], l[relic]["se"]), f"{100 * l[relic]['take']:.0f}%", num(l[relic]["offered"])]
                for lab, l in D.gold if relic in l]
        if rows:
            out += [table(["Gold on entering the shop", "Wins per 100", "Bought", "n offered"], rows), "",
                    "Offers count whether or not the run could pay, so a low-gold row mostly shows how often it could not.", ""]
    return ["## When it is worth most", ""] + out if out else []


def synergy_section(D: Data, relic: str) -> list[str]:
    out = ["## Synergies and anti-synergies", ""]
    if relic in D.primary:
        s = D.primary[relic]
        S, x = D.syn[s, D.tier_of[relic]], D.row[relic]
        out += [f"### Taking it, given what you already hold ({SOURCE_NAME[s].lower()} offers)", "",
                "Value = extra Heart wins per 100 runs offered this relic, split by what the run already held. \"Expected\" is "
                "what it would be if holding that thing made no difference (the value without it, scaled by how often each group "
                f"loses anyway). Only clear cases: 4 standard errors, same direction in both halves of the games, {num(MIN_SYN)}+ "
                "offers, and taken at least 10% of the time with or without it. Treat them as strong leads, not proof.", ""]
        for good, title in ((True, "Better with"), (False, "Worse with")):
            rows = []
            for held_relic, kind in ((False, "card"), (True, "relic")):
                for y in partners(D, relic, held_relic, good, 6):
                    rows.append([link(D, D.names[y], held_relic), kind, f"{S['y']['extra'][x, y]:+.2f} ±{2 * S['y']['var'][x, y] ** .5:.2f}",
                                 f"{S['y']['extra'][x, y] - S['d'][x, y]:+.2f}", f"{S['d'][x, y]:+.2f} ±{2 * S['dv'][x, y] ** .5:.2f}",
                                 f"{S['n']['extra'][x, y]:+.2f} ±{2 * S['n']['var'][x, y] ** .5:.2f}",
                                 f"{100 * S['take_y'][x, y]:.0f}% / {100 * S['take_n'][x, y]:.0f}%", num(S["y"]["n"][x, y])])
            out += [f"**{title}**", "",
                    table(["Already held", "", "Value with it", "Expected", "Difference", "Value without it",
                           "Taken with / without", "n with it"], rows) if rows else "No card or relic passes the bar.", ""]
    out += ["### Cards, once you have it", "",
            "The other direction: what being offered a card is worth to runs holding this relic, against runs without it "
            "(card rewards; same bar).", ""]
    rows = []
    for good in (True, False):
        for c, d, with_, without, n, (ed, ew, eo) in cards_with(D, relic, good, 8):
            rows.append([link(D, c, False), f"{with_:+.2f} ±{ew:.2f}", f"{with_ - d:+.2f}", f"{d:+.2f} ±{ed:.2f}",
                         f"{without:+.2f} ±{eo:.2f}", num(n)])
    out += [table(["Card", "Value with it", "Expected", "Difference", "Value without it", "n with it"], rows)
            if rows else "No card passes the bar.", ""]
    notes = ["Runs holding something can also differ in other ways (a bigger deck, another plan)."]
    if D.primary.get(relic) == "shop":
        notes.append("This relic is only sold in shops, so a run holding it chose to buy it: read the card table with extra care.")
    return out + [" ".join(notes), ""]


def boss_section(D: Data, relic: str) -> list[str]:
    s, x = D.primary[relic], D.row[relic]
    rows = []
    for act, bosses in BOSSES.items():
        for b in bosses:
            e = D.boss[s, D.tier_of[relic]].get((act, b))
            if e is None or e["n"][x] < 3000:
                continue
            take = e["take"][x]
            if take < 0.05:
                rows.append([f"Act {act}: {b}", "–", "–", f"{100 * take:.0f}%", num(e["n"][x])])
                continue
            rows.append([f"Act {act}: {b}", signed(e["hp"][x] / take, e["hp_se"][x] / take, 1),
                         signed(e["deaths"][x] / take, e["deaths_se"][x] / take, 2), f"{100 * take:.0f}%", num(e["n"][x])])
    out = ["## Against the bosses", ""]
    if not rows:
        return out + ["Too rarely offered before these fights to measure.", ""]
    return out + [
        f"What one taken copy is worth in that fight: runs offered it ({SOURCE_NAME[s].lower()}) at any earlier point against "
        "runs that could have been and were not. Which boss a run meets is random. Positive is good. ± = 2 standard errors. (Brackets) = cannot be "
        "told from zero. – = taken under 5% of the time.", "",
        table(["Boss", "HP saved", "Deaths avoided per 100", "Taken", "n offered"], rows), "",
        "This assumes that seeing the relic without taking it changes nothing. It only counts runs that reached the fight. "
        "Relics that heal or raise max HP make HP lost harder to read; look at deaths too.", ""]


def rate(a: float, b: float, digits: int) -> str:
    least = 10.0 ** -digits
    return f"<{least:g}" if 100 * a / b < least else f"{100 * a / b:.{digits}f}"


def event_section(D: Data, relic: str) -> list[str]:
    W = D.work
    rows = []
    events = {e for e, r in list(W["gave"]) + list(W["took"]) if r == relic}
    for ev in events:
        gave, took = W["gave"].get((ev, relic), 0), W["took"].get((ev, relic), 0)
        if gave + took < 20 and relic in D.primary:
            continue
        visits, held = W["visits"].get(ev, 0), W["held"].get((ev, relic), 0)
        rows.append((gave + took, [ev, num(gave) if gave else "–", rate(gave, visits, 1) if gave and visits else "–",
                                   num(took) if took else "–", rate(took, held, 0) if took and held >= 100 else "–",
                                   num(visits)]))
    rows.sort(key=lambda r: -r[0])
    had = W["had"].get(relic, 0)
    out = ["## Events", ""]
    if rows:
        out += [table(["Event", "Gave it", "Per 100 visits", "Took it away", "Per 100 visits holding it", "Visits"],
                      [r for _, r in rows[:10]]), "",
                "Plain counts over all 5M games (Neow is the starting bonus), not a comparison.", ""]
    else:
        out += ["No event gives or takes it" + (" often enough to list." if relic in D.primary else "."), ""]
    return out + [f"{num(had)} of 5M runs had it at some point.", ""]


def page(D: Data, relic: str) -> str:
    lines = [f"# {relic}", "", HEAD, ""]
    if relic in D.primary:
        lines += best_of(D, relic) + rating_section(D, relic) + timing_section(D, relic) + synergy_section(D, relic)
        lines += boss_section(D, relic) + event_section(D, relic)
    else:
        why = ("The starting relic." if relic == STARTING else "Only comes from events.")
        lines += [f"{why} It is never offered at random the way reward, boss and shop relics are, so there is no rating, tier "
                  "or pick rate that could be measured fairly.", ""]
        lines += event_section(D, relic) + synergy_section(D, relic)
    return "\n".join(lines).rstrip() + "\n"


def index_page(D: Data) -> str:
    lines = ["# Relic guides: A20 Ironclad", "", "[Main page](../README.md)", "",
             "How to value each relic, from 5,000,000 games played by the Apotheosis AI (it wins 93.7% of them). "
             "These are that AI's results, not a human's.", "",
             "## How to read a guide", "",
             "- **Wins per 100** = extra Heart kills per 100 runs that were *offered* the relic, against runs that could still "
             "have been offered it and were offered something else in the same spot. Offers are random, so this is close to an "
             "experiment. [Method](../METHOD.md).",
             "- **Boss, elite/chest and shop relics have different baselines.** Do not compare numbers across these lists.",
             "- It answers \"should I care that I am offered it?\". A relic the AI rarely takes scores near the cost of a wasted "
             "offer, whether or not taking it would be bad.",
             "- **n** is the number of offers behind a number. ± = 2 standard errors, about a 95% range. (Brackets) = that range includes zero.", ""]
    for s, title in (("boss", "Boss relics"), ("drop", "Elite and chest relics"), ("shop", "Shop-only relics")):
        lines += [f"## {title}", ""]
        for t in TIER_ORDER + ["Situational", "Skip"]:
            group = [r for r in D.order if D.primary[r] == s and D.tier(r) == t]
            if not group:
                continue
            rows = []
            for r in group:
                v = D.rating(r)
                c = cards_with(D, r, True, 1)
                rows.append([link(D, r, True), signed(v["extra"], v["se"]), f"{100 * v['take']:.0f}%", num(v["offered"]),
                             c[0][0] if c else "–"])
            label = f"Tier {t}" if t in TIER_ORDER else t
            lines += [f"### {label}", "",
                      table(["Relic", "Wins per 100", "Bought" if s == "shop" else "Taken", "n offered", "Card it lifts most"], rows), ""]
    rest = [r for r in D.relics if r not in D.primary]
    lines += ["## Starting and event relics", "",
              "These are never offered at random, so they are not rated. Their pages show where they come from and which cards "
              "gain or lose with them.", "", ", ".join(link(D, r, True) for r in rest), ""]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--db", default="work/offers.duckdb")
    ap.add_argument("--work", default="work/relics")
    ap.add_argument("--card-work", default="work/guides")
    ap.add_argument("--cards", default="cards")
    ap.add_argument("--out", default="relics")
    a = ap.parse_args()
    D = Data(a.db, a.work, a.card_work, a.cards)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pages = {"README": index_page(D), **{slug(r): page(D, r) for r in D.relics}}
    assert len(pages) == len(D.relics) + 1, "two relics share a file name"
    for name, text in pages.items():
        (out / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(D.relics)} relic guides ({len(D.primary)} rated) + index from {D.work['files']} extract files -> {out}")


if __name__ == "__main__":
    main()
