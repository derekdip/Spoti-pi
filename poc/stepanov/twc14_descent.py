"""2-isogeny descent search on y^2 = x^3 - D x over a number field N (and on the isogenous y^2 = x^3 + 4D x).
x = d a^2 / e^2 with d in S-units mod squares (S = primes over 2 and over D); need d a^4 - (D/d) e^4 = square."""
import itertools, numpy as np, sympy as sp, cypari2
from twc14_b711 import pari
def setup(pol, Dn, ells=40):
    bnf = pari.bnfinit(pol, 1); nf = bnf[6]
    S = list(pari.idealprimedec(nf, 2))
    fa = pari.idealfactor(nf, Dn); S += [pr for pr in fa[0] if pr not in S]
    su = pari.bnfsunit(bnf, S)
    gens = list(su[0]) + [pari.nfbasistoalg(nf, u) for u in bnf[7][4]]   # S-units + fundamental units
    tu = bnf[7][3][1]; gens.append(pari.nfbasistoalg(nf, tu))           # torsion generator
    D = []
    for bits in itertools.product((0, 1), repeat=len(gens)):
        d = pari(1)
        for g, b in zip(gens, bits):
            if b: d = d * g
        D.append(pari.Mod(pari.lift(pari.Mod(d, pol)), pol))
    zk = pari.nfbasis(pol); deg = len(zk); maps = []
    for l in sp.primerange(30, 10**6):
        l = int(l)
        if (int(pari.nfdisc(pol)) % l) == 0: continue
        for rho in pari.polrootsmod(pol, l):
            rho = int(pari.lift(rho))
            try:
                ev = lambda z: int(pari.lift(pari.Mod(pari.subst(pari.lift(z), "y", rho), l)))
                wb = [ev(w) for w in zk]; Db = ev(Dn); dbs = [ev(d) for d in D]
                if Db == 0 or 0 in dbs: continue
            except cypari2.PariError: continue
            maps.append((l, wb, Db, dbs))
        if len(maps) >= ells: break
    return nf, zk, D, maps
def search(pol, Dn, h, emax=1, ells=40):
    nf, zk, Dl, maps = setup(pol, Dn, ells); deg = len(zk)
    A = np.array(list(itertools.product(range(-h, h + 1), repeat=deg)), dtype=np.int64)
    A = A[np.any(A != 0, 1)]
    E = [np.array(c, dtype=np.int64) for c in itertools.product(range(-emax, emax + 1), repeat=deg) if any(c)]
    E = [e for e in E if e[np.nonzero(e)[0][0]] > 0][: 1 if emax == 1 and deg > 2 else None]
    if deg <= 2 or emax > 1: pass
    hits = []
    for sgn, DD in ((1, Dn), (-4, -4 * Dn)):          # E_D and isogenous E_{-4D}
        for k, d in enumerate(Dl):
            for e in (E if deg <= 2 else [np.eye(deg, dtype=np.int64)[0]]):
                keep = np.ones(len(A), bool)
                for l, wb, Db, dbs in maps:
                    qr = np.zeros(l, bool); qr[(np.arange(l) ** 2) % l] = True
                    Dd = (Db * (1 if sgn == 1 else -4)) % l; dd = dbs[k]
                    ab = (A[keep] @ np.array(wb)) % l; eb = int(e @ np.array(wb)) % l
                    a2 = ab * ab % l; a4 = a2 * a2 % l
                    g = (dd * a4 - Dd * pow(dd, -1, l) * pow(eb, 4, l)) % l
                    idx = np.nonzero(keep)[0]; keep[idx[~qr[g]]] = False
                    if not keep.any(): break
                for i in np.nonzero(keep)[0]:
                    hits.append((sgn, d, A[i], e))
    return nf, zk, hits
def to_point(nf, zk, pol, Dn, hit):
    sgn, d, a, e = hit
    av = sum(int(c) * w for c, w in zip(a, zk)); ev = sum(int(c) * w for c, w in zip(e, zk))
    DD = Dn if sgn == 1 else -4 * Dn
    x = pari.Mod(pari.lift(pari.Mod(d * av ** 2 / ev ** 2, pol)), pol)
    E = pari.ellinit([0, 0, 0, -pari.lift(DD) if sgn == 1 else 4 * pari.lift(Dn), 0], nf)
    rhs = pari.lift(x ** 3 - DD * x)
    rt = pari.nfroots(nf, pari("x^2") - rhs)
    if len(rt) == 0: return None, None, None
    P = [pari.lift(x), rt[0]]
    if not pari.ellisoncurve(E, P): return None, None, None
    return E, P, int(pari.ellorder(E, P))
if __name__ == "__main__":
    from twc14_quartic import find_D
    from twc7_lfun import primary
    for p in (601, 1201, 937, 61, 109, 73):
        Ds = find_D(p)
        for j in (3, 9):
            D = Ds[j][0]; Dn = pari.Mod(pari(f"{D[0]}+{D[1]}*y"), pari("y^2+1"))
            nf, zk, hits = search(pari("y^2+1"), Dn, 12, emax=6)
            pts = []
            for hh in hits:
                E, P, o = to_point(nf, zk, pari("y^2+1"), Dn, hh)
                if P is not None and o == 0: pts.append(P); break
            print("K-level", p, "j", j, "candidates", len(hits), "infinite-order point:", pts[:1], flush=True)
