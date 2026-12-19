"""Pool the chunk files of extract.py into effects.json. ``python -I combine.py <chunk folder> effects.json``

For item X, checkpoint c: `per_offer[m]` = (metric m in runs offered X) - (same stratum, not offered), pooled over
chunks; `got` is that difference in copies of X picked up by floor c, so `per_copy` = per_offer / got (Wald). The
standard error is the delete-one-chunk jackknife.
"""
import glob
import json
import pickle
import sys
from collections import defaultdict

import numpy as np


def main(folder, out):
    chunks = [pickle.load(open(p, "rb")) for p in sorted(glob.glob(folder + "/c*.pkl"))]
    n = len(chunks)
    effects = []
    for key in chunks[0]["offers"]:
        uni, c = key
        items = set().union(*[ch["offers"][key] for ch in chunks])
        for item in sorted(items):
            metrics = next(ch["offers"][key][item] for ch in chunks if item in ch["offers"][key])
            a = np.array([[ch["offers"][key].get(item, {}).get(m, [0, 0]) for m in metrics] for ch in chunks])  # chunk, metric, num/den
            tot = a.sum(0)
            if tot[0, 1] < 500:
                continue
            names = list(metrics)
            est = tot[:, 0] / tot[:, 1]
            loo = (tot[None] - a)
            loo = loo[:, :, 0] / np.maximum(loo[:, :, 1], 1e-9)
            se = lambda x: float(np.sqrt((n - 1) / max(n, 1) * ((x - x.mean(0)) ** 2).sum(0)))
            got = names.index("got")
            row = {"universe": uni, "floor": c, "item": item, "offers": int(tot[0, 1]), "got": float(est[got]),
                   "got_se": se(loo[:, got])}
            for i, m in enumerate(names):
                if i == got:
                    continue
                row[m], row[m + "_se"] = float(est[i]), se(loo[:, i])
                if row["got"] > 0.02:
                    row[m + "_per"] = float(est[i] / est[got])
                    row[m + "_per_se"] = se(loo[:, i] / loo[:, got])
            effects.append(row)
    behaviour = {}
    for name in ("skip", "purge", "events", "deck"):
        total = defaultdict(lambda: None)
        for ch in chunks:
            width = {"skip": 4, "purge": 2, "events": 4, "deck": 2}[name]
            for r in ch[name]:
                k, v = tuple(r[:width]), np.array(r[width:], np.int64)
                total[k] = v if total[k] is None else total[k] + v
        behaviour[name] = [[*k, *map(int, v)] for k, v in total.items()]
    json.dump({"chunks": n, "games": sum(ch["games"] for ch in chunks), "effects": effects, **behaviour}, open(out, "w"))
    print(n, "chunks,", len(effects), "effects")


if __name__ == "__main__":
    main(*sys.argv[1:])
