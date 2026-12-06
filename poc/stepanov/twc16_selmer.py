"""TWC-16b: 2-Selmer rank of E^lam: y^2 = x(x-lam)(x+lam) over Q(i) by full 2-descent (exact Gaussian arithmetic)."""
import sys, json, random, itertools
import sympy as sp
from twc7_lfun import primary
def gm(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def gpow(x, n):
    r = (1, 0)
    for _ in range(n): r = gm(r, x)
    return r
def gsub(x, y): return (x[0] - y[0], x[1] - y[1])
def gdivexact(x, d):
    n = d[0]**2 + d[1]**2; a = x[0]*d[0] + x[1]*d[1]; b = x[1]*d[0] - x[0]*d[1]
    if a % n or b % n: return None
    return (a // n, b // n)
PI = (1, 1)
def val(x, pr):
    if x == (0, 0): return 10**9
    v = 0
    while True:
        q = gdivexact(x, pr)
        if q is None: return v, x
        x = q; v += 1
# ---- class at the place over 2: (v mod 2, unit mod pi^5 modulo squares)
MOD5 = gpow(PI, 5)        # (-4,-4): Z[i]/(4+4i) has 32 residues
def red5(x):
    # reduce Gaussian integer modulo (4+4i): use basis a mod 8? (4+4i) lattice = {(4a-4b, 4a+4b)}; canonical rep via x mod 8 and parity trick
    a, b = x; return ((a % 8), (b % 8)) if ((a % 8) + (b % 8)) % 2 == 0 or True else None
def eq5(x, y):
    return gdivexact(gsub(x, y), MOD5) is not None
UNITS5 = [(a, b) for a in range(8) for b in range(8) if (a + b) % 2 == 1]
REPS5 = []
for u in UNITS5:
    if not any(eq5(u, w) for w in REPS5): REPS5.append(u)
SQ5 = []
for u in REPS5:
    s = gm(u, u)
    if not any(eq5(s, w) for w in SQ5): SQ5.append(s)
CLS = []   # unit classes mod squares: list of representatives
def ucls2(u):
    for k, c in enumerate(CLS):
        for s in SQ5:
            if eq5(u, gm(c, s)): return k
    CLS.append(u); return len(CLS) - 1
def cls2(x):
    v, u = val(x, PI); return (v % 2, ucls2(u))
# ---- class at lambda: (v mod 2, legendre of unit part)
def cls_l(x, lam, r, p):
    v, u = val(x, lam); t = (u[0] + u[1] * r) % p
    return (v % 2, 1 if pow(t, (p - 1) // 2, p) == 1 else -1)
def local_image(clsf, pr, mu, K0, samples=6000, rng=None):
    img = set(); M = gm(mu, gpow(pr, K0))
    for _ in range(samples):
        k = rng.randint(-4, 6)
        u = (rng.randint(-60, 60), rng.randint(-60, 60))
        if u == (0, 0) or val(u, pr)[0] > 0: continue
        if rng.random() < 0.3:                      # sample near +-mu to probe deep cancellation
            u = gsub(mu if rng.random() < .5 else (-mu[0], -mu[1]), gm(gpow(pr, rng.randint(1, 6)), u))
            k = 0
        X = gm(gpow(pr, k + K0), u)
        a, b, c = X, gsub(X, M), (X[0] + M[0], X[1] + M[1])
        if (0, 0) in (a, b, c): continue
        ca, cb, cc = clsf(a), clsf(b), clsf(c)
        # need a*b*c square (y exists):
        prod = clsf(gm(gm(a, b), c))
        if prod != clsf((1, 0)): continue
        img.add((ca, cb))
    return img
def selmer(p, seed=1):
    a, b = primary(p); lam = (a, b); r = (-a * pow(b, -1, p)) % p; rng = random.Random(seed + p)
    cl_l = lambda x: cls_l(x, lam, r, p)
    # torsion images
    mu = lam; m2 = gm(mu, mu)
    tors = [((1, 0), (1, 0)), (gm((-1, 0), m2), (-mu[0], -mu[1])), (mu, gm((2, 0), m2)), ((-mu[0], -mu[1]), gm((-2, 0), mu))]
    I2 = local_image(cls2, PI, mu, 12, rng=rng) | {(cls2(t[0]), cls2(t[1])) for t in tors}
    IL = local_image(cl_l, lam, mu, 6, rng=rng) | {(cl_l(t[0]), cl_l(t[1])) for t in tors}
    G = []
    for e in itertools.product((0, 1), repeat=3):
        d = (1, 0)
        for g, ee in zip([(0, 1), PI, lam], e):
            if ee: d = gm(d, g)
        G.append(d)
    sel = [(d1, d2) for d1 in G for d2 in G if (cls2(d1), cls2(d2)) in I2 and (cl_l(d1), cl_l(d2)) in IL]
    n = len(sel); dim = n.bit_length() - 1
    return dict(I2=len(I2), IL=len(IL), sel=n, s=dim - 2, valid=(len(I2) == 16 and len(IL) == 4 and n & (n - 1) == 0))
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); out = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1: continue
        out[p] = selmer(p)
        if p < 400 or not out[p]["valid"]: print(p, out[p], flush=True)
    json.dump(out, open(f"twc16_selmer_{lo}_{hi}.json", "w")); print("done", len(out))
