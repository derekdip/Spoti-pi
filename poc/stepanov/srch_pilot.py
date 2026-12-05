"""Pilot (declared, not scored): two-variable Gaussian theta moments T_{a,b} = sum over Z[i] of lam^a conj(lam)^b exp(-pi|lam|^2).
Find a normalisation making them rational, then look at inert-prime valuations against the ramp sum_{h odd}(a/p^h - b)_+."""
import mpmath as mp, math
from fractions import Fraction
mp.mp.dps = 300; R = 18
pts = [mp.mpc(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
w = [mp.exp(-mp.pi * abs(z) ** 2) for z in pts]; T0 = mp.fsum(w)
vp = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)); s = vp / mp.pi
def T(a, b): return mp.fsum(wi * z ** a * mp.conj(z) ** b for wi, z in zip(w, pts))
for a, b in [(1, 1), (2, 2), (5, 1), (9, 1), (6, 2), (10, 2), (7, 3), (8, 0), (12, 4), (13, 1)]:
    t = T(a, b) / T0
    for name, norm in (("s^(a-b) pi^-b", s ** (a - b) / mp.pi ** b), ("s^(a+b)", s ** (a + b)), ("s^(a-b)", s ** (a - b))):
        r = (t / norm).real
        q = mp.identify(r, tol=mp.mpf(10) ** -100)
        if q: print(a, b, name, q); break
    else: print(a, b, "no rational normalisation found", mp.nstr(t, 15))
print("-- basis s^(a+b-2j) pi^-j, j=0..b")
for a, b in [(2, 2), (6, 2), (10, 2), (7, 3), (12, 4), (13, 1), (9, 5)]:
    t = (T(a, b) / T0).real
    basis = [s ** (a + b - 2 * j) / mp.pi ** j for j in range(b + 1)]
    rel = mp.pslq([t] + basis, maxcoeff=10 ** 30, maxsteps=10 ** 6)
    print(a, b, rel)
