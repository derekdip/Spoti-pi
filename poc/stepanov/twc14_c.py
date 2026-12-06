"""TWC-14 P1/P2: cofactor c for every class and series, p = 1 mod 12."""
import sys, json, math
import numpy as np, sympy as sp
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
CLASSES = [(1, 5), (2, 10), (4, 8), (7, 11), (3,), (6,), (9,)]
def fit(Y):
    best = None
    for k2 in range(-10, 80):
        c = Y / 2 ** (k2 / 2)
        if c < 0.5: break
        rr = round(c)
        if rr % 2 == 1:
            err = abs(c - rr) / c
            if best is None or err < best[2]: best = (k2 / 2, rr, err)
    return best
def run(p):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12
    s1 = sl_c(2 * VP * t / lam); c1 = sl_c(VP / 2 - (1 - 1j) * VP * t / lam)
    vals = {"sl": s1, "1/sl": 1 / s1, "cl": c1}; out = {}
    for F, v in vals.items():
        scale = np.sqrt(np.sum(np.abs(v) ** 2))
        S = {j: np.sum(np.exp(-2j * np.pi * j * e / 12) * v) for j in range(1, 12)}
        for cl in CLASSES:
            j = cl[0]; jp = cl[-1]
            if not elig(F, p, j): continue
            if min(abs(S[j]), abs(S[jp])) < 1e-8 * scale: out[f"{F}{cl}"] = 0; continue
            Y = abs(S[j]) * abs(S[jp]) / p ** ((j + jp) / 24)
            k, c, err = fit(Y); out[f"{F}{cl}"] = c if err < 1e-7 else ("unfit", Y)
    return out
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); res = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 == 1: res[p] = run(p)
    json.dump(res, open(f"twc14_c_{lo}_{hi}.json", "w"))
    print("done", lo, hi, len(res))
