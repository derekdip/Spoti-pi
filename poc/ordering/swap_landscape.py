"""Exploratory: structure of trace over cyclic words of fixed composition, under adjacent (cyclic) swaps AB <-> BA.
Question: in the crossing case (mu<4) is every local minimum under single swaps the Christoffel class (no spurious minima)?
In the co-parallel case (mu>4) is every local maximum Christoffel? Identity used: tr(X A B Y) - tr(X B A Y) = tr((AB-BA) Y X)."""
import numpy as np, math, itertools
rng = np.random.default_rng(2)
def pair(x, y, mu):
    d = x * x * y * y - 4 * (x * x + y * y - mu)
    if d < 0: return None
    z = (x * y + math.sqrt(d)) / 2; s = (z + math.sqrt(z * z - 4)) / 2
    return np.array([[x, -1.], [1., 0.]]), np.array([[0., s], [-1 / s, y]])
def canon(w):  # cyclic class representative
    n = len(w); return min(tuple(w[i:] + w[:i]) for i in range(n))
def tr(A, B, w):
    M = np.eye(2)
    for c in w: M = M @ (B if c else A)
    return np.trace(M)
def christ(a, b): n = a + b; return [((k + 1) * b) // n - (k * b) // n for k in range(n)]
def neighbors(w):
    n = len(w); out = []
    for i in range(n):
        j = (i + 1) % n
        if w[i] != w[j]:
            v = list(w); v[i], v[j] = v[j], v[i]; out.append(canon(v))
    return out
for mu in (-5., 1., 3., 3.9, 4.5, 8.):
    bad = tot = 0
    for _ in range(6):
        x, y = rng.uniform(2.2, 5, 2); P = pair(x, y, mu)
        if P is None: continue
        A, B = P
        for n in range(4, 15):
            for b in range(1, n):
                classes = {canon(list(c)) for c in itertools.combinations(range(n), b) for _ in [0]} if False else None
                ws = set()
                for comb in itertools.combinations(range(n), b):
                    w = [0] * n
                    for i in comb: w[i] = 1
                    ws.add(canon(w))
                T = {w: tr(A, B, list(w)) for w in ws}; C = canon(christ(n - b, b))
                if mu < 4: locs = [w for w in ws if all(T[v] >= T[w] - 1e-12 * abs(T[w]) for v in neighbors(list(w)))]
                else: locs = [w for w in ws if all(T[v] <= T[w] + 1e-12 * abs(T[w]) for v in neighbors(list(w)))]
                tot += 1; bad += any(w != C for w in locs)
    print(f"mu={mu}: compositions with a spurious local {'min' if mu < 4 else 'max'} under single swaps: {bad}/{tot}")
