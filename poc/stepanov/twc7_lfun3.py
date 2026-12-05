import sys, cmath, itertools, json
import cypari2, sympy as sp
from twc7_lfun import primary
pari = cypari2.Pari(); pari.allocatemem(6 * 10**9, silent=True)
# group of primary residues mod 8: alpha = x+iy (x,y mod 8) with alpha primary and odd
def isprim(X, Y): return (X - 1 + Y) % 4 == 0 and (Y - X + 1) % 4 == 0
G = sorted({(X % 8, Y % 8) for X in range(8) for Y in range(8) if isprim(X, Y)})
mul = lambda u, v: ((u[0] * v[0] - u[1] * v[1]) % 8, (u[0] * v[1] + u[1] * v[0]) % 8)
# all characters G -> mu_8 by brute force over images of a generating set
def chars():
    gens = []; span = {(1, 0)}
    for g in G:
        if g not in span:
            gens.append(g); new = set(span)
            for _ in range(8):
                new = new | {mul(s, g) for s in new}
            span = new
    out = []
    for imgs in itertools.product(range(8), repeat=len(gens)):
        table = {(1, 0): 0}; ok = True
        frontier = [(1, 0)]
        # build via words
        for _ in range(16):
            nf = []
            for s in frontier:
                for g, e in zip(gens, imgs):
                    t = mul(s, g); v = (table[s] + e) % 8
                    if t in table:
                        if table[t] != v: ok = False
                    else: table[t] = v; nf.append(t)
            frontier = nf
        if ok and len(table) == len(G): out.append(table)
    uniq = []
    for t in out:
        if t not in uniq: uniq.append(t)
    return uniq
CH = chars()
def run(p, NMAX, eta, j, cond):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = int(sp.primitive_root(p))
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NMAX ** .5) + 1; v = [0j] * NMAX
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y
            if n == 0 or n > NMAX or n % 2 == 0 or not isprim(X, Y): continue
            t = (X + Y * r) % p
            if t: v[n - 1] += complex(X, Y) * cmath.exp(2j * cmath.pi * eta[(X % 8, Y % 8)] / 8) * cmath.exp(2j * cmath.pi * j * (ind[t] % 12) / 12)
    L = pari.lfuncreate([pari([pari.complex(c.real, c.imag) for c in v]), 1, [0, 1], 2, cond, 0])
    return L
if __name__ == "__main__":
    print("primary classes mod 8:", len(G), "characters:", len(CH))
    p = int(sys.argv[1]); NM = int(sys.argv[2])
    for ci, eta in enumerate(CH):
        best = None
        for c2 in (32, 64, 128, 256, 512, 1024):
            try:
                L = run(p, NM, eta, 1, c2 * p)
                pari.lfunrootres(L); fe = int(pari.lfuncheckfeq(L))
                if best is None or fe < best[1]: best = (c2, fe)
            except cypari2.PariError: pass
        zs = []
        if best and best[1] < -15:
            for j in range(1, 12):
                L = run(p, NM, eta, j, best[0] * p)
                try:
                    pari.lfunrootres(L)
                    if abs(complex(pari.lfun(L, 1))) < 1e-8: zs.append(j)
                except cypari2.PariError: zs.append(f"e{j}")
        print(p, "eta#", ci, "best conductor 2^?*p:", best, "central zeros j:", zs, flush=True)
