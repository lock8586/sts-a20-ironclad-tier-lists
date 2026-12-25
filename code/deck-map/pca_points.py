"""STS-130: PCA first, then cluster in PCA space. python pca_points.py win_decks.npz pts6.csv out.json [NPC=8] [K=6] [N=10000]
Same features as cluster.py (Ironclad cards only, sqrt counts, centred). Writes scores for the first 6 PCs of N sampled decks,
k-means (Euclidean) on the first NPC scores for ALL decks, per-PC loadings, per-group defining cards."""
import sys, json, numpy as np
src = open('cluster.py').read(); ns = {}; argv0 = sys.argv; sys.argv = ['cluster.py', argv0[1], 'x', 'scan']
exec(src[:src.index("if sys.argv[3] == 'scan'")], ns); sys.argv = argv0
X, names, M, keep, gids = ns['X'], ns['names'], ns['M'], ns['keep'], ns['gids']
NPC = int(sys.argv[4]) if len(sys.argv) > 4 else 8; K = int(sys.argv[5]) if len(sys.argv) > 5 else 6; N = int(sys.argv[6]) if len(sys.argv) > 6 else 10000
# X was row-normalised in cluster.py; PCA on the same matrix keeps axes consistent with the earlier maps
Xc = X - X.mean(0, keepdims=True)
U, S, Vt = np.linalg.svd(Xc[np.random.default_rng(0).choice(len(Xc), 40000, replace=False)], full_matrices=False)
var = (S ** 2) / (S ** 2).sum(); Z = Xc @ Vt[:NPC].T
print('variance explained by PC1..PC8', np.round(var[:NPC], 3), 'cumulative', round(float(var[:NPC].sum()), 3))
rng = np.random.default_rng(3); cen = Z[rng.choice(len(Z), 1)]
for _ in range(K - 1):
    d = ((Z[:, None, :] - cen[None]) ** 2).sum(2).min(1) if len(Z) < 0 else np.min(np.stack([((Z - c) ** 2).sum(1) for c in cen]), 0)
    cen = np.vstack([cen, Z[rng.choice(len(Z), 1, p=d / d.sum())]])
for _ in range(60):
    dist = np.stack([((Z - c) ** 2).sum(1) for c in cen], 1); lab = dist.argmin(1)
    new = np.vstack([Z[lab == j].mean(0) if (lab == j).any() else cen[j] for j in range(K)])
    if np.allclose(new, cen, atol=1e-6): break
    cen = new
dist = np.stack([((Z - c) ** 2).sum(1) for c in cen], 1); lab = dist.argmin(1)
np.save('pca_labels.npy', lab)      # group of every winning deck, for ingredients.py
cn = cen / np.linalg.norm(cen, axis=1, keepdims=True); Zn = Z / np.linalg.norm(Z, axis=1, keepdims=True).clip(1e-9)
lean = (Zn @ cn.T)[np.arange(len(Z)), lab]                    # direction match to the group's centre, in PCA space
has = M[:, keep] > 0; groups = []
for j in range(K):
    m = lab == j; share = has[m].mean(0); lift = share / np.clip(has.mean(0), 1e-4, 1); sc = share * np.log2(lift.clip(1e-3)); top = np.argsort(-sc)[:10]
    groups.append(dict(id=j, pct=round(100 * float(m.mean()), 1), size=round(float(M[m].sum(1).mean()), 1),
        top=[[names[i], round(float(share[i]), 2), round(float(lift[i]), 1)] for i in top]))
    print(f"\ngroup {j}: {m.mean():.1%}, avg deck {groups[-1]['size']}\n   " + ', '.join(f"{n} {s:.0%}(x{l})" for n, s, l in groups[-1]['top']))
load = []
for c in range(6):
    o = np.argsort(Vt[c]); load.append(dict(var=round(float(var[c]), 4), neg=[names[i] for i in o[:6]], pos=[names[i] for i in o[-6:][::-1]]))
gi = {int(g): i for i, g in enumerate(gids)}
rows = [l.strip().split(',') for l in open(sys.argv[2])][1:][:N]; idx = [gi[int(r[0])] for r in rows]
json.dump(dict(var=[round(float(v), 4) for v in var[:NPC]], groups=groups, loadings=load,
    pc=[[round(float(v), 3) for v in Z[i, :6]] for i in idx], c=[int(lab[i]) for i in idx], l=[round(float(lean[i]), 4) for i in idx],
    lean_lo_hi=[float(np.percentile(lean, 5)), float(np.percentile(lean, 95))]), open(sys.argv[3], 'w'), separators=(',', ':'))
# how the PCA-space groups line up with the earlier full-space k=6 groups
k6 = np.array(json.load(open('k6.json'))['labels']); print('\noverlap with the full-space k=6 groups (rows = PCA groups, cols = k6 groups, % of row):')
for j in range(K): print(j, np.round(100 * np.bincount(k6[lab == j], minlength=6) / (lab == j).sum()).astype(int))
