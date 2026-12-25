"""STS-130 step 2: spherical k-means on winning final decks (numpy only).
python cluster.py win_decks.npz out.json K [seed]   -- K may be 'scan' to print inertia over k=4..24."""
import sys, json, numpy as np
d = np.load(sys.argv[1]); M = d['M'].astype(np.float32); cards = list(d['cards']); gids = d['gids']
STARTER = {'Strike', 'Defend', 'Bash'}
# not Ironclad cards: colorless (Neow / shop / event / Apotheosis-style), curses, statuses. Kept out of the clustering.
NOT_IRONCLAD = {"Ascender's Bane", 'Curse of the Bell', 'Parasite', 'Necronomicurse', 'Clumsy', 'Decay', 'Injury', 'Writhe', 'Shame', 'Doubt',
 'Pain', 'Regret', 'Normality', 'Purity', 'Bandage Up', 'Master of Strategy', 'Madness', 'Dark Shackles', 'Flash of Steel', 'Panic Button',
 'Secret Technique', 'Violence', 'Discovery', 'Thinking Ahead', 'Apotheosis', 'Dramatic Entrance', 'Blind', 'Finesse', 'Magnetism',
 'Swift Strike', 'Chrysalis', 'Good Instincts', 'Secret Weapon', 'Hand of Greed', 'Trip', 'Jack of All Trades', 'Panacea', 'Deep Breath',
 'J.A.X.', 'Metamorphosis', 'The Bomb', 'Transmutation', 'Mayhem', 'Enlightenment', 'Panache', 'Forethought', 'Impatience',
 'Sadistic Nature', 'Mind Blast', 'Apparition', 'Bite', 'Ritual Dagger'}
keep = [i for i, c in enumerate(cards) if c not in STARTER and c not in NOT_IRONCLAD]
X = np.sqrt(M[:, keep]); names = [cards[i] for i in keep]
# down-weight cards nearly every deck has (idf-ish) so clusters follow what is distinctive
X = X - X.mean(0, keepdims=True)           # centre: staples every deck holds stop dominating
X /= np.linalg.norm(X, axis=1, keepdims=True).clip(1e-9)
def kmeans(X, k, seed, it=40):
    rng = np.random.default_rng(seed); n = len(X)
    cen = X[rng.choice(n, 1)]                       # k-means++
    for _ in range(k - 1):
        dist = (1 - (X @ cen.T).max(1)).clip(1e-9).astype(np.float64); cen = np.vstack([cen, X[rng.choice(n, 1, p=dist / dist.sum())]])
    for _ in range(it):
        lab = (X @ cen.T).argmax(1)
        new = np.vstack([X[lab == j].mean(0) if (lab == j).any() else cen[j] for j in range(k)])
        new /= np.linalg.norm(new, axis=1, keepdims=True).clip(1e-9)
        if np.allclose(new, cen, atol=1e-5): break
        cen = new
    sim = X @ cen.T; lab = sim.argmax(1)
    return lab, cen, float((1 - sim.max(1)).sum())
if sys.argv[3] == 'scan':
    for k in range(4, 25, 2): print(k, round(kmeans(X, k, 0)[2], 1), flush=True)
    sys.exit()
K = int(sys.argv[3]); seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
lab, cen, _ = kmeans(X, K, seed)
has = (M[:, keep] > 0); out = []
for j in range(K):
    m = lab == j; share = has[m].mean(0); lift = share / np.clip(has.mean(0), 1e-4, 1)
    score = share * np.log2(lift.clip(1e-3))        # frequent AND distinctive
    top = np.argsort(-score)[:12]
    out.append(dict(cluster=j, n=int(m.sum()), pct=round(100 * m.mean(), 2), deck_size=round(float(M[m].sum(1).mean()), 1),
        top=[(names[i], round(float(share[i]), 2), round(float(lift[i]), 1)) for i in top]))
out.sort(key=lambda r: -r['n'])
json.dump(dict(K=K, seed=seed, clusters=out, labels=lab.tolist()), open(sys.argv[2], 'w'))
for r in out:
    print(f"\n#{r['cluster']}  n={r['n']} ({r['pct']}%)  avg deck {r['deck_size']}")
    print('   ' + ', '.join(f"{n} {s:.0%}(x{l})" for n, s, l in r['top']))
