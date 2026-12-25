"""STS-130: soft grouping. NMF (multiplicative updates, numpy) on winning final decks: deck ~ blend of themes.
python nmf.py win_decks.npz out.json R [seed]"""
import sys, json, numpy as np
src = open('cluster.py').read()
ns = {}; exec(src[src.index("STARTER"):src.index("keep =")], ns)
d = np.load(sys.argv[1]); M = d['M'].astype(np.float32); cards = list(d['cards'])
keep = [i for i, c in enumerate(cards) if c not in ns['STARTER'] and c not in ns['NOT_IRONCLAD']]
names = [cards[i] for i in keep]; V = np.sqrt(M[:, keep]); R = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
rng = np.random.default_rng(seed); n, m = V.shape
W = rng.random((n, R), dtype=np.float32) + .1; H = rng.random((R, m), dtype=np.float32) + .1
for it in range(150):
    H *= (W.T @ V) / (W.T @ W @ H + 1e-9); W *= (V @ H.T) / (W @ H @ H.T + 1e-9)
err = float(np.linalg.norm(V - W @ H) / np.linalg.norm(V))
# scale so each theme's weights are comparable; theme share = deck's weight on it / total
s = H.sum(1); Wn = W * s[None, :]; share = Wn / Wn.sum(1, keepdims=True)
dom = share.argmax(1); has = (M[:, keep] > 0); out = []
for r in range(R):
    h = H[r] / H[r].max(); top = np.argsort(-H[r] * (H[r] / (H.sum(0) + 1e-9)))[:10]   # strong AND specific to this theme
    out.append(dict(theme=r, mean_share=round(float(share[:, r].mean()), 3), dominant_in=round(float((dom == r).mean()), 3),
        decks_over_half=round(float((share[:, r] > .5).mean()), 3), top=[(names[i], round(float(H[r, i] / H[:, i].sum()), 2)) for i in top]))
out.sort(key=lambda t: -t['mean_share'])
json.dump(dict(R=R, err=err, themes=out, blend_max_mean=round(float(share.max(1).mean()), 3)), open(sys.argv[2], 'w'))
print('relative error', round(err, 3), ' avg biggest theme share per deck', round(float(share.max(1).mean()), 2))
for t in out:
    print(f"\ntheme {t['theme']}: avg share {t['mean_share']:.0%}, biggest theme in {t['dominant_in']:.0%} of decks, >50% of deck in {t['decks_over_half']:.0%}")
    print('   ' + ', '.join(f"{n}" for n, _ in t['top']))
