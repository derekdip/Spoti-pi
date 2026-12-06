"""K-level descent sweep: points on quartic twists E_{D3}, E_{D9} over Q(i) (classes {3}, {9})."""
import sys, json, sympy as sp
from twc14_descent import search, to_point, pari
from twc14_quartic import find_D
lo, hi = int(sys.argv[1]), int(sys.argv[2]); res = {}
K = pari("y^2+1")
for p in sp.primerange(lo, hi):
    p = int(p)
    if p % 12 != 1: continue
    Ds = find_D(p); row = {}
    for j in (3, 9):
        D = Ds[j][0]; Dn = pari.Mod(pari(f"{D[0]}+{D[1]}*y"), K)
        nf, zk, hits = search(K, Dn, 12, emax=6); row[j] = None
        for hh in hits:
            E, P, o = to_point(nf, zk, K, Dn, hh)
            if P is not None and o == 0: row[j] = [str(c) for c in P]; break
    res[p] = row; print(p, {j: bool(v) for j, v in row.items()}, flush=True)
json.dump(res, open(f"twc14_kquartic_{lo}_{hi}.json", "w"))
