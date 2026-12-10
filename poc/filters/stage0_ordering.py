"""Applications Stage 0 #5 (docs/app-stage0-ordering-prereg.md): is the Christoffel (most even) order extremal?"""
import numpy as np, math, random, sympy as sp
rng = np.random.default_rng(7); prng = random.Random(7)
def pair(x, y, mu):  # A, B in SL2(R) with traces x, y and Fricke sum mu (tr AB = z, larger root)
    d = x * x * y * y - 4 * (x * x + y * y - mu)
    if d < 0: return None
    z = (x * y + math.sqrt(d)) / 2; s = (z + math.sqrt(z * z - 4)) / 2
    return np.array([[x, -1.], [1., 0.]]), np.array([[0., s], [-1 / s, y]])
def lc(L, C, w): return np.array([[1 - w * w * L * C, -w * L], [w * C, 1.]])
def fix(A, B): return (A if np.trace(A) > 0 else -A), (B if np.trace(B) > 0 else -B)
def mu_of(A, B): x, y, z = np.trace(A), np.trace(B), np.trace(A @ B); return x * x + y * y + z * z - x * y * z
def gam(t, n): t = abs(t); return math.acosh(t / 2) / n if t > 2 else 0.0
def christ(a, b):
    n = a + b; return [((k + 1) * b) // n - (k * b) // n for k in range(n)]
def trace_word(A, B, w):
    M = np.eye(2)
    for c in w: M = M @ (B if c else A)
    return np.trace(M)
def exhaustive(A, B, nmax):
    """for every composition (a,b) with a+b<=nmax: (gamma(C), min over words, max over words, all |tr|>2?)"""
    out = {}; lvl = np.array([np.eye(2)]); cnt = np.array([0])
    for n in range(1, nmax + 1):
        lvl = np.concatenate([lvl @ A, lvl @ B]); cnt = np.concatenate([cnt, cnt + 1])
        tr = np.abs(lvl[:, 0, 0] + lvl[:, 1, 1])
        for b in range(1, n):
            sel = tr[cnt == b]; g = np.where(sel > 2, np.arccosh(np.maximum(sel, 2) / 2) / n, 0.)
            gc = gam(trace_word(A, B, christ(n - b, b)), n)
            out[(n - b, b)] = (gc, g.min(), g.max(), bool((sel > 2).all()))
    return out
# ---------------- T1
print("T1: mu < 0, tr A, tr B > 2")
settings = []
while len(settings) < 4:   # physical LC settings
    p = rng.uniform(.3, 3, 4); w = rng.uniform(1, 4)
    A, B = fix(lc(p[0], p[1], w), lc(p[2], p[3], w))
    if np.trace(A) > 2 and np.trace(B) > 2 and mu_of(A, B) < 0: settings.append(("LC", A, B))
while len(settings) < 8:
    x, y = rng.uniform(2.05, 6, 2); mu = -rng.uniform(.1, 40); P = pair(x, y, mu)
    if P: settings.append(("generic", *P))
viol = 0; ncomp = 0
for name, A, B in settings:
    ex = exhaustive(A, B, 16)
    v = sum(1 for (gc, gmin, gmax, _) in ex.values() if gmin < gc * (1 - 1e-10)); viol += v; ncomp += len(ex)
    print(f"  {name:8s} mu={mu_of(A, B):9.3f} trA={np.trace(A):.3f} trB={np.trace(B):.3f}  compositions {len(ex)}  Christoffel not minimal: {v}")
sv = 0
for name, A, B in settings:
    for _ in range(1250):
        a = prng.randint(1, 59); b = 60 - a; w = [0] * a + [1] * b; prng.shuffle(w)
        sv += gam(trace_word(A, B, w), 60) < gam(trace_word(A, B, christ(a, b)), 60) * (1 - 1e-10)
print(f"T1 exhaustive (a+b<=16): {viol} violations over {ncomp} (setting, composition) cases; random shuffles n=60: {sv}/10000 violations")
# ---------------- T2
print("\nT2: mu > 4, all-stopband compositions")
s2 = []
while len(s2) < 8:
    x, y = rng.uniform(2.2, 6, 2); mu = rng.uniform(4.5, 30); P = pair(x, y, mu)
    if P: s2.append(P)
tot = ismax = ismin = 0
for A, B in s2:
    ex = exhaustive(A, B, 14); m = [k for k, v in ex.items() if v[3]]
    mx = sum(ex[k][0] >= ex[k][2] * (1 - 1e-10) for k in m); mn = sum(ex[k][0] <= ex[k][1] * (1 + 1e-10) for k in m)
    tot += len(m); ismax += mx; ismin += mn
    print(f"  mu={mu_of(A, B):7.3f}  all-stopband compositions {len(m):3d}  Christoffel is max: {mx}  is min: {mn}")
print(f"T2 (P2a needs >=95% max): Christoffel max in {ismax}/{tot} = {ismax / max(tot, 1):.1%}; min in {ismin}/{tot}")
# ---------------- T3
print("\nT3: scan mu (x, y in {(2.5,3), (3,4.5), (2.2,2.4)}), exhaustive a+b<=14, all-stopband compositions only")
for mu in (-2, -0.5, 0.0, 0.5, 1, 2, 3, 3.5, 3.9, 4.0, 4.1, 5, 8):
    row = []
    for x, y in ((2.5, 3), (3, 4.5), (2.2, 2.4)):
        P = pair(x, y, mu)
        if P is None: row.append("n/a"); continue
        ex = exhaustive(*P, 14); m = [k for k, v in ex.items() if v[3]]
        mn = sum(ex[k][0] <= ex[k][1] * (1 + 1e-10) for k in m); mx = sum(ex[k][0] >= ex[k][2] * (1 - 1e-10) for k in m)
        row.append(f"min {mn}/{len(m)} max {mx}")
    print(f"  mu={mu:5}: " + " | ".join(row))
# ---------------- T4
print("\nT4: closed forms of mu - 4")
w, d1, d2, n1, n2, k1, k2, m1, m2 = sp.symbols('omega delta1 delta2 n1 n2 kappa1 kappa2 m1 m2', positive=True)
s1, s2_ = sp.symbols('s1 s2', positive=True)
def mu_sym(A, B): return sp.factor(sp.simplify((A.trace()**2 + B.trace()**2 + (A * B).trace()**2 - A.trace() * B.trace() * (A * B).trace()) - 4))
# (b) mass-spring: state (u, f). spring (stiffness s): u2 = u1 - f/s; mass m: f2 = f1 + m w^2 u  (sign absorbed)
spring = lambda s: sp.Matrix([[1, -1 / s], [0, 1]]); mass = lambda m: sp.Matrix([[1, 0], [m * w**2, 1]])
print("  (b) mass-spring cell (spring then mass):", mu_sym(mass(m1) * spring(s1), mass(m2) * spring(s2_)))
lay = lambda d, n: sp.Matrix([[sp.cos(d), -sp.sin(d) / n], [n * sp.sin(d), sp.cos(d)]])
print("  (c) two uniform propagating layers:", sp.factor(sp.simplify(sp.trigsimp(mu_sym(lay(d1, n1), lay(d2, n2))))))
ev = lambda d, k: sp.Matrix([[sp.cosh(d), sp.sinh(d) / k], [k * sp.sinh(d), sp.cosh(d)]])
print("  (d) two evanescent layers:", sp.factor(sp.simplify(mu_sym(ev(d1, k1), ev(d2, k2)))))
print("  (e) one propagating + one evanescent:", sp.factor(sp.simplify(mu_sym(lay(d1, n1), ev(d2, k2)))))
# ---------------- T5
print("\nT5: effect size, random shuffles vs Christoffel, n = 60 (LC settings of T1 + two 'sensible' LC settings, components within 3x)")
extra = []
for p, wv in (((1.0, 1.0, 2.0, 0.4), 2.4), ((1.0, 1.0, 0.5, 1.8), 2.6)):
    A, B = fix(lc(*p[:2], wv), lc(*p[2:], wv)); extra.append((f"LC {p} w={wv}", A, B))
for name, A, B in [(f"T1 setting {i}", A, B) for i, (nm, A, B) in enumerate(settings[:4])] + extra:
    a, b = 36, 24; gc = gam(trace_word(A, B, christ(a, b)), 60); ex = []
    for _ in range(1000):
        w_ = [0] * a + [1] * b; prng.shuffle(w_); ex.append(gam(trace_word(A, B, w_), 60) / gc - 1)
    cl = gam(trace_word(A, B, [0] * a + [1] * b), 60) / gc - 1
    print(f"  {name}: mu={mu_of(A, B):8.2f} gamma_C={gc:.4f}  median excess of shuffles {np.median(ex):+.2%}  clustered A^36B^24 {cl:+.2%}  min excess {min(ex):+.2%}")
