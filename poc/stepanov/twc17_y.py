"""TWC-17: exact Y_j = |S_j|^2 / p^{j/12} for self-paired j = 3, 9 (Euler-corrected for 1/sl, as in TWC-16),
plus ind(1+i) mod 12 and p mod 16. Y is stored as an integer when within 1e-6 relative of one."""
import sys, json, math, cmath, numpy as np, sympy as sp
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
def run(p):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12; i1 = int(ind[(1 + r) % p]) % 12
    s1 = sl_c(2 * VP * t / lam); vals = {"sl": s1, "1/sl": 1 / s1, "cl": sl_c(VP / 2 - (1 - 1j) * VP * t / lam)}
    out = dict(ind1i=i1, p16=p % 16)
    for j in (3, 9):
        F = next(F for F in vals if elig(F, p, j)); v = vals[F]; scale = np.sqrt(np.sum(np.abs(v) ** 2))
        S = np.sum(np.exp(-2j * np.pi * j * e / 12) * v)
        if abs(S) < 1e-8 * scale: out[j] = (F, 0); continue
        Y = abs(S) ** 2 / p ** (j / 12)
        if F == "1/sl": Y /= abs(1 - (1 + 1j) * cmath.exp(2j * math.pi * j * i1 / 12) / 2) ** 2
        R = round(Y); out[j] = (F, R if abs(Y - R) < 1e-6 * Y else Y)
    return out
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); res = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 == 1: res[p] = run(p)
    json.dump(res, open(f"twc17_y_{lo}_{hi}.json", "w")); print("done", lo, hi, len(res))
