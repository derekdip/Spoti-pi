"""Root numbers / central values of L(s, psi * chi_j), chi_j of order | 12 and conductor lambda (primary, N lambda = p)."""
import sys, json, cmath
import cypari2, sympy as sp
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9, silent=True); pari.set_real_precision(30)
from twc7_onishi import cl_np
def primary(p):
    R = int(p ** .5) + 2
    return next((a, b) for a in range(-R, R) for b in range(-R, R) if a * a + b * b == p and (a - 1 + b) % 4 == 0 and (b - a + 1) % 4 == 0)
def run(p, NMAX):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = int(sp.primitive_root(p))
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NMAX ** .5) + 1
    base = [0j] * (NMAX + 1); idx = {}
    pts = []
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y
            if n == 0 or n > NMAX or n % 2 == 0: continue
            if (X - 1 + Y) % 4 or (Y - X + 1) % 4: continue
            t = (X + Y * r) % p
            if t == 0: continue
            pts.append((n, complex(X, Y), ind[t] % 12))
    res = {}
    for j in range(1, 12):
        v = [0j] * NMAX
        for n, al, e in pts: v[n - 1] += al * cmath.exp(2j * cmath.pi * j * e / 12)
        vec = pari("vector(%d)" % NMAX)
        vec = pari([pari.complex(c.real, c.imag) for c in v])
        L = pari.lfuncreate([vec, 1, [0, 1], 2, 32 * p, 0])
        try:
            rr = pari.lfunrootres(L)
            eps = complex(rr[2]); val = complex(pari.lfun(L, 1))
        except cypari2.PariError as ex:
            eps, val = None, None
        res[j] = (eps, val)
    return res
if __name__ == "__main__":
    for p in [int(x) for x in sys.argv[1].split(",")]:
        NM = int(sys.argv[2]) if len(sys.argv) > 2 else 40 * p
        res = run(p, NM)
        print(p, p % 16, {j: (None if e is None else (round(e.real, 3), round(e.imag, 3)), None if v is None else f"{abs(v):.2e}") for j, (e, v) in res.items()}, flush=True)
