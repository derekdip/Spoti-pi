"""TWC-8 confirmation C1: trivial eta, canonical generator, Euler factor at 2 when unramified."""
import sys, json, cmath, time
from collections import defaultdict
import cypari2, sympy as sp
from twc7_lfun import primary
from twc7_lfun3 import isprim
from twc8_hecke import pari, elig
def canon(p, r):
    for g in range(2, p):
        if sp.n_order(g, p) == p - 1 and pow(g, (p - 1) // 4, p) == r: return g
def analyse(p):
    NM = 110 * p
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NM ** .5) + 1; pts = []
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y; t = (X + Y * r) % p
            if 0 < n <= NM and t: pts.append((n, complex(X, Y), ind[t] % 12, isprim(X, Y)))
    out = {}
    for j in range(1, 12):
        inv = (j * ind[r]) % 12 == 9   # chi_j(i) = i^{-1}: alpha*chi_j(alpha) unit-invariant
        v = [0j] * NM
        for n, al, e, pr in pts:
            if inv: v[n - 1] += al * cmath.exp(2j * cmath.pi * j * e / 12) / 4
            elif pr: v[n - 1] += al * cmath.exp(2j * cmath.pi * j * e / 12)
        vec = pari([pari.complex(c.real, c.imag) for c in v]); fe = []
        for k in range(0, 11):
            L = pari.lfuncreate([vec, 1, [0, 1], 2, 2 ** k * p, 0])
            try: pari.lfunrootres(L); fe.append((int(pari.lfuncheckfeq(L)), k, L))
            except cypari2.PariError: pass
        fe.sort(key=lambda t: t[0]); ok = fe[0][0] <= -30 and fe[1][0] >= -15
        eps = complex(pari.lfunrootres(fe[0][2])[2]) if ok else None
        out[j] = dict(ok=ok, k=fe[0][1], fe=fe[0][0], absL=abs(complex(pari.lfun(fe[0][2], 1))) if ok else None,
                      eps=None if eps is None else [eps.real, eps.imag])
    return out
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    rows = json.load(open("twc7_order12.json"))["rows"]; Z = defaultdict(dict)
    for p, F, z in rows: Z[p][F] = sorted(z)
    primes = [p for p in sorted(Z) if lo < p < hi]; res = {}; agree = tot = ne = 0; miss = []; unv = 0
    for p in primes:
        o = analyse(p); res[p] = o; unv += sum(not v["ok"] for v in o.values())
        for F in ("cl", "sl", "1/sl"):
            js = [j for j in range(1, 12) if elig(F, p, j)]
            if not js: continue
            Lz = [j for j in js if o[j]["ok"] and o[j]["absL"] < 1e-10]; Sz = [j for j in Z[p][F] if j in js]
            tot += 1; agree += Lz == Sz; ne += bool(Lz or Sz)
            if Lz != Sz: miss.append((p, F, Sz, Lz))
        print(p, p % 16, {F: Z[p][F] for F in Z[p] if Z[p][F]}, "L-zeros:", [j for j in o if o[j]["ok"] and o[j]["absL"] < 1e-10],
              "conductors 2^k:", sorted({o[j]["k"] for j in o}), flush=True)
        json.dump({str(k): v for k, v in res.items()}, open(f"twc8_confirm_{lo}_{hi}.json", "w"))
    print("C1: agree", agree, "/", tot, "| nonempty", ne, "| unvalidated", unv, "| misses", miss)
