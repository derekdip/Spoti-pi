import sys, json
from collections import Counter
import numpy as np, sympy as sp
from twc6_scan import sl_np, recip
from twc7_onishi import cl_np, minres
conj = {j: next(k for k in range(12) if k % 4 == j % 4 and (k + j) % 3 == 0) for j in range(12)}
tally = Counter(); pos = Counter(); paired = Counter(); small = {}
rows = []
for p in sp.primerange(13, int(sys.argv[1])):
    p = int(p)
    if p % 12 != 1: continue
    m = (p - 1) // 12
    a = [int(x) for x in sl_np(p, p - 2)]; b = [int(x) for x in recip(p, np.array(a, dtype=np.int64))]; D = cl_np(p, p - 1)
    fac = [1]
    for n in range(1, p): fac.append(fac[-1] * n % p)
    ser = {"sl": (lambda d: a[d] if d < len(a) else None, 1), "1/sl": (lambda d: b[d + 1] if d + 1 < len(b) else None, 3),
           "cl": (lambda d: D[d] if d < p else None, 0)}
    for F, (get, r) in ser.items():
        js = [j for j in range(1, 12) if (j * m) % (4 if F != "cl" else 2) == (r if F != "cl" else 0) and get(j * m) is not None]
        z = [j for j in js if get(j * m) == 0]
        for j in js: pos[(F, j)] += 1
        for j in z:
            tally[(F, j)] += 1
            if conj[j] != j: paired[(F, j, conj[j] in z)] += 1
        # size of normalized integer n!*coef as minimal residue
        for j in js:
            v = get(j * m)
            if v: small.setdefault((F, j), []).append(abs(minres(v * fac[j * m], p)) / p)
        rows.append((p, F, z))
print("conjugation map j -> j':", conj)
print("zero counts / positions tested, by (F, j):")
for k in sorted(pos): print("  ", k, tally[k], "/", pos[k])
print("for zeros at non-self-conjugate j: partner also zero?", dict(paired))
print("median |minres(n! coef)|/p by (F,j) (random would be ~0.25):", {k: round(float(np.median(v)), 3) for k, v in sorted(small.items())})
exp = sum(pos[k] / 1 for k in pos)  # positions
json.dump(dict(rows=rows), open("twc7_order12.json", "w"))
