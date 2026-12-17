"""Necronomicon study: take-or-skip patterns, offered-book comparisons and what changed afterwards.

Reads the rows necro_offers.py wrote; writes necro/results.json.
"""
import json
import re

import duckdb
import numpy as np

BIG = ["Bash", "Blood for Blood", "Bludgeon", "Carnage", "Clothesline", "Fiend Fire", "Hand of Greed", "Heavy Blade",
       "Immolate", "Mind Blast", "Perfected Strike", "Reaper", "Searing Blow", "Sever Soul", "Uppercut", "Whirlwind"]
MIN_N = 3000  # smallest group (Necronomicon offers holding the thing) that gets a row

c = duckdb.connect()
c.execute("SET threads=2; SET memory_limit='1500MB'")
q = lambda s: c.execute(s).fetchall()

c.execute("""CREATE TEMP TABLE o AS SELECT row_number() OVER (ORDER BY gid) - 1 AS i, * FROM 'necro/offers/*.parquet'""")
n = q("SELECT count(*) FROM o")[0][0]
a = c.execute("""SELECT gid, book, taken::int AS taken, win::int AS win, p_take, floor, hp::float / max_hp AS hpf,
                 max_hp, gold, deck_size, len(relics) AS nrel FROM o ORDER BY i""").fetchnumpy()
necro = a["book"] == "Necronomicon"
taken, win = a["taken"].astype(bool), a["win"].astype(float)
half = (a["gid"] // 10000) % 2
out = {"n": {b: int((a["book"] == b).sum()) for b in np.unique(a["book"])}, "rows": int(n)}

# ---------------- features held at the offer
feat_names, cols = [], []


def add(name: str, v: np.ndarray) -> None:
    feat_names.append(name)
    cols.append(np.asarray(v, dtype=np.float32))


def matrix(kind: str, sql: str, upto: int) -> None:
    r = c.execute(sql).fetchnumpy()
    names, code = np.unique(r["name"].astype(str), return_inverse=True)
    m = np.zeros((n, len(names)), dtype=np.int16)
    m[r["i"], code] = r["k"]
    for j, name in enumerate(names):
        for k in range(1, upto + 1):
            col = m[:, j] >= k
            if col[necro].sum() >= MIN_N and (~col)[necro].sum() >= MIN_N:
                add(f"{kind}:{name}" + (f" x{k}" if k > 1 else ""), col)


matrix("card", """SELECT i, regexp_replace(x, '\\+[0-9]*$', '') AS name, count(*) AS k
                  FROM (SELECT i, unnest(deck) AS x FROM o) GROUP BY ALL""", 3)
matrix("upgraded", """SELECT i, regexp_replace(x, '\\+[0-9]*$', '') AS name, count(*) AS k
                      FROM (SELECT i, unnest(deck) AS x FROM o) WHERE x LIKE '%+%' GROUP BY ALL""", 1)
matrix("relic", "SELECT i, x AS name, 1 AS k FROM (SELECT i, unnest(relics) AS x FROM o)", 1)

big_list = ",".join("'" + b + "'" for b in BIG)
big = np.zeros(n, dtype=int)
r = c.execute(f"""SELECT i, count(*) AS k FROM (SELECT i, unnest(deck) AS x FROM o)
                  WHERE regexp_replace(x, '\\+[0-9]*$', '') IN ({big_list}) GROUP BY i""").fetchnumpy()
big[r["i"]] = r["k"]
bins = {
    "2+ cost attacks": [("0-1", big <= 1), ("2", big == 2), ("3", big == 3), ("4", big == 4), ("5", big == 5),
                        ("6+", big >= 6)],
    "hp at offer": [("under 50%", a["hpf"] < .5), ("50-75%", (a["hpf"] >= .5) & (a["hpf"] < .75)),
                    ("75-90%", (a["hpf"] >= .75) & (a["hpf"] < .9)), ("90%+", a["hpf"] >= .9)],
    "deck size": [("up to 17", a["deck_size"] <= 17), ("18-21", (a["deck_size"] >= 18) & (a["deck_size"] <= 21)),
                  ("22-25", (a["deck_size"] >= 22) & (a["deck_size"] <= 25)), ("26+", a["deck_size"] >= 26)],
}


def cell(mask: np.ndarray) -> dict:
    """Deaths per 100 by the book offered, among runs in mask."""
    d = {}
    groups = {"necro": mask & necro, "other": mask & ~necro, "ench": mask & (a["book"] == "Enchiridion"),
              "nilry": mask & (a["book"] == "Nilry's Codex"), "took": mask & necro & taken,
              "skipped": mask & necro & ~taken}
    for k, g in groups.items():
        m = int(g.sum())
        d[k] = [m, round(100 * float(1 - win[g].mean()), 3) if m else None]
    nn, no = groups["necro"].sum(), groups["other"].sum()
    if nn and no:
        pn, po = 1 - win[groups["necro"]].mean(), 1 - win[groups["other"]].mean()
        d["gap"] = round(100 * float(pn - po), 3)  # positive = Necronomicon worse than the other books
        d["se"] = round(100 * float(np.sqrt(pn * (1 - pn) / nn + po * (1 - po) / no)), 3)
        d["take"] = round(float(taken[groups["necro"]].mean()), 4)
        d["p_take"] = round(float(a["p_take"][groups["necro"]].mean()), 4)
    return d


out["all"] = cell(np.ones(n, bool))
out["bins"] = {k: {label: cell(m) for label, m in v} for k, v in bins.items()}

splits = []
for name, col in zip(feat_names, cols):
    m = col > 0
    w, wo = cell(m), cell(~m)
    halves = [cell(m & (half == h))["gap"] - cell(~m & (half == h))["gap"] for h in (0, 1)]
    diff = w["gap"] - wo["gap"]
    splits.append({"name": name, "with": w, "without": wo, "diff": round(diff, 3),
                   "z": round(diff / float(np.hypot(w["se"], wo["se"])), 2), "halves": [round(h, 3) for h in halves]})
out["splits"] = splits
print("splits done", len(splits), flush=True)

# ---------------- why it takes or skips: logistic fit of the net's own P(take) on the state
for k, v in bins.items():
    for label, m in v[1:]:
        add(f"{k}:{label}", m)
add("gold/100", a["gold"] / 100)
add("max hp/10", a["max_hp"] / 10)
add("floor/10", a["floor"] / 10)
add("relic count", a["nrel"])
X = np.column_stack([np.ones(n, np.float32)] + cols)
del cols
Xn, y = X[necro], a["p_take"][necro].astype(np.float64)


def predict(M: np.ndarray, beta: np.ndarray) -> np.ndarray:
    z = np.concatenate([M[s:s + 50000] @ beta for s in range(0, len(M), 50000)])
    return 1 / (1 + np.exp(-z))


beta = np.zeros(X.shape[1])
ridge = np.full(X.shape[1], 2.0)
ridge[0] = 0
for it in range(12):
    p = predict(Xn, beta)
    grad = -ridge * beta
    H = np.diag(ridge)
    for s in range(0, len(Xn), 20000):
        B = Xn[s:s + 20000].astype(np.float64)
        ps = p[s:s + 20000]
        grad += B.T @ (y[s:s + 20000] - ps)
        H += (B * (ps * (1 - ps))[:, None]).T @ B
    step = np.linalg.solve(H, grad)
    beta += step
    print("fit", it, float(np.abs(step).max()), flush=True)
    if np.abs(step).max() < 1e-4:
        break
p = predict(Xn, beta)
out["fit"] = {"accuracy": float(((p > .5) == taken[necro]).mean()), "base": float(taken[necro].mean()),
              "mean_abs_err": float(np.abs(p - y).mean()), "p_extreme": float(((y < .1) | (y > .9)).mean())}

# average change in predicted P(take) from having the thing vs not, everything else as it was
effects = []
for j, name in enumerate(feat_names, start=1):
    col = Xn[:, j]
    if not np.isin(col, (0, 1)).all():
        continue
    z = Xn @ beta - col * beta[j]
    eff = float(np.mean(1 / (1 + np.exp(-(z + beta[j]))) - 1 / (1 + np.exp(-z))))
    effects.append({"name": name, "effect": round(100 * eff, 2), "raw_with": round(float(y[col == 1].mean()), 4),
                    "raw_without": round(float(y[col == 0].mean()), 4), "n": int(col.sum())})
out["take_effects"] = sorted(effects, key=lambda e: e["effect"])

# ---------------- afterwards: takers vs other-book runs weighted by P(a run like this takes it)
w = predict(X, beta)
took, other = necro & taken, ~necro
grp = np.where(took, 1, np.where(other, 0, -1))
weight = np.where(took, 1.0, w)
bal = {}
for j, name in enumerate(["const"] + feat_names):
    col = X[:, j]
    sd = col[took].std()
    if sd > 0:
        bal[name] = float((col[took].mean() - np.average(col[other], weights=w[other])) / sd)
out["balance"] = {"worst": sorted(bal.items(), key=lambda kv: -abs(kv[1]))[:5]}
rw = w[other]
out["weighted_win"] = {"took": float(win[took].mean()), "other_weighted": float(np.average(win[other], weights=rw)),
                       "effective_n": float(rw.sum() ** 2 / (rw ** 2).sum()), "n_took": int(took.sum())}
del X, Xn

keep = grp >= 0
g_gid, g_floor, g_grp, g_w = a["gid"][keep], a["floor"][keep], grp[keep], weight[keep]
c.register("gw_np", {"gid": g_gid, "f": g_floor, "g": g_grp, "w": g_w})
c.execute("CREATE TEMP TABLE gw AS SELECT * FROM gw_np")

QUERIES = {
    "pick": """SELECT g, regexp_replace(card, '\\+[0-9]*$', '') AS k, sum(w), sum(w * (card = choice)::int)
               FROM (SELECT g, w, choice, unnest(offered) AS card FROM {card_rewards} t JOIN gw USING (gid)
                     WHERE t.floor > gw.f) GROUP BY ALL""",
    "campfire": """SELECT g, choice AS k, sum(w), 0 FROM {campfires} t JOIN gw USING (gid) WHERE t.floor > gw.f
                   GROUP BY ALL""",
    "select": """SELECT g, purpose || ':' || regexp_replace(card, '\\+[0-9]*$', '') AS k, sum(w), 0
                 FROM {card_selects} t JOIN gw USING (gid) WHERE t.floor > gw.f GROUP BY ALL""",
    "fight": """SELECT g, room || '|' || act || '|' || encounter AS k, sum(w), sum(w * (hp_in - coalesce(hp_after, 0))),
                sum(w * turns), sum(w * potions_used), sum(w * died::int)
                FROM {fights} t JOIN gw USING (gid) WHERE t.floor > gw.f AND hp_after IS NOT NULL OR
                (t.floor > gw.f AND died) GROUP BY ALL""",
    "runs": "SELECT g, 'runs' AS k, sum(w), 0 FROM gw JOIN {games} t USING (gid) GROUP BY ALL",
}
acc = {name: {} for name in QUERIES}
for part in range(500):
    views = {t: f"read_parquet('index/{t}/p{part:02d}.parquet')"
             for t in ("card_rewards", "campfires", "card_selects", "fights", "games")}
    for name, sql in QUERIES.items():
        for row in q(sql.format(**views)):
            key = (row[0], row[1])
            vals = np.array([0 if v is None else v for v in row[2:]], float)
            acc[name][key] = acc[name].get(key, 0) + vals
    if part % 50 == 0:
        print("after", part, flush=True)

runs = {g: float(acc["runs"][(g, "runs")][0]) for g in (0, 1)}
pick = {}
for (g, k), v in acc["pick"].items():
    pick.setdefault(k, {})[g] = v
out["pick"] = sorted(
    ({"card": k, "took": 100 * v[1][1] / v[1][0], "other": 100 * v[0][1] / v[0][0], "n": int(v[1][0])}
     for k, v in pick.items() if 0 in v and 1 in v and v[1][0] >= 3000),
    key=lambda e: e["took"] - e["other"])
for name in ("campfire", "select"):
    per = {}
    for (g, k), v in acc[name].items():
        per.setdefault(k, {0: 0.0, 1: 0.0})[g] = 100 * float(v[0]) / runs[g]  # per 100 runs
    out[name] = sorted(({"k": k, "took": v[1], "other": v[0]} for k, v in per.items() if max(v.values()) >= 1),
                       key=lambda e: e["took"] - e["other"])
fights = {}
for (g, k), v in acc["fight"].items():
    fights.setdefault(k, {})[g] = v
# same encounters for both groups, weighted by the takers' count of them
tot = {}
for k, v in fights.items():
    if 0 not in v or 1 not in v:
        continue
    room = k.split("|")[0]
    t = tot.setdefault(room, {"n": 0.0, "took": np.zeros(4), "other": np.zeros(4)})
    m = float(v[1][0])
    t["n"] += m
    t["took"] += m * v[1][1:5] / v[1][0]
    t["other"] += m * v[0][1:5] / v[0][0]
out["fights"] = {room: {"n": int(t["n"]), **{g: dict(zip(("hp_lost", "turns", "potions", "death_pct"),
                 (t[g] / t["n"] * [1, 1, 1, 100]).round(3).tolist())) for g in ("took", "other")}}
                 for room, t in tot.items()}
out["runs_weight"] = runs
json.dump(out, open("necro/results.json", "w"), indent=1, default=float)
print("done")
