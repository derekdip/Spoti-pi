"""Elliptic Gauss sums S_j = sum_{nu in (O/lambda)^*} chi_j(nu)^{-1} * sl(2*varpi*nu/lambda), canonical chi_j.
Compare |S_j|/sqrt(p) across j: rigid (unit-like) or spread (small cofactor)?"""
import sys, json
import mpmath as mp, sympy as sp, numpy as np
from twc7_lfun import primary
from twc8_confirm import canon
mp.mp.dps = max(mp.mp.dps, 25)
VP = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
def sl(z):
    w = mp.sqrt(2) * z
    return mp.ellipfun('sn', w, m=0.5) / mp.ellipfun('dn', w, m=0.5) / mp.sqrt(2)
FUNC = "sl"
def sums(p):
    a, b = primary(p); lam = mp.mpc(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    # residues mod lambda: integers t = 1..p-1 represent (O/lambda)^* (O/lambda = Z/p)
    vals = {t: (sl(2 * VP * t / lam) if FUNC == "sl" else 1 / sl(2 * VP * t / lam)) for t in range(1, p)}
    S = {}
    for j in range(1, 12):
        S[j] = sum(mp.expjpi(-2 * j * (ind[t] % 12) / mp.mpf(12)) * v for t, v in vals.items())
    return S
if __name__ == "__main__":
    PMAX = int(sys.argv[1]); out = {}
    for p in sp.primerange(13, PMAX):
        p = int(p)
        if p % 12 != 1: continue
        S = sums(p); out[p] = {j: [float(S[j].real), float(S[j].imag)] for j in S}
        print(p, p % 16, " ".join("%d:%.3f" % (j, float(abs(S[j]) / mp.sqrt(p))) for j in S), flush=True)
    json.dump(out, open("twc9_egs.json", "w"))
