"""TWC-12 theta screen: is "order-12 central zero at p" <=> r_Q1(m) = kappa * r_Q2(m) for diagonal ternary forms?
Train on p < 50000 (exact zero pattern required), test on 50000 <= p < 200000."""
import json, glob, itertools
import numpy as np
from fractions import Fraction
conj = {j: next(k for k in range(12) if k % 4 == j % 4 and (k + j) % 3 == 0) for j in range(12)}
R = {}
for f in glob.glob("twc11_zeros_*.json"): R.update({int(k): v for k, v in json.load(open(f)).items()})
# targets: one binary label per (series, orbit) per prime
targets = {}
for F, orb in (("sl", (7, 11)), ("1/sl", (7, 11)), ("cl", (7, 11)), ("cl", (9,)), ("cl", (6,)), ("cl", (2, 10)), ("cl", (4, 8))):
    P, Y = [], []
    for p, d in sorted(R.items()):
        z, el = d[F]
        if orb[0] in el: P.append(p); Y.append(orb[0] in z)
    targets[(F, orb)] = (np.array(P), np.array(Y))
    print(F, orb, "primes", len(P), "zeros", int(np.sum(Y)), flush=True)
MULT = [1, 3, 4, 12]; N = 12 * 200000 + 10
D = [1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 32, 36, 48]
L = 1 << int(np.ceil(np.log2(2 * N)))
def theta1(d):
    t = np.zeros(N); x = np.arange(0, int(np.sqrt(N / d)) + 1); v = d * x * x; v = v[v < N]
    t[v[0]] += 1; t[v[1:]] += 2; return t
FT = {d: np.fft.rfft(theta1(d), L) for d in D}
need = sorted({m * p for P, _ in targets.values() for p in P for m in MULT})
idx = np.array(need)
forms = list(itertools.combinations_with_replacement(D, 3)); RV = {}
for i, (a, b, c) in enumerate(forms):
    r = np.fft.irfft(FT[a] * FT[b] * FT[c], L)[:N]
    RV[(a, b, c)] = dict(zip(need, np.rint(r[idx]).astype(np.int64)))
    if i % 100 == 0: print("forms", i, flush=True)
KAPPA = sorted({Fraction(n, d) for n in (1, 2, 3, 4, 6, 8) for d in (1, 2, 3, 4, 6, 8)})
from collections import defaultdict
hits = []
for key, (P, Y) in targets.items():
    tr = P < 50000; Z = np.where(tr & Y)[0]; NZ = np.where(tr & ~Y)[0]
    for m in MULT:
        M = {f: np.array([RV[f][m * p] for p in P]) for f in forms}
        groups = defaultdict(list)
        for f in forms:
            v = M[f][Z]
            if not v.any(): continue
            g = np.gcd.reduce(v); g = g if v[np.nonzero(v)[0][0]] > 0 else -g
            groups[tuple(v // g)].append((f, int(g)))
        for sig, fl in groups.items():
            for (f1, g1), (f2, g2) in itertools.combinations(fl, 2):
                for (fa, ga), (fb, gb) in (((f1, g1), (f2, g2)), ((f2, g2), (f1, g1))):
                    k = Fraction(ga, gb)                      # r_fa = k * r_fb on all training zeros
                    if k not in KAPPA: continue
                    eq = M[fa] * k.denominator == M[fb] * k.numerator
                    if not eq[NZ].any():
                        hits.append((key, m, fa, fb, str(k), int(np.sum(eq != Y)), int(np.sum((eq != Y) & ~tr))))
    print(key, "train-exact hits so far", len(hits), flush=True)
for h in hits[:50]: print("HIT", h)
json.dump([list(map(str, h)) for h in hits], open("twc12_theta_hits.json", "w"))
