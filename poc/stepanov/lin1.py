"""LIN-1: the linear-term match (docs/lin1-prereg.md). K: Kronecker/Chowla-Selberg pivot; R: real primes;
A: lemniscate numbers; T: normalised Gaussian theta derivatives of Z[i]."""
import math, json, sys
import numpy as np
import mpmath as mp
from sympy import primerange
from lemniscate import lemniscate, v as val

def kron(D, n):
    """Kronecker symbol (D/n) for n >= 1."""
    if math.gcd(D, n) != 1: return 0
    r = 1
    while n % 2 == 0:
        n //= 2; r *= 1 if D % 8 in (1, 7) else -1
    # Jacobi (D/n) for odd n
    a, m, j = D % n, n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if m % 8 in (3, 5): j = -j
        a, m = m, a
        if a % 4 == 3 and m % 4 == 3: j = -j
        a %= m
    return r * (j if m == 1 else 0)

def LpL(D):
    """L'/L(1, chi_D) from the Laurent expansion of Hurwitz zeta: zeta(s, a) = 1/(s-1) + g0(a) - g1(a)(s-1) + ...,
    with the generalised Stieltjes constants g_n(a) (g0(a) = -psi(a)); the poles cancel since sum chi = 0."""
    q = abs(D); ks = [k for k in range(1, q) if kron(D, k)]
    L1 = mp.fsum(kron(D, k) * mp.stieltjes(0, mp.mpf(k) / q) for k in ks) / q
    dL = -mp.log(q) * L1 - mp.fsum(kron(D, k) * mp.stieltjes(1, mp.mpf(k) / q) for k in ks) / q
    return dL / L1

def reduced_forms(D):
    out = []; a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a): continue
            c = (b * b - D) // (4 * a)
            if c < a or math.gcd(math.gcd(a, abs(b)), c) != 1: continue
            if b < 0 and a == c: continue
            out.append((a, b, c))
        a += 1
    return out

def eta(tau):
    q = mp.exp(2j * mp.pi * tau)
    return mp.exp(1j * mp.pi * tau / 12) * mp.qp(q)

def check_K():
    mp.mp.dps = 60; res = {}
    Om4 = mp.gamma(mp.mpf(1) / 4) ** 4 / (4 * mp.pi ** 2)
    lhs = mp.log(Om4); rhs = mp.euler + mp.log(mp.pi) - LpL(-4)
    res[-4] = dict(h=1, diff=float(abs(lhs - rhs)), LpL=float(LpL(-4)))
    print(f"K1 D=-4: log Omega = {mp.nstr(lhs, 25)}; gamma + log pi - L'/L = {mp.nstr(rhs, 25)}; diff {mp.nstr(abs(lhs - rhs), 3)}")
    for D in (-4, -3, -7, -8, -11, -19, -43, -67, -163, -23, -31, -47, -71):
        F = reduced_forms(D)
        logs = []
        for a, b, c in F:
            tau = mp.mpc(-b, mp.sqrt(-D)) / (2 * a)
            logs.append(mp.log(4 * mp.pi * tau.imag * abs(eta(tau)) ** 4))
        lhs = sum(logs) / len(logs)
        rhs = mp.euler + mp.log(2 * mp.pi / mp.sqrt(-D)) - LpL(D)
        res[D] = dict(h=len(F), diff=float(abs(lhs - rhs)), LpL=float(LpL(D)))
        print(f"K2 D={D:5d} h={len(F)}: log Omega (eta mean) - [gamma + log(2pi/sqrt|D|) - L'/L] = {mp.nstr(lhs - rhs, 3)}")
    return res

def check_R(X=10 ** 7):
    mp.mp.dps = 30; L4 = float(LpL(-4)); g = float(mp.euler)
    sieve = np.ones(X + 1, bool); sieve[:2] = False
    for i in range(2, int(X ** .5) + 1):
        if sieve[i]: sieve[i * i::i] = False
    Lam = np.zeros(X + 1)
    for p in np.nonzero(sieve)[0]:
        pk = int(p)
        while pk <= X: Lam[pk] = math.log(p); pk *= p
    n = np.arange(X + 1); chi = np.zeros(X + 1); chi[n % 4 == 1] = 1; chi[n % 4 == 3] = -1
    c = Lam * (1 - chi)
    A = np.cumsum(np.where(n > 0, c / np.maximum(n, 1), 0)); B = np.cumsum(c)
    xs = np.unique(np.logspace(3, 7, 400).astype(int))
    P = xs * A[xs] - B[xs]; M = xs * (np.log(xs) - 1 - g + L4)
    z = (P - M) / np.sqrt(xs)
    print(f"R1: (P - M)/sqrt(x) over {len(xs)} x in [1e3, 1e7]: min {z.min():.3f}, max {z.max():.3f}; "
          f"(P - M)/(x log x) at 1e7: {(P[-1] - M[-1]) / (xs[-1] * math.log(xs[-1])):.2e}")
    return dict(zmin=float(z.min()), zmax=float(z.max()), L4=L4)

def inert_div(N, n):
    return sum(2 * val(N, p) * math.log(p) for p in primerange(3, n + 1) if p % 4 == 3)

def model(n):
    s = 0.0
    for p in primerange(3, n + 1):
        if p % 4 != 3: continue
        ph = p
        while ph <= n: s += 2 * math.log(p) * n / ph; ph *= p * p
    return s

def check_A(L4, g):
    A = lemniscate(401); out = []
    for n in (101, 201, 301, 401):
        Dn = inert_div(A[n], n); size = math.log(A[n] ** 2)
        out.append(dict(n=n, size_ratio=size / (n * math.log(n)), div_ratio=Dn / (n * math.log(n)),
                        shortfall_vs_trunc_model=(Dn - model(n)) / n,
                        vs_full_asymptotic=(Dn - n * (math.log(n) - g + L4)) / n))
        print(f"A n={n}: size/(n log n) {out[-1]['size_ratio']:.3f}; div/(n log n) {out[-1]['div_ratio']:.3f}; "
              f"(div - truncated model)/n {out[-1]['shortfall_vs_trunc_model']:+.3f}; (div - n(log n - g + L'/L))/n {out[-1]['vs_full_asymptotic']:+.3f}")
    return out

def check_T(kmax=100):
    mp.mp.dps = 1100; R = 26
    pts = [mp.mpc(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
    wts = [mp.exp(-mp.pi * (abs(z) ** 2)) for z in pts]
    T0 = mp.fsum(wts)
    l4 = [z ** 4 for z in pts]; cur = list(wts)
    varpi = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)); s4 = (varpi / mp.pi) ** 4
    out = []; maxerr = 0
    for k in range(1, kmax + 1):
        cur = [c * l for c, l in zip(cur, l4)]
        Tk = mp.fsum(cur)
        r = Tk / (T0 * s4 ** k) * 4 ** k
        N = int(mp.nint(r.real)); err = abs(r - N); maxerr = max(maxerr, float(err))
        n = 4 * k
        if k in (1, 2, 3, 30, 50, 75, 100):
            Dn = inert_div(N, n) if N else float("nan")
            sz = math.log(N * N) if N else float("nan")
            out.append(dict(n=n, N_small=str(N) if k <= 3 else None, int_err=float(err),
                            size_ratio=sz / (n * math.log(n)), div_ratio=Dn / (n * math.log(n)), v3=val(N, 3), v3_full=3 * n / 8))
            print(f"T k={k} n={n}: |4^k r_k - N| {mp.nstr(err, 3)}; N={N if k <= 3 else '...'}; size/(n log n) {out[-1]['size_ratio']:.3f}; "
                  f"div/(n log n) {out[-1]['div_ratio']:.3f}; v3 {out[-1]['v3']} vs 3n/8 {3 * n / 8:.1f}", flush=True)
    return out, maxerr

if __name__ == "__main__":
    K = check_K()
    Rr = check_R()
    g = float(mp.euler)
    A = check_A(Rr["L4"], g)
    T, maxerr = check_T()
    v = dict(
        K1=K[-4]["diff"] < 1e-40,
        K2=all(r["diff"] < 1e-30 for D, r in K.items()),
        R1=-3 <= Rr["zmin"] and Rr["zmax"] <= 3,
        A1=A[-1]["size_ratio"] >= 1.7,
        T1=maxerr < 1e-50,
        T2=0.8 <= T[-1]["size_ratio"] <= 1.2,
        T3=T[-1]["div_ratio"] <= 0.5)
    print("\nverdict:", v, "| A2 (unscored) at n=401:", A[-1])
    json.dump(dict(K={str(k): r for k, r in K.items()}, R=Rr, A=A, T=T, T_maxerr=maxerr, verdict=v),
              open(__file__.replace("lin1.py", "lin1.json"), "w"), indent=1)
