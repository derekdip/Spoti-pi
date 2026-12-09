"""Step toward the proof: (a) relate chi_j(1+i) (TWC convention, exponent j*ind1i mod 12) to the quartic residue symbol
[(1+i)/lam]_4 = (1+i)^((p-1)/4) mod lam; (b) supplementary law: [(1+i)/lam]_4 = i^((a-b-b^2-1)/4) for lam=a+bi primary;
(c) FINITE CHECK over all primary lam mod pi^K (K large enough for both sides): i in W2(lam^k) <=> Asai class."""
import json, collections
from twc16_selmer import gm, gpow, gdivexact, val, PI
from twc7_lfun import primary
from twc18_reduce import A, key
Y = {}
for f in ("twc17_y_13_10000.json", "twc17_y_10000_20000.json"): Y.update(json.load(open(f)))
I4 = {0: 1, 1: "i", 2: -1, 3: "-i"}
def quart(p, lam):
    r = (-lam[0] * pow(lam[1], -1, p)) % p; v = pow((1 + r) % p, (p - 1) // 4, p)
    return next(e for e in range(4) if v == pow(r, e, p))          # (1+i)^((p-1)/4) = i^e mod lam
def supp(a, b): return ((a - b - b * b - 1) // 4) % 4
rel = collections.Counter(); sup_ok = 0; n = 0
for p, d in Y.items():
    p = int(p); lam = primary(p); e = quart(p, lam); n += 1; sup_ok += e == supp(*lam)
    rel[(d["ind1i"] % 4, e)] += 1
print("supplementary law i^((a-b-b^2-1)/4) matches direct quartic symbol:", sup_ok, "/", n)
print("(ind1i mod 4, quartic exponent e) pairs:", dict(rel))
# Asai in terms of e: chi_3(1+i) = zeta12^(3*ind) = i^ind ; chi_9(1+i) = i^(3*ind) = i^(-ind)
# so with the observed relation ind = s*e mod 4, Asai(j): p=1(16) & i^{..}=1 or p=9(16) & i^{..}=i
sgn = 1 if all(k[0] == k[1] for k in rel) else (-1 if all(k[0] == (-k[1]) % 4 for k in rel) else None)
print("relation ind1i = sgn * e mod 4, sgn =", sgn)
def asai(j, p16, e):
    x = (sgn * e * (1 if j == 3 else 3)) % 4                  # chi_j(1+i) = i^x
    return (p16 == 1 and x == 0) or (p16 == 9 and x == 1)
# (c) finite check: primary lam = a + b i, a odd, b even, lam = 1 mod (2+2i); enumerate a,b mod 2^M
M = 6; mism = []; cnt = collections.Counter()
for a in range(1, 2 ** M, 2):
    for b in range(0, 2 ** M, 2):
        lam = (a, b)
        if gdivexact((a - 1, b), (2, 2)) is None: continue      # primary
        p16 = (a * a + b * b) % 16
        if p16 not in (1, 9): continue                          # p = 1 mod 8 regime
        e = supp(a, b)
        for j, k in ((9, 1), (3, 3)):
            D = gpow(lam, k); lhs = "i" in A[key(D)]; rhs = asai(j, p16, e)
            cnt[(j, lhs, rhs)] += 1
            if lhs != rhs: mism.append((a, b, j))
print("finite check over primary lam mod 2^%d with p = 1 mod 8:" % M, dict(cnt), "| mismatches:", mism[:10])
# is 2^M enough? both sides must be functions of lam mod 2^M: check stability M=5 vs 6 by recomputing with M=5 reps lifted
