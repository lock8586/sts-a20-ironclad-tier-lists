"""STS-130: merge groups of a clustering. python merge_groups.py win_decks.npz k6.json k5.json 2,4
Merged groups become one id; ids are made contiguous (old ids keep their order). Writes the same layout as cluster.py (labels + per-group top cards)."""
import sys, json, numpy as np
src = open('cluster.py').read(); ns = {}; a0 = sys.argv; sys.argv = ['cluster.py', a0[1], 'x', 'scan']
exec(src[:src.index("if sys.argv[3] == 'scan'")], ns); sys.argv = a0
M, keep, names = ns['M'], ns['keep'], ns['names']
lab = np.array(json.load(open(sys.argv[2]))['labels']); merge = [int(x) for x in sys.argv[4].split(',')]
lab = np.where(np.isin(lab, merge), merge[0], lab); ids = sorted(set(lab.tolist())); remap = {o: n for n, o in enumerate(ids)}
print('old -> new ids:', remap); lab = np.array([remap[x] for x in lab]); K = lab.max() + 1
has = M[:, keep] > 0; out = []
for j in range(K):
    m = lab == j; share = has[m].mean(0); lift = share / np.clip(has.mean(0), 1e-4, 1); sc = share * np.log2(lift.clip(1e-3)); top = np.argsort(-sc)[:12]
    out.append(dict(cluster=j, n=int(m.sum()), pct=round(100 * float(m.mean()), 2), deck_size=round(float(M[m].sum(1).mean()), 1),
        top=[(names[i], round(float(share[i]), 2), round(float(lift[i]), 1)) for i in top]))
    print(f"#{j} {m.mean():.1%} avg deck {out[-1]['deck_size']}: " + ', '.join(f"{n} {s:.0%}(x{l})" for n, s, l in out[-1]['top']))
json.dump(dict(K=int(K), merged=merge, remap={str(k): v for k, v in remap.items()}, clusters=out, labels=lab.tolist()), open(sys.argv[3], 'w'))
