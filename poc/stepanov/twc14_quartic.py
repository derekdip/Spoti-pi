"""Find quartic twist D (y^2 = x^3 - D x over Q(i)) whose Hecke character is psi*chi_3 or psi*chi_9, by trace matching."""
import math, sympy as sp
from twc7_lfun import primary
from twc8_confirm import canon
from twc14_rank import gmul
def count(D, q, rq):
    d = (D[0] + D[1] * rq) % q; n = 1
    for x in range(q):
        v = (x * x * x - d * x) % q
        n += 1 if v == 0 else (2 if pow(v, (q - 1) // 2, q) == 1 else 0)
    return n
def find_D(p, qmax=120):
    a, b = primary(p); lam = (a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    cands = {}
    for k in (1, 3):
        lk = (1, 0)
        for _ in range(k): lk = gmul(lk, lam)
        for t in range(4):
            for u in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                D = gmul(u, lk)
                for _ in range(t): D = gmul(D, (1, 1))
                cands[(k, t, u)] = D
    res = {3: [], 9: []}
    for key, D in cands.items():
        ok = {3: True, 9: True}
        for q in sp.primerange(5, qmax):
            if q % 4 != 1 or q == p: continue
            al = primary(int(q)); rq = (-al[0] * pow(al[1], -1, q)) % q
            aq = q + 1 - count(D, q, rq)
            e = ind[(al[0] + al[1] * r) % p] % 4
            for j in (3, 9):
                z = complex(*al) * (1j) ** ((j // 3) * e)          # chi_j(alpha) = i^{(j/3) ind}
                if round(2 * z.real) != aq: ok[j] = False
        for j in (3, 9):
            if ok[j]: res[j].append(D)
    return res
if __name__ == "__main__":
    for p in (13, 37, 61, 73, 97, 109):
        print(p, primary(p), find_D(p))
