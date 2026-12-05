"""TWC-9 exploration: is L(1, psi chi_j), normalized by period and Gauss sum, a small element of Z[zeta12]?"""
import sys, json, cmath
import cypari2, sympy as sp
from twc7_lfun import primary
from twc7_lfun3 import isprim
from twc8_confirm import canon
pari = cypari2.Pari(); pari.allocatemem(6 * 10**9, silent=True); pari.set_real_precision(45)
OM = pari("gamma(1/4)^2/(2*sqrt(2*Pi))")
def Lvals(p, js=range(1, 12), mult=150):
    NM = mult * p
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NM ** .5) + 1; pts = []
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y; t = (X + Y * r) % p
            if 0 < n <= NM and t: pts.append((n, X, Y, ind[t] % 12, isprim(X, Y)))
    z12 = pari("exp(2*Pi*I/12)"); out = {}
    for j in js:
        inv = (j * ind[r]) % 12 == 9
        v = [0] * NM
        for n, X, Y, e, pr in pts:
            if inv or pr: v[n - 1] += pari.complex(X, Y) * z12 ** ((j * e) % 12) / (4 if inv else 1)
        vec = pari(v)
        best = None
        for k in (2, 4, 5):
            L = pari.lfuncreate([vec, 1, [0, 1], 2, 2 ** k * p, 0])
            try:
                pari.lfunrootres(L); fe = int(pari.lfuncheckfeq(L))
                if best is None or fe < best[0]: best = (fe, k, L)
            except cypari2.PariError: pass
        # Gauss sum of chi_j on Z/p (O/lambda = Z/p via alpha -> X + Y r)
        gs = sum(z12 ** ((j * (ind[t] % 12)) % 12) * pari("exp(2*Pi*I*%d/%d)" % (t, p)) for t in range(1, p))
        out[j] = dict(fe=best[0], k=best[1], L=pari.lfun(best[2], 1), g=gs)
    return out, OM
if __name__ == "__main__":
    for p in [int(x) for x in sys.argv[1].split(",")]:
        o, OM = Lvals(p)
        for j, d in o.items():
            L, gs = d["L"], d["g"]
            cands = {"L/Om": L / OM, "L*sqrtp/Om": L * pari.sqrt(p) / OM, "L*p/Om": L * p / OM,
                     "L*g/Om": L * gs / OM, "L*conj(g)/Om": L * pari.conj(gs) / OM}
            rel = {}
            for name, v in cands.items():
                # lindep of v against Z[zeta12] basis 1, z, z^2, z^3 (z = zeta12), real and imaginary parts jointly
                basis = [v] + [pari("exp(2*Pi*I*%d/12)" % e) for e in range(4)]
                ld = pari.lindep(basis)
                rel[name] = [int(c) for c in ld]
            print(p, j, "fe", d["fe"], "k", d["k"], "|L|", float(abs(L)), {n: r for n, r in rel.items() if max(abs(c) for c in r) < 10**6}, flush=True)
