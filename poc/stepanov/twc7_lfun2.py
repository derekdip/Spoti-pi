import sys, cmath
import cypari2, sympy as sp
from twc7_lfun import primary
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9, silent=True)
etas = {"1": lambda n, X, Y: 1, "(-1/N)": lambda n, X, Y: 1 if n % 4 == 1 else -1,
        "(2/N)": lambda n, X, Y: 1 if n % 8 in (1, 7) else -1, "(-2/N)": lambda n, X, Y: 1 if n % 8 in (1, 3) else -1,
        "q4": lambda n, X, Y: 1j ** (((X - 1) // 2 + Y) % 4) if False else (1 if ((X + Y - 1) % 8) == 0 else -1)}
def run(p, NMAX, eta, cond2):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = int(sp.primitive_root(p))
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NMAX ** .5) + 1; pts = []
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y
            if n == 0 or n > NMAX or n % 2 == 0 or (X - 1 + Y) % 4 or (Y - X + 1) % 4: continue
            t = (X + Y * r) % p
            if t: pts.append((n, complex(X, Y) * etas[eta](n, X, Y), ind[t] % 12))
    out = []
    for j in range(1, 12):
        v = [0j] * NMAX
        for n, al, e in pts: v[n - 1] += al * cmath.exp(2j * cmath.pi * j * e / 12)
        L = pari.lfuncreate([pari([pari.complex(c.real, c.imag) for c in v]), 1, [0, 1], 2, cond2 * p, 0])
        try:
            pari.lfunrootres(L); val = abs(complex(pari.lfun(L, 1)))
            if val < 1e-8: out.append(j)
        except cypari2.PariError as ex:
            out.append(f"err{j}")
    return out
if __name__ == "__main__":
    for p in [int(x) for x in sys.argv[1].split(",")]:
        for eta, c2 in (("1", 32), ("(-1/N)", 64), ("(2/N)", 256), ("(-2/N)", 256)):
            try:
                print(p, eta, "central zeros at j:", run(p, 30 * p, eta, c2), flush=True)
            except Exception as ex: print(p, eta, "failed", ex)
