"""TWC-11: zero sets at order-12 positions for sl, 1/sl, cl via double-precision elliptic Gauss sums.
sl:   sum chi_j^-1(nu) sl(2 varpi nu/lambda)
1/sl: sum chi_j^-1(nu) / sl(2 varpi nu/lambda)
cl:   sum chi_j^-1(nu) cl((1-i) varpi nu/lambda),  cl(u) = sl(varpi/2 - u)   (Onishi's normalisation)"""
import sys, json
import numpy as np, sympy as sp
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
def zsets(p):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12
    s1 = sl_c(2 * VP * t / lam); c1 = sl_c(VP / 2 - (1 - 1j) * VP * t / lam)
    vals = {"sl": s1, "1/sl": 1 / s1, "cl": c1}; out = {}
    for F, v in vals.items():
        scale = np.sqrt(np.sum(np.abs(v) ** 2))
        z = []; el = []
        for j in range(1, 12):
            if not elig(F, p, j): continue
            el.append(j); S = np.sum(np.exp(-2j * np.pi * j * e / 12) * v)
            if abs(S) < 1e-8 * scale: z.append(j)
        out[F] = (z, el)
    return out
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); res = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1: continue
        res[p] = zsets(p)
        if p % 1000 < 12: print(p, flush=True)
    json.dump(res, open(f"twc11_zeros_{lo}_{hi}.json", "w"))
