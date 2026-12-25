"""STS-130: non-linear maps. UMAP on the winning decks (Ironclad cards, sqrt counts, cosine distance), 2-D and 3-D.
python umap_points.py win_decks.npz pts6.csv out.json   (run with the venv-umap python)
Also reports neighbour purity: of each deck's 15 nearest neighbours ON THE MAP, the share in the same full-space group (k=6)."""
import sys, json, time, numpy as np, umap
from sklearn.neighbors import NearestNeighbors
src = open('cluster.py').read(); ns = {}; a0 = sys.argv; sys.argv = ['cluster.py', a0[1], 'x', 'scan']
exec(src[:src.index("if sys.argv[3] == 'scan'")], ns); sys.argv = a0
M, keep, gids = ns['M'], ns['keep'], ns['gids']
gi = {int(g): i for i, g in enumerate(gids)}
rows = [l.strip().split(',') for l in open(sys.argv[2])][1:]
idx = np.array([gi[int(r[0])] for r in rows]); lab = np.array([int(r[4]) for r in rows])
V = np.sqrt(M[idx][:, keep].astype(np.float32)); print('decks', len(V), 'cards', V.shape[1], flush=True)
def purity(E, k=15):
    nn = NearestNeighbors(n_neighbors=k + 1).fit(E); _, I = nn.kneighbors(E); return float((lab[I[:, 1:]] == lab[:, None]).mean())
pca2 = np.array([[float(r[1]), float(r[2])] for r in rows]); pca3 = np.array([[float(r[1]), float(r[2]), float(r[3])] for r in rows])
print('neighbour purity  PCA 2D %.3f   PCA 3D %.3f   (chance ~%.3f)' % (purity(pca2), purity(pca3), float(((np.bincount(lab) / len(lab)) ** 2).sum())), flush=True)
out = {}
for nc in (2, 3):
    t = time.time(); E = umap.UMAP(n_components=nc, n_neighbors=30, min_dist=0.3, metric='cosine', random_state=1).fit_transform(V)
    print(f'UMAP {nc}D  {time.time()-t:.0f}s  neighbour purity %.3f' % purity(E), flush=True); out[f'u{nc}'] = E
N = int(sys.argv[4]) if len(sys.argv) > 4 else 10000
json.dump({k: [[round(float(v), 3) for v in r] for r in E[:N]] for k, E in out.items()}, open(sys.argv[3], 'w'), separators=(',', ':'))
