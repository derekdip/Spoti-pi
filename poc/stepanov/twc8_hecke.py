"""TWC-8: per-(eta, j) conductor-validated central values of L(s, psi*eta*chi_j); match against order-12 zero sets."""
import sys, json, cmath, time
from collections import defaultdict
import cypari2, sympy as sp
from twc7_lfun3 import CH, isprim, pari
from twc7_lfun import primary
pari.set_real_precision(30)
KS = range(0, 12)
def points(p, NM):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = int(sp.primitive_root(p))
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NM ** .5) + 1; pts = []
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y
            if n == 0 or n > NM or n % 2 == 0 or not isprim(X, Y): continue
            t = (X + Y * r) % p
            if t: pts.append((n, complex(X, Y), (X % 8, Y % 8), ind[t] % 12))
    return pts
def lvec(pts, NM, eta, j):
    v = [0j] * NM
    for n, al, c8, e in pts: v[n - 1] += al * cmath.exp(2j * cmath.pi * (eta[c8] / 8 + j * e / 12))
    return pari([pari.complex(c.real, c.imag) for c in v])
def analyse(p):
    NM = 110 * p if p > 100 else 15000
    pts = points(p, NM); out = {}
    for ci, eta in enumerate(CH):
        for j in range(1, 12):
            vec = lvec(pts, NM, eta, j); fe = []
            for k in KS:
                try:
                    L = pari.lfuncreate([vec, 1, [0, 1], 2, 2 ** k * p, 0]); pari.lfunrootres(L)
                    fe.append((int(pari.lfuncheckfeq(L)), k, L))
                except cypari2.PariError: pass
            fe.sort(key=lambda t: t[0])
            ok = len(fe) >= 2 and fe[0][0] <= -30 and fe[1][0] >= -15
            val = abs(complex(pari.lfun(fe[0][2], 1))) if ok else None
            out[(ci, j)] = dict(ok=ok, k=fe[0][1], fe=fe[0][0], fe2=fe[1][0] if len(fe) > 1 else None, absL=val)
    return out
def elig(F, p, j):
    d = j * (p - 1) // 12
    return d % 2 == 0 if F == "cl" else d % 4 == (1 if F == "sl" else 3)
if __name__ == "__main__":
    PMAX = int(sys.argv[1])
    rows = json.load(open("twc7_order12.json"))["rows"]; Z = defaultdict(dict)
    for p, F, z in rows: Z[p][F] = sorted(z)
    primes = [p for p in sorted(Z) if p < PMAX]
    res = {}; t0 = time.time()
    for p in primes:
        o = analyse(p)
        res[p] = {f"{ci},{j}": v for (ci, j), v in o.items()}
        zs = {ci: [j for j in range(1, 12) if o[(ci, j)]["ok"] and o[(ci, j)]["absL"] < 1e-10] for ci in range(len(CH))}
        bad = sum(not v["ok"] for v in o.values())
        print(p, p % 16, round(time.time() - t0), "series:", Z[p], "| L-zeros:", zs, "| unvalidated:", bad, flush=True)
        json.dump(res, open("twc8_raw.json", "w"))
    # scoring
    nval = sum(v["ok"] for r in res.values() for v in r.values()); ntot = sum(len(r) for r in res.values())
    print("H3 validated", nval, "/", ntot, round(nval / ntot, 4))
    score = {}
    for F in ("cl", "sl", "1/sl"):
        for ci in range(len(CH)):
            agree = agree_ne = ne = unk = 0
            for p in primes:
                js = [j for j in range(1, 12) if elig(F, p, j)]
                if not js: continue
                if any(not res[p][f"{ci},{j}"]["ok"] for j in js): unk += 1; continue
                Lz = [j for j in js if res[p][f"{ci},{j}"]["absL"] < 1e-10]; Sz = [j for j in Z[p][F] if j in js]
                hit = Lz == Sz; agree += hit
                if Sz or Lz: ne += 1; agree_ne += hit
            score[(F, ci)] = (agree, len(primes), ne, agree_ne, unk)
            print(F, "eta#", ci, "agree", agree, "/", len(primes), "| nonempty-either", agree_ne, "/", ne, "| unvalidated primes", unk)
    json.dump({f"{F}|{ci}": s for (F, ci), s in score.items()}, open("twc8_score.json", "w"))
