"""STS-130: what each group is made of. python ingredients.py win_decks.npz k6.json pca_labels.npy out.json
Per group (full-space k=6 'k' and PCA-space 'p'): deck size, signature / staple / avoided cards, common relics and Neow choices,
each as share of the group's winning decks next to the share over ALL winning decks (the lift = how much more than usual).
Relics are held at the end of the run: they show what goes together, not what caused what."""
import sys, json, csv, numpy as np, duckdb
d = np.load(sys.argv[1]); M = d['M']; cards = list(d['cards']); gids = d['gids']
labs = {'k': np.array(json.load(open(sys.argv[2]))['labels']), 'p': np.load(sys.argv[3])}
EXCL = {'Strike', 'Defend', 'Bash', "Ascender's Bane", 'Curse of the Bell', 'Parasite', 'Necronomicurse', 'Clumsy', 'Decay', 'Injury', 'Writhe', 'Shame', 'Doubt', 'Pain', 'Regret', 'Normality'}
ci = {c: i for i, c in enumerate(cards)}; ok = np.array([c not in EXCL for c in cards])
has = M > 0; allshare = has.mean(0); size = M.sum(1).astype(int) - M[:, ci["Ascender's Bane"]].astype(int)
import os; IDX = os.environ.get('STS_INDEX', 'index'); parts = sorted({int(g) // 10000 for g in gids})
with open('labels.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['gid', 'k', 'p']); [w.writerow([int(g), int(a), int(b)]) for g, a, b in zip(gids, labs['k'], labs['p'])]
con = duckdb.connect(); con.execute("SET threads=2"); con.execute("SET memory_limit='2GB'")
con.execute("CREATE TABLE lab AS SELECT * FROM read_csv('labels.csv', header=true)")
rel = {}
for s in ('k', 'p'):
    rel[s] = {}; neo = {}
    for p in parts:
        fr = f"{IDX}/relics/p{p:02d}.parquet"; fg = f"{IDX}/games/p{p:02d}.parquet"
        for g, r, n in con.execute(f"SELECT l.{s}, r.relic, count(*) FROM read_parquet('{fr}') r JOIN lab l USING (gid) GROUP BY 1,2").fetchall(): rel[s][(g, r)] = rel[s].get((g, r), 0) + n
        for g, r, n in con.execute(f"SELECT l.{s}, a.neow, count(*) FROM read_parquet('{fg}') a JOIN lab l USING (gid) GROUP BY 1,2").fetchall(): neo[(g, r)] = neo.get((g, r), 0) + n
    rel[s + '_neow'] = neo; print('queried', s, flush=True)
out = {}
for s, lab in labs.items():
    K = lab.max() + 1; out[s] = {}; sizes = np.bincount(lab, minlength=K)
    relall = {}; neoall = {}
    for (g, r), n in rel[s].items(): relall[r] = relall.get(r, 0) + n
    for (g, r), n in rel[s + '_neow'].items(): neoall[r] = neoall.get(r, 0) + n
    N = len(lab)
    def top(tab, tot_all, j, k, min_share, skip=()):
        rows = []
        for (g, r), n in tab.items():
            if g != j or r in skip or r is None: continue
            sh = n / sizes[j]; al = tot_all[r] / N; rows.append((sh * np.log2(max(sh / al, 1e-3)), r, sh, al))
        rows = [x for x in rows if x[2] >= min_share]; rows.sort(reverse=True)
        return [[r, round(float(sh), 3), round(float(al), 3)] for _, r, sh, al in rows[:k]]
    for j in range(K):
        m = lab == j; share = has[m].mean(0); lift = share / np.clip(allshare, 1e-4, 1); copies = M[m].sum(0) / np.clip(has[m].sum(0), 1, None)
        sc = share * np.log2(lift.clip(1e-3)); sig = [i for i in np.argsort(-sc) if ok[i] and share[i] >= .10 and lift[i] >= 1.2][:14]
        sigset = set(sig); stp = [i for i in np.argsort(-share) if ok[i] and i not in sigset and lift[i] >= .8 and share[i] >= .5][:8]
        avo = [i for i in np.argsort(lift) if ok[i] and allshare[i] >= .10 and lift[i] < .7][:8]
        row = lambda i: [cards[i], round(float(share[i]), 3), round(float(allshare[i]), 3), round(float(copies[i]), 2)]
        out[s][int(j)] = dict(n=int(m.sum()), pct=round(100 * float(m.mean()), 1), size=[round(float(size[m].mean()), 1), int(np.percentile(size[m], 10)), int(np.percentile(size[m], 90))],
            size_all=round(float(size.mean()), 1), strikes=round(float(M[m][:, ci['Strike']].mean()), 2), defends=round(float(M[m][:, ci['Defend']].mean()), 2),
            signature=[row(i) for i in sig], staples=[row(i) for i in stp], avoids=[row(i) for i in avo],
            relics=top(rel[s], relall, j, 8, .08, skip={'Burning Blood'}), neow=top(rel[s + '_neow'], neoall, j, 4, .03))
json.dump(out, open(sys.argv[4], 'w'), separators=(',', ':'))
for s in out:
    for j, g in out[s].items(): print(s, j, g['n'], 'size', g['size'], 'sig', [x[0] for x in g['signature'][:5]], 'relics', [x[0] for x in g['relics'][:4]], 'neow', [x[0] for x in g['neow'][:2]])
