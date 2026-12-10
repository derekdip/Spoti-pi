"""Exploratory: is there always a swap that lowers the trace (crossing case) AND lowers the combinatorial imbalance
I(w) = sum_L (max - min over cyclic windows of length L of the number of B's)?  If yes for all words, the Christoffel
minimality would follow from a joint-descent argument (I is minimized exactly by balanced words)."""
import numpy as np, itertools, sys
sys.argv = ["x"]
import swap_landscape as S
rng = np.random.default_rng(9)
def imb(w):
    n = len(w); ww = w + w; tot = 0
    for L in range(1, n):
        c = [sum(ww[i:i + L]) for i in range(n)]; tot += max(c) - min(c)
    return tot
def swaps(w):
    n = len(w)
    for i in range(n):
        j = (i + 1) % n
        if w[i] != w[j]:
            v = list(w); v[i], v[j] = v[j], v[i]; yield v
for mu in (-5., 1., 3.5):
    fail = tot = 0
    for _ in range(4):
        x, y = rng.uniform(2.2, 5, 2); P = S.pair(x, y, mu)
        if P is None: continue
        A, B = P
        for n in range(5, 13):
            for b in range(2, n - 1):
                ws = set()
                for comb in itertools.combinations(range(n), b):
                    w = [0] * n
                    for i in comb: w[i] = 1
                    ws.add(S.canon(w))
                C = S.canon(S.christ(n - b, b))
                for w in ws:
                    if w == C: continue
                    t, I = S.tr(A, B, list(w)), imb(list(w)); tot += 1
                    if not any(S.tr(A, B, v) < t * (1 - 1e-12) and imb(v) < I for v in swaps(list(w))): fail += 1
    print(f"mu={mu}: non-Christoffel words with no jointly-descending swap: {fail}/{tot}")
