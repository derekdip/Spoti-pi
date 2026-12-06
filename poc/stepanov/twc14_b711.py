"""TWC-14 follow-up: points on the {7,11} abelian surface B over K.
B(K) (x) Q  ~  non-K part of E_D(L3), D = quartic twist with character psi*chi_3, L3/K cubic of conductor lambda.
Control: D9 (character psi*chi_9) gives the {1,5} orbit instead."""
import sys, json, itertools, math
import numpy as np, sympy as sp, cypari2
from twc7_lfun import primary
from twc14_quartic import find_D
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
pari.default("parisizemax", 4 * 10**9)
def field(p):
    a, b = primary(p)
    bnf = pari.bnfinit("y^2+1"); bnr = pari.bnrinit(bnf, pari.idealhnf(bnf, pari(f"{a}+{b}*y")))
    pol = pari.polredbest(pari.bnrclassfield(bnr, 3, 2))
    pol = pari.subst(pol, pari.variable(pol), pari("y")); N = pari.nfinit(pol)
    for root in pari.nfroots(N, "x^2+1"):
        lamN = pari(f"{a}") + pari(f"{b}") * root
        fa = pari.idealfactor(N, lamN)
        if any(int(pr[2]) == 3 for pr in fa[0]):
            return N, root
    raise ValueError("no ramified embedding")
def search(N, iN, D, h, ells=40, Dn=None):
    pol = N[0]; deg = int(pari.poldegree(pol)); zk = pari.nfbasis(N[0])
    if Dn is None: Dn = pari(f"{D[0]}") + pari(f"{D[1]}") * iN
    maps = []
    for l in sp.primerange(50, 100000):
        l = int(l)
        if pari.polisirreducible(pol) and int(pari.nfdisc(pol)) % l == 0: continue
        roots = [int(pari.lift(r)) for r in pari.polrootsmod(pol, l)]
        for rho in roots:
            try:
                wb = [int(pari.lift(pari.Mod(pari.subst(w, "y", rho), l))) for w in zk]
                db = int(pari.lift(pari.Mod(pari.subst(pari.lift(Dn), "y", rho), l)))
            except cypari2.PariError: continue
            maps.append((l, wb, db))
        if len(maps) >= ells: break
    C = np.array(list(itertools.product(range(-h, h + 1), repeat=deg)), dtype=np.int64)
    pass
    keep = np.ones(len(C), dtype=bool)
    for l, wb, db in maps:
        qr = np.zeros(l, dtype=bool); qr[(np.arange(l) ** 2) % l] = True
        xb = (C[keep] @ np.array(wb, dtype=np.int64)) % l
        f = (xb * xb % l * xb - db * xb) % l
        idx = np.nonzero(keep)[0]; keep[idx[~qr[f]]] = False
        if keep.sum() == 0: break
    return [C[k] for k in np.nonzero(keep)[0]], Dn
def verify(N, iN, Dn, c):
    zk = pari.nfbasis(N[0]); x = sum(int(ci) * w for ci, w in zip(c, zk)); x = pari.nfalgtobasis(N, x)
    E = pari.ellinit([0, 0, 0, -Dn, 0], N)
    rhs = pari.nfeltadd(N, pari.nfeltpow(N, x, 3), pari.nfeltmul(N, -Dn, x))
    rt = pari.nfroots(N, pari("x^2") - pari.nfbasistoalg(N, rhs))
    if len(rt) == 0: return None
    P = [pari.nfbasistoalg(N, x), rt[0]]
    if not pari.ellisoncurve(E, P): return None
    if int(pari.ellorder(E, P)) != 0: return "torsion"
    # non-K part: P - sigma(P) non-torsion for sigma of order 3 fixing i
    for s in pari.nfgaloisconj(N):
        if pari.nfgaloisapply(N, s, iN) != iN or s == pari("x"): continue
        sP = [pari.nfgaloisapply(N, s, P[0]), pari.nfgaloisapply(N, s, P[1])]
        R = pari.ellsub(E, P, sP)
        return "nonK" if R != [0] and int(pari.ellorder(E, R)) == 0 else "fromK"
    return "noaut"
if __name__ == "__main__":
    lo, hi, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); res = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1: continue
        Ds = find_D(p); N, iN = field(p); row = {}
        for j in (3, 9):
            cand, Dn = search(N, iN, Ds[j][0], h); st = None
            for c in cand:
                v = verify(N, iN, Dn, c)
                if v == "nonK": st = ("nonK", list(map(int, c))); break
                if v and st is None: st = (v, list(map(int, c)))
            row[j] = st
        res[p] = row; print(p, row, flush=True)
    json.dump(res, open(f"twc14_b711_{lo}_{hi}_h{h}.json", "w"))
