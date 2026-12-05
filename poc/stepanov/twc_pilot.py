"""TWC pilot (declared): normalisation only. Untwisted jets e_n = d^n(wp - z^-2)(0) for g2=4, g3=0,
and the inert offset at p = 7, 11 for n <= 60. Also checks sl -> wp numerically and the q=3 factorisation."""
from fractions import Fraction as Fr
from math import factorial, floor
import mpmath as mp, sympy as sp
def v(x, p):
    x = Fr(x)
    if x == 0: return 10**9
    n, d, k = x.numerator, x.denominator, 0
    while n % p == 0: n //= p; k += 1
    while d % p == 0: d //= p; k -= 1
    return k
def untwisted(N):
    b = {1: Fr(1, 5), 2: Fr(0)}
    for k in range(3, N // 2 + 2):
        b[k] = Fr(3, (2 * k + 3) * (k - 2)) * sum(b[j] * b[k - 1 - j] for j in range(1, k - 1))
    return {2 * k: factorial(2 * k) * b[k] for k in b if 2 * k <= N}
e = untwisted(60)
for p in (7, 11):
    print(p, [(n, v(e[n], p), floor(n * p / (p * p - 1)), floor((n + 2) * p / (p * p - 1))) for n in range(2, 61, 4)])
mp.mp.dps = 40
vp = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
print("sl(varpi)", mp.nstr(abs(sl(vp)), 5), "sl'(0)~", mp.nstr(mp.diff(sl, 0), 10))
wp = lambda z: 1 / sl(z) ** 2
z0 = mp.mpc(0.3, 0.1); print("wp'^2-4wp^3+4wp:", mp.nstr(abs(mp.diff(wp, z0) ** 2 - 4 * wp(z0) ** 3 + 4 * wp(z0)), 5))
print("wp(varpi/3)^2 =", mp.nstr(wp(vp / 3) ** 2, 15), " (3+2sqrt3)/3 =", mp.nstr((3 + 2 * mp.sqrt(3)) / 3, 15))
