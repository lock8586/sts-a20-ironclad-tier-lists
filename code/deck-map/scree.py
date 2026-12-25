"""STS-130: how many PCA dimensions describe a winning deck? python scree.py win_decks.npz"""
import sys, numpy as np
src = open('cluster.py').read(); ns = {}; a0 = sys.argv; sys.argv = ['cluster.py', a0[1], 'x', 'scan']
exec(src[:src.index("if sys.argv[3] == 'scan'")], ns); sys.argv = a0
X = ns['X']; Xc = X - X.mean(0, keepdims=True); F = Xc.shape[1]
def scree(A):
    S = np.linalg.svd(A, compute_uv=False); v = S ** 2 / (S ** 2).sum(); return v, np.cumsum(v)
rng = np.random.default_rng(0); idx = rng.choice(len(Xc), 60000, replace=False)
v, cum = scree(Xc[idx])
print('features (cards):', F, ' decks used:', len(idx))
print('PC1..10:', np.round(100 * v[:10], 1))
for p in (.25, .5, .7, .8, .9, .95): print(f'  {int(p*100)}% of variation needs {int(np.searchsorted(cum, p)) + 1} dimensions')
for k in (2, 3, 8, 20, 40): print(f'  {k} dims keep {100*cum[k-1]:.0f}%')
# how much is "signal"? compare with a shuffled copy (each card's column shuffled independently: same card frequencies, no structure)
Sh = Xc[idx].copy()
for j in range(F): rng.shuffle(Sh[:, j])
vs, cs = scree(Sh); print('SHUFFLED (no real structure): PC1..5', np.round(100 * vs[:5], 1), '| dims for 50%:', int(np.searchsorted(cs, .5)) + 1)
print('real PCs whose variance beats the largest shuffled PC:', int((v > vs[0]).sum()))
