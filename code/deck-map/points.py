"""STS-130: 2-D map of winning decks. PCA (numpy SVD) on the same features cluster.py uses; label = hard clusters in <labels.json>;
lean = cosine similarity of the deck to its own cluster's centre (1 = deck is the theme's archetype). Writes a sampled CSV.
python points.py win_decks.npz k6.json out.csv [sample=30000]"""
import sys, json, numpy as np
src = open('cluster.py').read(); sys.argv_saved = sys.argv; ns = {}
sys.argv = ['cluster.py', sys.argv[1], 'x', 'scan']
exec(src[:src.index("if sys.argv[3] == 'scan'")], ns)
sys.argv = sys.argv_saved
X, names, M, keep, gids = ns['X'], ns['names'], ns['M'], ns['keep'], ns['gids']
lab = np.array(json.load(open(sys.argv[2]))['labels']); K = lab.max() + 1
cen = np.vstack([X[lab == j].mean(0) for j in range(K)]); cen /= np.linalg.norm(cen, axis=1, keepdims=True)
sim = X @ cen.T; lean = sim[np.arange(len(X)), lab]
second = np.sort(sim, 1)[:, -2]                               # margin over the next-best theme
U, S, Vt = np.linalg.svd(X[np.random.default_rng(0).choice(len(X), 40000, replace=False)], full_matrices=False)
P = X @ Vt[:3].T; var = (S[:3] ** 2) / (S ** 2).sum()
print('PCA variance explained', np.round(var, 3))
for c in range(3):                                            # what each axis means
    o = np.argsort(Vt[c]); print(f'axis {c+1} -:', ', '.join(names[i] for i in o[:6]), '| +:', ', '.join(names[i] for i in o[-6:][::-1]))
idx = np.random.default_rng(1).choice(len(X), int(sys.argv[4]) if len(sys.argv) > 4 else 30000, replace=False)
with open(sys.argv[3], 'w') as f:
    f.write('gid,x,y,z,cluster,lean,margin\n')
    for i in idx: f.write(f'{gids[i]},{P[i,0]:.4f},{P[i,1]:.4f},{P[i,2]:.4f},{lab[i]},{lean[i]:.4f},{lean[i]-second[i]:.4f}\n')
print('lean by cluster (mean, p10, p90):', [(j, round(float(lean[lab==j].mean()),2), round(float(np.percentile(lean[lab==j],10)),2), round(float(np.percentile(lean[lab==j],90)),2)) for j in range(K)])
