"""RB-1 (docs/rb1-prereg.md): hook product, dimension count, row comparison, and the exponent budget."""
import itertools, random, math
from fractions import Fraction as F
import sympy as sp

def partitions(n, rows):
    def rec(n, mx, r):
        if r == 0: return [()] if n == 0 else []
        return [(a,) + t for a in range(min(n, mx), -1, -1) for t in rec(n - a, a, r - 1)]
    return rec(n, n, rows)

def hook(lam):
    lam = [x for x in lam if x]; H = 1
    conj = [sum(1 for x in lam if x > j) for j in range(lam[0])] if lam else []
    for i, r in enumerate(lam):
        for j in range(r): H *= (r - j - 1) + (conj[j] - i - 1) + 1
    return H

def gauss_norm(lam):
    s = len(lam); X = sp.Matrix(s, s, lambda i, j: sp.Symbol(f"x{i}{j}"))
    p = 1
    for i in range(s):
        e = lam[i] - (lam[i + 1] if i + 1 < s else 0)
        if e: p *= X[:i + 1, :i + 1].det() ** e
    P = sp.Poly(sp.expand(p), *X)
    return sum(c ** 2 * math.prod(math.factorial(k) for k in mon) for mon, c in zip(P.monoms(), P.coeffs()))

def D(z):  # (II.55), z strictly decreasing shifted weights
    r = len(z); V = math.prod(z[i] - z[j] for i in range(r) for j in range(i + 1, r))
    return F(V, math.prod(math.factorial(j) for j in range(r)))

def gt_count(top):
    if len(top) == 1: return 1
    rngs = [range(top[i + 1], top[i] + 1) for i in range(len(top) - 1)]
    return sum(gt_count(list(row)) for row in itertools.product(*rngs))

h = lambda v: v * math.log(v) - v if v > 0 else 0.0

if __name__ == "__main__":
    bad = [lam for n in range(1, 7) for lam in partitions(n, 3) if gauss_norm(lam) != hook(lam)]
    print(f"H1: {sum(len(partitions(n, 3)) for n in range(1, 7))} partitions checked; mismatches: {bad}")
    bad = []; cnt = 0
    for r in range(1, 5):
        for lam in itertools.product(range(5), repeat=r):
            if list(lam) != sorted(lam, reverse=True): continue
            z = [lam[i] + r - 1 - i for i in range(r)]; cnt += 1
            if D(z) != gt_count(list(lam)): bad.append(lam)
    print(f"H2: {cnt} weights checked against Gelfand-Tsetlin counts; mismatches: {bad}; example dims "
          f"D(3,1) = {D([3, 1])}, D(5,3,0) = {D([5, 3, 0])}")
    random.seed(1); viol = 0
    for _ in range(2000):
        k = random.choice(range(2, 9, 2)); pts = sorted(random.sample(range(0, 60), 2 * k - 1), reverse=True)
        u, v = pts[0::2], pts[1::2]          # u1 > v1 > u2 > ... > uk (strict interlacing)
        W = random.randint(0, 20); d = random.randint(0, 5)
        x = [u[i] - (k + 1 - 2 * (i + 1)) / 2 for i in range(k)]; y = [v[i] - (k - 2 * (i + 1)) / 2 for i in range(k - 1)]
        nu = [W + xi for xi in x]; R = [W + yi + d for yi in y]
        if min(nu) < 0: continue
        ok = all(R[i] >= nu[i + 1] for i in range(k - 1)) and \
            sum(h(t) for t in nu[1:]) <= sum(math.lgamma(Ri + 1) for Ri in R) + 1e-9
        viol += not ok
    print(f"H3: violations of R_i >= nu_(i+1) or the row comparison: {viol} of 2000")

    e = sp.Symbol("e"); mu, ka, nn = F(1, 2) - e / 16, F(9, 2) + 10 * e, 2 + 8 * e
    errs = [sp.simplify(1 - mu), sp.simplify(1 + mu - ka), mu, sp.simplify(ka - 2 * nn)]
    print("P1: error exponents x/m, xm/k, m, k/n^2:", errs, "| word-count slack k - (m^5 f x^e):", sp.simplify(ka - (5 * mu + nn + e)))
    t0 = sp.simplify(377 + ka + 2 * nn + 3 * ka + 2 * e - mu)  # r ~ k, f^2, k^3, x^{2e}, 1/m
    print("P2: t0 exponent:", t0, "| twist bound t0 <= x^400 needs e <", sp.solve(sp.Eq(t0, 400), e), "; 1/52 =", 1 / 52)
    print("P3: word count k >= m^p f with m = x^(1/2): best n = x^((p-1)/2), k = x^(p-1/2); every error exponent stays 1/2.")
    for p in range(3, 8):
        kap, nu_ = p - F(1, 2), F(p - 1, 2); t0e = 377 + 4 * kap + 2 * nu_ - F(1, 2)
        print(f"     p={p}: n=x^{nu_}, k=x^{kap}, t0=x^{t0e} -> twist bound x^400 {'holds' if t0e < 400 else 'FAILS'} "
              f"(eps room {float((400 - t0e) * 16 / 929) if t0e < 400 else 0:.4f})")
    eps = 1 / 53; Kexp = float(2 * (F(797, 2)) + 2)  # f rho^2 ~ x^(2+797)
    y = 100.0
    for _ in range(200): y = (math.log(Kexp) + math.log(y)) / eps
    print(f"P4: eps = 1/53: exp(x^eps) > x^{Kexp:.0f} once ln x > {y:.0f}, i.e. x > 10^{y / math.log(10):.0f}")
