"""B4-1: reproduce Rubinstein §III.12.9, hypothesis (B) for the twisted example (docs/b4-prereg.md).
Exact arithmetic in Q(i): elements are (Fraction re, Fraction im)."""
from fractions import Fraction as Fr
from math import comb
import sys, json, itertools
from lemniscate import lemniscate

# ---------- Q(i) ----------
def gm(a, b): return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])
def ga(a, b): return (a[0] + b[0], a[1] + b[1])
def gs(a, k): return (a[0]*k, a[1]*k)
Z0, O1 = (Fr(0), Fr(0)), (Fr(1), Fr(0))
def gpow(a, n):
    r = O1
    for _ in range(n): r = gm(r, a)
    return r
def integral(a, l): return a[0].denominator % l != 0 and a[1].denominator % l != 0

# ---------- one-variable rational power series ----------
def smul(a, b, N):
    r = [Fr(0)] * (N + 1)
    for i, x in enumerate(a[:N + 1]):
        if x:
            for j, y in enumerate(b[:N + 1 - i]): r[i + j] += x * y
    return r
def sinv(a, N):
    r = [Fr(0)] * (N + 1); r[0] = 1 / a[0]
    for n in range(1, N + 1): r[n] = -sum(a[k] * r[n - k] for k in range(1, min(n, len(a) - 1) + 1)) / a[0]
    return r
def sder(a): return [k * a[k] for k in range(1, len(a))]
def slog(a, N):  # a[0] == 1
    q = smul(sder(a) + [Fr(0)], sinv(a, N), N)
    return [Fr(0)] + [q[k - 1] / k for k in range(1, N + 1)]

def mu_series(N):
    """h(zt) = M(zt) + log sl'(zt), M = log(sigma/sl), as a rational series to degree N; via h'' = g."""
    A = lemniscate(N + 6); fact = [1]
    for k in range(1, N + 8): fact.append(fact[-1] * k)
    sl = [Fr(A[n], fact[n]) for n in range(N + 5)]
    S = sl[1:]                                   # sl/z, S(0) = 1
    slp = sder(sl)                               # sl', constant term 1
    S2inv = sinv(smul(S, S, N + 2), N + 2)
    one_minus = [(1 if k == 0 else 0) - S2inv[k] for k in range(N + 3)]   # (1 - S^-2), divisible by z^2
    g = [Fr(0)] * (N + 1)
    for k in range(N + 1): g[k] += one_minus[k + 2]
    lS = slog(S, N + 3); lp = slog(slp, N + 3)
    d2 = lambda s: sder(sder(s))
    for k in range(N + 1): g[k] += -d2(lS)[k] + d2(lp)[k]
    h = [Fr(0), Fr(0)] + [g[k] / ((k + 1) * (k + 2)) for k in range(N - 1)]
    return h[:N + 1]

def m_coeffs(h, c):
    """m(z) = h(c^{1/4} z): coefficient of z^{4k} is h_{4k} c^k (h has only degrees 4k)."""
    for n, x in enumerate(h):
        assert x == 0 or n % 4 == 0, (n, x)
    return {n: gs(gpow(c, n // 4), x) for n, x in enumerate(h) if x}

# ---------- logarithm L (one variable), truncated ----------
def Lser(l, N, sign=+1):
    q = l * l; L = [Fr(0)] * (N + 1); e, qe = 0, 1
    while qe <= N:
        L[qe] += Fr(sign ** e, l ** e); e += 1; qe *= q
    return L

def compose1(f, L, N):
    """f: dict degree -> Q(i) coefficient; returns list of Q(i) coeffs of f(L(X)) up to N."""
    out = [Z0] * (N + 1); P = [Fr(1)] + [Fr(0)] * N; cur = 0
    for d in sorted(f):
        while cur < d: P = smul(P, L, N); cur += 1
        for k in range(N + 1):
            if P[k]: out[k] = ga(out[k], gs(f[d], P[k]))
    return out

def test1(l, c, N, sign=+1, h=None):
    """Remark 2: coefficient of X^N Y W in exp(Delta1 beta) o L = coefficient of X^N in (m'' restricted to degrees = l-1 mod q-1) o L."""
    q = l * l; h = h or mu_series(N + 4); m = m_coeffs(h, c)
    mpp = {n - 2: gs(x, n * (n - 1)) for n, x in m.items() if n >= 2}
    f = {d: x for d, x in mpp.items() if d % (q - 1) == (l - 1) % (q - 1) and d <= N}
    out = compose1(f, Lser(l, N, sign), N)
    bad = [k for k in range(N + 1) if not integral(out[k], l)]
    return (bad[0] if bad else None), len(f)

# ---------- three-variable (B4) ----------
def test3(l, c, D, which=1, sign=+1):
    q = l * l; h = mu_series(D + 4); m = m_coeffs(h, c)
    # beta-tilde(z, w) = m(z+w) - m(z) - m(w), projected to a - l b = 0 mod q-1
    beta = {}
    for n, x in m.items():
        if n > D: continue
        for a in range(1, n):
            b = n - a
            if (a - l * b) % (q - 1) == 0: beta[(a, b)] = gs(x, comb(n, a))
    # Delta1: beta(x+y, w) - beta(x, w) - beta(y, w)  (variables x, y, w); Delta2 symmetric in second slot
    Dl = {}
    for (a, b), x in beta.items():
        for i in range(1, a):
            key = (i, a - i, b) if which == 1 else (a, i, b - i) if False else None
            if which == 1:
                key = (i, a - i, b); coef = comb(a, i)
                Dl[key] = ga(Dl.get(key, Z0), gs(x, coef))
        if which == 2:
            for j in range(1, b):
                key = (a, j, b - j); Dl[key] = ga(Dl.get(key, Z0), gs(x, comb(b, j)))
    def mul(P, Q):
        R = {}
        for (k1, x1) in P.items():
            for (k2, x2) in Q.items():
                k = (k1[0] + k2[0], k1[1] + k2[1], k1[2] + k2[2])
                if sum(k) <= D: R[k] = ga(R.get(k, Z0), gm(x1, x2))
        return R
    E = {(0, 0, 0): O1}; term = {(0, 0, 0): O1}
    for n in range(1, D // 4 + 2):
        term = mul(term, Dl); term = {k: gs(x, Fr(1, n)) for k, x in term.items()}
        if not term: break
        for k, x in term.items(): E[k] = ga(E.get(k, Z0), x)
    # substitute each variable by L(X) (one-variable L in each slot), truncated at total degree D
    L = Lser(l, D, sign); Lp = [[Fr(1)] + [Fr(0)] * D]
    for _ in range(D): Lp.append(smul(Lp[-1], L, D))
    out = {}
    for (i, j, k), x in E.items():
        for a, ca in enumerate(Lp[i]):
            if not ca: continue
            for b, cb in enumerate(Lp[j][:D + 1 - a]):
                if not cb: continue
                for d, cd in enumerate(Lp[k][:D + 1 - a - b]):
                    if cd: out[(a, b, d)] = ga(out.get((a, b, d), Z0), gs(x, ca * cb * cd))
    bad = sorted((sum(k), k) for k, x in out.items() if not integral(x, l))
    return (bad[0] if bad else None), len(out)

if __name__ == "__main__":
    res = {}
    I = (Fr(0), Fr(1)); ONE = O1; negI = (Fr(0), Fr(-1)); m1mi = (Fr(-1), Fr(-1))
    for l, c in ((3, negI), (7, m1mi), (11, negI)):
        q = l * l; cq = gpow(c, (q - 1) // 4)
        print(f"l={l} c={c}: c^((q-1)/4) = {cq}, = -1 mod l: {((cq[0] + 1) % l == 0) and cq[1] % l == 0}")
    h = mu_series(260)
    print("h = M + log sl' starts:", [(n, str(x)) for n, x in enumerate(h[:13]) if x])
    for tag, l, c, N, sign in (("E1", 3, negI, 170, 1), ("E2", 7, m1mi, 150, 1), ("E6", 11, negI, 250, 1),
                               ("E3 c=1", 3, ONE, 170, 1), ("E3 c=1", 7, ONE, 150, 1),
                               ("E3 L-", 3, negI, 170, -1), ("E3 L-", 7, m1mi, 150, -1)):
        first_bad, nterms = test1(l, c, N, sign, h)
        res[f"{tag} l={l}"] = first_bad
        print(f"{tag} l={l} c={c} sign={sign:+d}: {nterms} terms; first non-integral N = {first_bad}")
    for tag, c in (("E4", negI), ("E5", ONE)):
        for which in (1, 2):
            bad, n = test3(3, c, 20, which)
            res[f"{tag} D{which}"] = bad
            print(f"{tag} l=3 c={c} Delta{which}: {n} coefficients up to total degree 20; first non-integral: {bad}")
    json.dump({k: str(v) for k, v in res.items()}, open(__file__.replace("b4.py", "b4.json"), "w"), indent=1)
