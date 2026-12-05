"""TWC-2 exploration (post-hoc, before any prereg): look for the mechanism.
(a) Hasse invariant: is J_{n+p-1} = H_p J_n mod p for every object?  (b) 109: relation of T7 to U mod 109."""
import io, contextlib, sys
from fractions import Fraction as Fr
from math import comb
import sympy as sp
with contextlib.redirect_stdout(io.StringIO()):
    import twc1
    from twc_pilot import untwisted
P = twc1.Ppolys(twc1.NMAX)
with contextlib.redirect_stdout(io.StringIO()):
    O = {"U": untwisted(twc1.NMAX), **{f"T{q}": twc1.twisted(q, P) for q in (3, 7, 11)}}
def md(x, p):
    x = Fr(x)
    if x.denominator % p == 0: return None
    return x.numerator * pow(x.denominator, -1, p) % p
def hasse(p):  # coefficient of x^{p-1} in (x^3 - x)^{(p-1)/2}
    m = (p - 1) // 2; s = 0
    for j in range(m + 1):          # (x^3)^j (-x)^{m-j}: degree 3j + m - j = m + 2j
        if m + 2 * j == p - 1: s += comb(m, j) * (-1) ** (m - j)
    return s % p
ns = list(range(2, twc1.NMAX + 1, 4))
for p in [5, 13, 17, 29, 37, 41, 53, 61, 109, 7, 11, 19, 23]:
    H = hasse(p); res = {}
    for k, X in O.items():
        ratios = set()
        for n in ns:
            if n + p - 1 > twc1.NMAX: break
            a, b = md(X[n], p), md(X[n + p - 1], p)
            if a is None or b is None: continue
            if a == 0: ratios.add("a=0,b=%d" % (b != 0)); continue
            ratios.add(b * pow(a, -1, p) % p)
        res[k] = sorted(map(str, ratios))[:4]
    print(f"p={p} ({'split' if p % 4 == 1 else 'inert'}) Hasse={H}:", res)
