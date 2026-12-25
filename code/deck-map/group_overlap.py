"""STS-130: how alike are the six groups? python group_overlap.py win_decks.npz k6.json
For each pair: correlation of 'what the group has more/less of than usual' (card share minus overall share, Ironclad cards only)."""
import sys, json, numpy as np
src = open('cluster.py').read(); ns = {}; a0 = sys.argv; sys.argv = ['cluster.py', a0[1], 'x', 'scan']
exec(src[:src.index("if sys.argv[3] == 'scan'")], ns); sys.argv = a0
M, keep, names = ns['M'], ns['keep'], ns['names']; lab = np.array(json.load(open(sys.argv[2]))['labels']); K = lab.max() + 1
has = (M[:, keep] > 0); allsh = has.mean(0); dev = np.stack([has[lab == j].mean(0) - allsh for j in range(K)])
NM = {5: 'Corruption', 1: 'Reaper+strength', 3: 'Exhaust+draw', 2: 'FNP block', 4: 'Barricade+Jugg', 0: 'Small block'}
print('correlation of what each group has more/less of than usual (1 = same recipe, 0 = unrelated, <0 = opposite)')
print(' ' * 16 + ''.join(f'{NM[j][:9]:>11}' for j in range(K)))
for a in range(K): print(f'{NM[a]:16s}' + ''.join(f'{np.corrcoef(dev[a], dev[b])[0, 1]:11.2f}' for b in range(K)))
a, b = 3, 2
print('\nExhaust+draw vs FNP block, cards with the biggest gap in share (group a minus group b):')
sa = has[lab == a].mean(0); sb = has[lab == b].mean(0); o = np.argsort(sa - sb)
print(' more in Exhaust+draw:', ', '.join(f'{names[i]} {sa[i]:.0%} vs {sb[i]:.0%}' for i in o[::-1][:8]))
print(' more in FNP block   :', ', '.join(f'{names[i]} {sb[i]:.0%} vs {sa[i]:.0%}' for i in o[:8]))
print(' cards within 10 points of each other:', int((np.abs(sa - sb) < .10).sum()), 'of', len(names))
