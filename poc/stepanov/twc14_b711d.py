"""{7,11} points via descent over L3 (degree 6). Non-K test: P - sigma(P) non-torsion."""
import sys, json, time
import sympy as sp
from twc14_b711 import pari, field
from twc14_descent import search, to_point
from twc14_quartic import find_D
def nonK(nf, E, P, iN):
    pol = nf[0]
    for s in pari.nfgaloisconj(nf):
        if s == pari("y") or pari.subst(pari.lift(iN), "y", s) % pol != pari.lift(iN) % pol: continue
        sP = [pari.subst(pari.lift(pari.Mod(c, pol)), "y", s) % pol for c in P]
        R = pari.ellsub(E, P, sP)
        return R != [0] and int(pari.ellorder(E, R)) == 0
    return None
def run(p, h):
    Ds = find_D(p); N, iN = field(p); pol = N[0]; out = {}
    for j in (3, 9):
        D = Ds[j][0]; Dn = pari.Mod(pari(f"{D[0]}") + pari(f"{D[1]}") * pari.lift(iN), pol)
        nf, zk, hits = search(pol, Dn, h); st = ("none", len(hits))
        for hh in hits:
            E, P, o = to_point(nf, zk, pol, Dn, hh)
            if P is None or o != 0: continue
            nk = nonK(nf, E, P, iN)
            st = ("nonK" if nk else "fromK", [str(c) for c in P])
            if nk: break
        out[j] = st
    return out
if __name__ == "__main__":
    ps = [int(a) for a in sys.argv[2:]]; h = int(sys.argv[1]); res = {}
    for p in ps:
        t = time.time(); res[p] = run(p, h)
        print(p, {j: (v[0], v[1] if v[0] != "nonK" else v[1][0][:80]) for j, v in res[p].items()}, round(time.time() - t), "s", flush=True)
    json.dump(res, open(f"twc14_b711d_h{h}_{ps[0]}_{ps[-1]}.json", "w"))
