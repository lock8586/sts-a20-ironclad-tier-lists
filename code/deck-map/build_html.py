"""STS-130: interactive deck map (one self-contained HTML). python build_html.py pts6.csv decks10k.json out.html"""
import sys, json, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = np.genfromtxt(sys.argv[1], delimiter=',', names=True); cl = D['cluster'].astype(int)
decks = json.load(open(sys.argv[2]))
assert all(int(D['gid'][i]) == d['g'] for i, d in enumerate(decks))      # decks are the first rows of the csv
for i, d in enumerate(decks): d['z'] = round(float(D['z'][i]), 4)
for d in decks: d['deck'] = [c for c in d['deck'] if c[0] != "Ascender's Bane"]    # every A20 deck has it; not a choice, so left out of lists and sizes
lo, hi = np.percentile(D['lean'], [5, 95])
xr, yr = (float(D['x'].min()), float(D['x'].max())), (float(D['y'].min()), float(D['y'].max()))
def outline(m, frac=.6, bins=140, sigma=5):
    H, xe, ye = np.histogram2d(D['x'][m], D['y'][m], bins=bins, range=[xr, yr])
    k = np.exp(-0.5 * (np.arange(-3 * sigma, 3 * sigma + 1) / sigma) ** 2); k /= k.sum()
    for a in (0, 1): H = np.apply_along_axis(lambda v: np.convolve(v, k, 'same'), a, H)
    f = np.sort(H.ravel())[::-1]; lvl = f[np.searchsorted(np.cumsum(f) / f.sum(), frac)]
    gx = (xe[:-1] + xe[1:]) / 2; gy = (ye[:-1] + ye[1:]) / 2
    cs = plt.contour(gx, gy, H.T, levels=[lvl]); segs = max(cs.allsegs[0], key=len); plt.clf()
    return [[round(float(a), 3), round(float(b), 3)] for a, b in segs]
THEMES = [  # id, name, colour, defining cards (from the five-group tables, k5.json)
 (4, 'Corruption', '#d62728', 'Corruption 97%, Flame Barrier 50%, Spot Weakness 64%, Sentinel, Iron Wave, Entrench'),
 (1, 'Reaper + strength', '#ff7f0e', 'Reaper 92%, Inflame, Spot Weakness, Limit Break, Rupture, Bloodletting, Brutality'),
 (3, 'Exhaust + draw', '#2ca02c', 'Havoc, True Grit, Warcry, Intimidate, Sever Soul, Dark Embrace, Fiend Fire'),
 (2, 'Feel No Pain + Body Slam block', '#1f77b4', 'Feel No Pain 100%, Second Wind 84%, Body Slam 82%, Power Through 57%, Evolve, Barricade 30%, Juggernaut'),
 (0, 'Small deck block (Body Slam)', '#17becf', 'Second Wind, Power Through, Rage, Body Slam, Evolve, Fire Breathing; almost never Feel No Pain (0.2%), smallest decks')]
K6 = {c['cluster']: [n for n, s, l in c['top']] for c in json.load(open('k5.json'))['clusters']}   # each group's defining cards (top 12 by share x log lift)
themes = [dict(bold=K6[i], id=i, name=n, color=c, cards=cd, pct=round(100 * float((cl == i).mean()), 1)) for i, n, c, cd in THEMES]
pca = json.load(open('pca10k.json'))
PN = [('Reaper + strength', '#ff7f0e'), ('Exhaust + draw', '#2ca02c'), ('Small deck block (Body Slam)', '#17becf'),
      ('Self-damage + Dark Embrace', '#8c564b'), ('Corruption', '#d62728'), ('Offering + Burning Pact block', '#1f77b4')]
for g in pca['groups']:
    g['name'], g['color'] = PN[g['id']]; g['cards'] = ', '.join(f"{n} {s:.0%}" for n, s, l in g['top'][:7])
data = dict(ing=json.load(open('ing5.json')), umap=json.load(open('umap10k.json')), pca=pca, themes=themes, decks=decks, lo=float(lo), hi=float(hi), xr=xr, yr=yr, zr=(float(D['z'].min()), float(D['z'].max())), total=len(D))
tpl = open('map_template.html', encoding='utf8').read()
open(sys.argv[3], 'w', encoding='utf8').write(tpl.replace('/*DATA*/', 'const DATA=' + json.dumps(data, separators=(',', ':')) + ';'))
print('wrote', sys.argv[3])
