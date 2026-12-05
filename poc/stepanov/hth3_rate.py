"""HTH-3 post-hoc (not in the prereg): 3-adic decay rate of the slice coefficients, E8 vs rank 1 (Z[i]),
against the bound v3(c_k) >= -(k-1)/8 that Lemma 1 forces on any kernel of the (B) form."""
import mpmath as mp
from fractions import Fraction
import hth3
from lemniscate import v
def v3(F): return v(abs(F.numerator), 3) - v(F.denominator, 3)
def rat(x):
    c = mp.findpoly(x, 1, maxcoeff=10 ** 60)
    return Fraction(-c[1], c[0]) if c else None
cE8 = hth3.slice_series(hth3.roots["y1"])
# rank 1: Z[i] slice = exp(2M) series: product of two 1-D thetas (x and iy coordinates) at shift 0, no parity
b = [mp.mpc(1), mp.mpc(0, 1)]
P = [mp.mpc(1)] + [mp.mpc(0)] * hth3.K
for bm in b: P = hth3.mul(P, hth3.series1(bm, hth3.M[(0, 1)]))
c1 = [x / P[0] / hth3.s2 ** k for k, x in enumerate(P)]
print(" k | rank1 Z[i]: v3(c_k) | E8: v3(c_k) | bound -(k-1)/8")
for k in range(4, hth3.K + 1, 4):
    a, e = rat(mp.re(c1[k])), rat(mp.re(cE8[k]))
    print(f"{k:2d} | {str(v3(a)) if a else '-':>8} | {str(v3(e)) if e else ('0' if abs(cE8[k]) < 1e-150 else '?'):>8} | {-(k - 1) / 8:6.3f}")
