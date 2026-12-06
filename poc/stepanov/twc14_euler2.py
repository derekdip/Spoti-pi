"""POST-HOC (TWC-14): 1/sl positions are unramified at 2, so the Gauss sum should carry the Euler factor
(1 - a_j/2), a_j = psi chi_j((1+i)) = (1+i) zeta12^{j ind(1+i)}. Divide it out and re-test P1/P2."""
import sys, json, math, cmath
import numpy as np, sympy as sp
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
from twc14_c import fit, CLASSES
def run(p):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12; v = 1 / sl_c(2 * VP * t / lam); out = {}
    i1 = int(ind[(1 + r) % p])                                   # ind(1+i mod lambda)
    scale = np.sqrt(np.sum(np.abs(v) ** 2))
    for cl in CLASSES:
        j, jp = cl[0], cl[-1]
        if not elig("1/sl", p, j): continue
        S = [np.sum(np.exp(-2j * np.pi * jj * e / 12) * v) for jj in (j, jp)]
        if min(map(abs, S)) < 1e-8 * scale: out[str(cl)] = {"raw": 0, "div": 0, "mul": 0}; continue
        Y = abs(S[0]) * abs(S[1]) / p ** ((j + jp) / 24)
        E = [abs(1 - (1 + 1j) * cmath.exp(2j * math.pi * jj * i1 / 12) / 2) for jj in (j, jp)]
        res = {}
        for name, val in (("raw", Y), ("div", Y / (E[0] * E[1])), ("mul", Y * E[0] * E[1])):
            k, c, err = fit(val); res[name] = c if err < 1e-7 else "unfit"
        out[str(cl)] = res
    return out
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); res = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 == 1: res[p] = run(p)
    json.dump(res, open(f"twc14_euler2_{lo}_{hi}.json", "w")); print("done")
