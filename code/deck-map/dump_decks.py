"""STS-130: card lists for the first N decks of a points csv (for the interactive map). python dump_decks.py win_decks.npz pts.csv out.json [N=10000]"""
import sys, json, numpy as np
d = np.load(sys.argv[1]); M = d['M']; cards = list(d['cards']); gi = {int(g): i for i, g in enumerate(d['gids'])}
rows = [l.strip().split(',') for l in open(sys.argv[2])][1:][:int(sys.argv[4]) if len(sys.argv) > 4 else 10000]
out = []
for r in rows:
    i = gi[int(r[0])]; nz = np.nonzero(M[i])[0]
    out.append(dict(g=int(r[0]), x=float(r[1]), y=float(r[2]), c=int(r[4]), l=float(r[5]), deck=[[cards[k], int(M[i, k])] for k in nz]))
json.dump(out, open(sys.argv[3], 'w'), separators=(',', ':')); print(len(out))
