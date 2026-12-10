"""Applications Stage 0 #4 (docs/app-stage0-filters-prereg.md): Sturmian LC ladders and the Markoff cubic."""
import mpmath as mp, random, math, sympy as sp
mp.mp.dps = 60
def sec(L, C, w):  # real form of the (V,I) transfer matrix: diag(1,j)^-1 M diag(1,j)
    return mp.matrix([[1 - w * w * L * C, -w * L], [w * C, 1]])
tr = lambda M: M[0, 0] + M[1, 1]
F = lambda t: mp.acosh(abs(t) / 2)
# ---- C0b closed form
LA, CA, LB, CB, w = sp.symbols('L_A C_A L_B C_B omega', positive=True)
MA = sp.Matrix([[1 - w**2 * LA * CA, -w * LA], [w * CA, 1]]); MB = sp.Matrix([[1 - w**2 * LB * CB, -w * LB], [w * CB, 1]])
X, Y, Z = MA.trace(), MB.trace(), (MA * MB).trace()
mu = sp.factor(sp.simplify(X**2 + Y**2 + Z**2 - X * Y * Z))
print("C0b closed form: mu - 4 =", sp.factor(sp.simplify(mu - 4)))
def words(MA, MB, depth):
    """Stern-Brocot tree of Christoffel words: returns dict (nA,nB) -> matrix; mediant word = W_L W_R."""
    out = {(1, 0): MA, (0, 1): MB}; layer = [((1, 0), (0, 1))]
    for _ in range(depth):
        nl = []
        for Lk, Rk in layer:
            m = (Lk[0] + Rk[0], Lk[1] + Rk[1]); out[m] = out[Lk] * out[Rk]; nl += [(Lk, m), (m, Rk)]
        layer = nl
    return out, layer
rng = random.Random(3); worst_v = worst_f = 0; mus = []
for _ in range(20):
    pa = [mp.mpf(rng.uniform(.2, 3)) for _ in range(4)]; om = mp.mpf(rng.uniform(.1, 4))
    A, B = sec(pa[0], pa[1], om), sec(pa[2], pa[3], om)
    Wd, _ = words(A, B, 12)
    m0 = tr(A)**2 + tr(B)**2 + tr(A * B)**2 - tr(A) * tr(B) * tr(A * B); mus.append(m0)
    # Vieta along the tree: tr(W_L W_R) = trW_L trW_R - tr(W_L W_R^-1); Fricke sum on every (L, R, LR) triple
    for (a, b) in list(Wd)[:400]:
        pass
    stack = [((1, 0), (0, 1))]
    for _d in range(12):
        ns = []
        for Lk, Rk in stack:
            m = (Lk[0] + Rk[0], Lk[1] + Rk[1]); x, y, z = tr(Wd[Lk]), tr(Wd[Rk]), tr(Wd[m])
            worst_f = max(worst_f, abs((x * x + y * y + z * z - x * y * z) - m0) / (1 + abs(z) ** 2))
            ns += [(Lk, m), (m, Rk)]
        stack = ns[:256]
print("C0a worst relative Fricke deviation over 20 random filters:", mp.nstr(worst_f, 3), "| min mu:", mp.nstr(min(mus), 8))
# ---- C1 / C2.  Kink of N at m: dN(m;L) + dN(m;R) - N(m), from the fans W_L W_m^K and W_m^K W_R (exact up to lam^-2K).
# (Implementation note, fixed before evaluation: the first draft omitted the -N(m) term.)
def Wv(A, B, v):
    if v == (1, 0): return A
    if v == (0, 1): return B
    lo, hi, Ml, Mh = (1, 0), (0, 1), A, B
    while True:
        md = (lo[0] + hi[0], lo[1] + hi[1]); Mm = Ml * Mh
        if md == v: return Mm
        if v[1] * md[0] > md[1] * v[0]: lo, Ml = md, Mm
        else: hi, Mh = md, Mm
def measure(A, B, m, Lk, Rk, K=60):
    Mm, ML, MR = Wv(A, B, m), Wv(A, B, Lk), Wv(A, B, Rk); c = tr(Mm); P, Q = ML, MR
    for _ in range(K): P = P * Mm; Q = Mm * Q
    dL, dR = F(tr(P)) - K * F(c), F(tr(Q)) - K * F(c)
    mu0 = tr(A)**2 + tr(B)**2 + tr(A * B)**2 - tr(A) * tr(B) * tr(A * B)
    r = (c * c - mu0) / (c * c - 4); gp = mp.log(r) if r > 0 else mp.nan
    kinkN = dL + dR - F(c)
    # physical: gamma(alpha) = attenuation/section of the periodic chain; slopes from each fan are exact constants
    n = m[0] + m[1]; b = m[1]; g0 = F(c) / n
    def slope(V, dV):
        lv = V[0] + V[1]; return n * (dV - lv * g0) / (n * V[1] - b * lv)
    sL, sR = slope(Lk, dL), slope(Rk, dR)
    jump = abs(sR - sL)
    return c, mu0, kinkN, gp, jump, n * gp, P, Q
cases = [((1, 1), (1, 0), (0, 1)), ((2, 1), (1, 0), (1, 1)), ((3, 2), (2, 1), (1, 1))]   # alpha0 = 1/2, 1/3, 2/5
names = {(1, 1): "1/2", (2, 1): "1/3", (3, 2): "2/5"}
def fixsign(A, B): return (A if tr(A) > 0 else -A), (B if tr(B) > 0 else -B)
def min_tr(A, B, depth):
    lo = [(A, B)]; mn = min(abs(tr(A)), abs(tr(B)))
    for _ in range(depth):
        nl = []
        for (P, Q) in lo:
            M = P * Q; mn = min(mn, abs(tr(M))); nl += [(P, M), (M, Q)]
        lo = nl if len(nl) < 3000 else nl[::4]
    return mn
def run(A, B, tol, label):
    ok = 0
    for m, Lk, Rk in cases:
        c, mu0, kN, gp, jump, jp, _, _ = measure(A, B, m, Lk, Rk)
        rk = abs(kN - gp) / abs(gp) if gp == gp else mp.inf; rj = abs(jump - jp) / abs(jp) if gp == gp else mp.inf
        ok += (rk < tol and rj < tol)
        print(f"  {label} alpha0={names[m]} c={mp.nstr(c,7)} mu={mp.nstr(mu0,7)} kink={mp.nstr(kN,12)} g={mp.nstr(gp,12)} rel={mp.nstr(rk,2)}"
              f" | gamma' jump={mp.nstr(jump,10)} (nA+nB)g={mp.nstr(jp,10)} rel={mp.nstr(rj,2)}")
    return ok
print("\nC1a: all-escape regime")
params = [(1.0, 1.0, 1.7, 0.6), (0.8, 1.5, 2.0, 1.1)]; ok = 0
for pa in params:
    for om in (mp.mpf('2.6'), mp.mpf('3.3')):
        A, B = fixsign(sec(*map(mp.mpf, pa[:2]), om), sec(*map(mp.mpf, pa[2:]), om))
        print(f" params {pa} w={om} min|tr| depth15 = {mp.nstr(min_tr(A, B, 15), 5)}")
        ok += run(A, B, 1e-4, "")
print(f"C1a: {ok}/12 within 1e-4")
# ---- C1b: direct long-chain Lyapunov at alpha = 1/phi^2 vs N from Fibonacci-word convergents
import numpy as np
pa = params[0]; om = 2.6
A, B = fixsign(sec(*map(mp.mpf, pa[:2]), mp.mpf(om)), sec(*map(mp.mpf, pa[2:]), mp.mpf(om)))
W = [A, A * B]; ln = [1, 2]
while ln[-1] < 20000: W.append(W[-1] * W[-2]); ln.append(ln[-1] + ln[-2])
Nconv = [F(tr(W[k])) / ln[k] for k in range(len(W))]
alpha = (3 - 5 ** .5) / 2
An = np.array([[float(x) for x in A.tolist()[i]] for i in range(2)]); Bn = np.array([[float(x) for x in B.tolist()[i]] for i in range(2)])
v = np.array([1.0, 0.3]); s = 0.0; Nsec = 2_000_000
for k in range(Nsec):
    bit = math.floor((k + 2) * alpha) - math.floor((k + 1) * alpha)
    v = (Bn if bit else An) @ v
    if k % 20 == 19: nv = math.hypot(v[0], v[1]); s += math.log(nv); v /= nv
nv = math.hypot(v[0], v[1]); s += math.log(nv)
gd = s / Nsec
print(f"\nC1b: direct Lyapunov (2e6 sections) {gd:.8f} | N from Fibonacci words {mp.nstr(Nconv[-1], 10)}, {mp.nstr(Nconv[-2], 10)}"
      f" | rel {abs(gd - float(Nconv[-1])) / float(Nconv[-1]):.2e}")
# ---- C2a: mixed regime. Operationalised now (before looking at kinks): scan w downward from 2.6 in steps of 0.01 and take the
# first w where some approximant to depth 10 has |tr| < 2 while |c(1/2)|, |c(1/3)|, |c(2/5)| > 2.
print("\nC2a: mixed regime")
for pa in params:
    om = mp.mpf('2.6')
    while om > 0.3:
        A0, B0 = sec(*map(mp.mpf, pa[:2]), om), sec(*map(mp.mpf, pa[2:]), om); A, B = fixsign(A0, B0)
        if min_tr(A, B, 10) < 2 and all(abs(tr(Wv(A, B, m))) > 2 for m, _, _ in cases): break
        om -= mp.mpf('0.01')
    print(f" params {pa}: first mixed w = {mp.nstr(om, 4)}, min|tr| depth10 = {mp.nstr(min_tr(A, B, 10), 4)}")
    run(A, B, 1e-2, "")
