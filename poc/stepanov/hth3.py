"""HTH-3 (docs/hth3-prereg.md): E8 with complex structure J, beta-free slice test at l = 3."""
import mpmath as mp, json
from fractions import Fraction
mp.mp.dps = 200
K = 40; NR = 40   # degree, 1-D summation range
varpi = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)); s2 = varpi / mp.pi / 2

def mom(shift, sign):  # 1-D moments sum_n (+-1)^n n^k e^{-pi n^2}, n in Z + shift, k <= K
    out = [mp.mpf(0)] * (K + 1)
    for n0 in range(-NR, NR + 1):
        n = mp.mpf(n0) + shift
        w = mp.exp(-mp.pi * n * n) * (sign ** n0)
        p = mp.mpf(1)
        for k in range(K + 1): out[k] += w * p; p *= n
    return out
M = {(sh, sg): mom(sh, sg) for sh in (0, mp.mpf(1) / 2) for sg in (1, -1)}

def series1(b, m):  # sum_n e^{-pi n^2} e^{b t n} as series in t: coeff t^k = b^k m_k / k!
    return [b ** k * m[k] / mp.factorial(k) for k in range(K + 1)]
def mul(a, c):
    r = [mp.mpc(0)] * (K + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(K + 1 - i): r[i + j] += x * c[j]
    return r

def slice_series(yz):
    """coeffs c_k of S(t) = sum_{E8} e^{-pi|x|^2} e^{t l(x)} / T0, with l(x) = sum z_j(x) conj(yz_j)."""
    b = []
    for a in yz:
        a = mp.conj(mp.mpc(a)); b += [a, 1j * a]          # z_j = x_{2j-1} + i x_{2j}
    tot = [mp.mpc(0)] * (K + 1)
    for sh in (0, mp.mpf(1) / 2):
        for sg in (1, -1):
            P = [mp.mpc(1)] + [mp.mpc(0)] * K
            for bm in b: P = mul(P, series1(bm, M[(sh, sg)]))
            tot = [x + y / 2 for x, y in zip(tot, P)]
    return [x / tot[0] / s2 ** k for k, x in enumerate(tot)]

def Lpow(sign):  # powers L(T)^k truncated, L = T + sign T^9/3
    L = [Fraction(0)] * (K + 1); L[1] = Fraction(1); L[9] = Fraction(sign, 3)
    P = [[Fraction(1)] + [Fraction(0)] * K]
    for _ in range(K):
        q = [Fraction(0)] * (K + 1)
        for i, x in enumerate(P[-1]):
            if x:
                for j, y in enumerate(L[:K + 1 - i]):
                    if y: q[i + j] += x * y
        P.append(q)
    return P

def ident(x):
    if abs(x) < mp.mpf(10) ** -150: return Fraction(0), True
    for deg in range(1, 5):
        c = mp.findpoly(x, deg, maxcoeff=10 ** 30)
        if c:
            if deg == 1: return Fraction(-c[1], c[0]), all(Fraction(a, c[0]).denominator % 3 for a in c[1:])
            return c, all(Fraction(a, c[0]).denominator % 3 for a in c[1:])
    return None, None

roots = {"y1": [mp.mpc(1, 1), 0, 0, 0], "y2": [1, 1, 0, 0], "y3": [1, -1, 0, 0],
         "y4": [mp.mpc(.5, .5)] * 4, "y5": [1, 0, 0, mp.mpc(0, 1)]}
LP = {s: Lpow(s) for s in (1, -1)}
units = {"1": mp.mpc(1), "-1": mp.mpc(-1), "i": mp.mpc(0, 1), "-i": mp.mpc(0, -1)}
res = {}
for rn, yz in roots.items():
    c = slice_series(yz)
    nz = [(k, ident(mp.re(c[k]))[0], ident(mp.im(c[k]))[0]) for k in range(1, 21) if abs(c[k]) > mp.mpf(10) ** -150]
    print(f"{rn}: nonzero c_k (k<=20), identified (re, im): {[(k, str(a), str(b)) for k, a, b in nz]}", flush=True)
    res[rn] = {}
    for sgn in (1, -1):
        for un, u in units.items():
            first = None
            for n in range(1, K + 1):
                val = sum(c[k] * u ** (k // 4) * LP[sgn][k][n] for k in range(4, n + 1, 4) if LP[sgn][k][n])
                if abs(val) < mp.mpf(10) ** -150: continue
                (_, okr), (_, oki) = ident(mp.re(val)), ident(mp.im(val))
                if okr is None or oki is None: first = (n, "unidentified"); break
                if not (okr and oki): first = (n, "non-integral"); break
            res[rn][f"{'+' if sgn > 0 else '-'},c={un}"] = first
    print(f"   first failure by (sign, e^4): {res[rn]}", flush=True)
json.dump({r: {k: str(v) for k, v in d.items()} for r, d in res.items()}, open(__file__.replace("hth3.py", "hth3.json"), "w"), indent=1)
