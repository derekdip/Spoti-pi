"""MIN-1 (docs/min1-prereg.md): 3-adic valuation of the Taylor coefficients of exp(+-beta) in the twisted example
(l = 3, c = -i), compared with the full gain 3a/8 and the ramp sum_{h odd} (a/3^h - b)_+."""
from fractions import Fraction as Fr
from math import comb, factorial, log
import json
from b4 import mu_series, m_coeffs, gm, ga, gs, Z0, O1

L, Q, AMAX, BMAX = 3, 9, 160, 8
def v3(f):
    if f == 0: return None
    n, d, k = f.numerator, f.denominator, 0
    while n % 3 == 0: n //= 3; k += 1
    while d % 3 == 0: d //= 3; k -= 1
    return k
def vg(z):  # 3 is inert in Z[i]: v(x + iy) = min(v(x), v(y))
    vs = [v3(t) for t in z if t != 0]
    return min(vs) if vs else None

def beta(c):
    m = m_coeffs(mu_series(AMAX + BMAX + 4), c); B = {}
    for n, x in m.items():
        for a in range(1, n):
            b = n - a
            if a <= AMAX and b <= BMAX and (a - L * b) % (Q - 1) == 0: B[(a, b)] = gs(x, comb(n, a))
    return B

def mul(P, R):
    out = {}
    for (a1, b1), x in P.items():
        for (a2, b2), y in R.items():
            a, b = a1 + a2, b1 + b2
            if a <= AMAX and b <= BMAX: out[(a, b)] = ga(out.get((a, b), Z0), gm(x, y))
    return out

def expser(B, sign):
    B = {k: gs(x, sign) for k, x in B.items()}; E = {(0, 0): O1}; T = {(0, 0): O1}
    for n in range(1, BMAX + 1):  # every beta monomial has b >= 1
        T = {k: gs(x, Fr(1, n)) for k, x in mul(T, B).items()}
        for k, x in T.items(): E[k] = ga(E.get(k, Z0), x)
    return E

def ramp(a, b):
    s, h = 0.0, 1
    while L ** h <= a: s += max(a / L ** h - b, 0); h += 2
    return s

if __name__ == "__main__":
    B = beta((Fr(0), Fr(-1)))
    print(f"beta: {len(B)} monomials with a <= {AMAX}, b <= {BMAX}; first few v3:",
          sorted((k, vg(x)) for k, x in B.items())[:8])
    out = {}
    for sign in (+1, -1):
        E = expser(B, sign); rows = []
        for (a, b), x in sorted(E.items()):
            if b == 0 or a == 0: continue
            vv = vg(x)
            if vv is None: continue
            V = vv + v3(Fr(factorial(a))) + v3(Fr(factorial(b)))
            rows.append(dict(a=a, b=b, V=V, full=3 * a / 8, ramp=ramp(a, b)))
        out[sign] = rows
        print(f"\nexp({'+' if sign > 0 else '-'}beta): {len(rows)} nonzero coefficients with a, b >= 1")
        for b in range(1, BMAX + 1):
            R = [r for r in rows if r["b"] == b]
            big = [r for r in R if 80 <= r["a"] <= 160]
            short = sum(r["full"] - r["V"] for r in big) / max(len(big), 1)
            Cneed = max(((r["ramp"] - r["V"]) / ((log(r["a"], 3) + 1) * (b + 1)) for r in R if r["a"] >= 3), default=0)
            ex = [(r["a"], r["V"], round(r["ramp"], 1)) for r in R if r["a"] in (max(x["a"] for x in R),)]
            print(f" b={b}: n={len(R):3d}  mean(3a/8 - V) on a in [80,160] = {short:6.2f}  "
                  f"min V-3a/8 = {min(r['V'] - r['full'] for r in R):7.2f}  C needed for M2 = {Cneed:5.2f}  "
                  f"(a, V, ramp) at max a: {ex}")
    json.dump({str(k): v for k, v in out.items()}, open(__file__.replace("min1.py", "min1.json"), "w"))
