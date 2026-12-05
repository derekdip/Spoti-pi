"""HTH-1 (docs/hth1-prereg.md): is G(L+X0, L+X1) * exp(-+beta(L+X0, L+X1)) 3-integral?"""
import mpmath as mp, json
from fractions import Fraction as Fr
from math import comb, factorial
from b4 import mu_series, m_coeffs, gm, ga, gs, gpow, integral, Z0, O1, Lser, smul

D, l = 20, 3; q = l * l
# 1. integers N_{a,b}
mp.mp.dps = 400; R = 20
pts = [mp.mpc(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
wts = [mp.exp(-mp.pi * abs(z) ** 2) for z in pts]; T0 = mp.fsum(wts)
s = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)) / mp.pi
Tc = {}
def T(a, b):
    if (a, b) not in Tc: Tc[(a, b)] = mp.fsum(wi * z ** a * mp.conj(z) ** b for wi, z in zip(wts, pts)).real / T0
    return Tc[(a, b)]
k = 1 / (2 * mp.pi); N = {}
for a in range(D + 1):
    for b in range(D + 1 - a):
        if (a - b) % 4: continue
        g = mp.fsum((-k) ** j / mp.factorial(j) * T(a - j, b - j) / (mp.factorial(a - j) * mp.factorial(b - j)) for j in range(min(a, b) + 1))
        x = g / s ** (a + b) * mp.factorial(a) * mp.factorial(b) * mp.mpf(4) ** (a + b); n = int(mp.nint(x))
        assert abs(x - n) < mp.mpf(10) ** -300
        if n: N[(a, b)] = n
print("nonzero N_{a,b}:", len(N), "; any with a+b = 2 mod 4:", any((a + b) % 4 for a, b in N))

def cpow(c, e):  # c a unit of Z[i]; integer e (negative allowed)
    return gpow(c, e) if e >= 0 else gpow((c[0], -c[1]), -e)

def pmul(P, Q):
    Rr = {}
    for k1, x1 in P.items():
        for k2, x2 in Q.items():
            kk = (k1[0] + k2[0], k1[1] + k2[1])
            if sum(kk) <= D: Rr[kk] = ga(Rr.get(kk, Z0), gm(x1, x2))
    return Rr

def run(c, ident, sgn):
    # G in curve coordinates z0, z1
    G = {}
    for (a, b), n in N.items():
        e = (a + b) // 4 if ident == "V1" else (a - b) // 4
        G[(a, b)] = gs(cpow(c, e), Fr(n, factorial(a) * factorial(b) * 2 ** (a + b)))
    F = G
    if sgn:
        m = m_coeffs(mu_series(D + 4), c); beta = {}
        for n_, x in m.items():
            if n_ > D: continue
            for a in range(1, n_):
                if (a - l * (n_ - a)) % (q - 1) == 0: beta[(a, n_ - a)] = gs(x, comb(n_, a) * (-sgn))
        E = {(0, 0): O1}; term = {(0, 0): O1}
        for j in range(1, D // 4 + 2):
            term = {kk: gs(x, Fr(1, j)) for kk, x in pmul(term, beta).items()}
            for kk, x in term.items(): E[kk] = ga(E.get(kk, Z0), x)
        F = pmul(G, E)
    L = Lser(l, D); Lp = [[Fr(1)] + [Fr(0)] * D]
    for _ in range(D): Lp.append(smul(Lp[-1], L, D))
    out = {}
    for (i, j), x in F.items():
        for a, ca in enumerate(Lp[i]):
            if not ca: continue
            for b, cb in enumerate(Lp[j][:D + 1 - a]):
                if cb: out[(a, b)] = ga(out.get((a, b), Z0), gs(x, ca * cb))
    bad = sorted((sum(kk), kk) for kk, x in out.items() if not integral(x, l))
    return bad[0] if bad else None, len(out)

res = {}
for cname, c in (("-i", (Fr(0), Fr(-1))), ("1", (Fr(1), Fr(0)))):
    for ident in ("V1", "V2"):
        for sgn, sname in ((0, "no beta"), (1, "exp(-beta)"), (-1, "exp(+beta)")):
            bad, n = run(c, ident, sgn)
            res[f"c={cname} {ident} {sname}"] = str(bad)
            print(f"c={cname:2s} {ident} {sname:10s}: {n} coefficients; first non-3-integral (total degree, monomial): {bad}")
h1 = any(v == "None" for kk, v in res.items() if kk.startswith("c=-i"))
h2 = all(v != "None" for kk, v in res.items() if kk.startswith("c=1"))
h3 = all(v != "None" for kk, v in res.items() if "no beta" in kk)
print(f"\nH1 {h1}; H2 {h2}; H3 {h3}")
json.dump(dict(res=res, H1=h1, H2=h2, H3=h3), open("hth1.json", "w"), indent=1)
