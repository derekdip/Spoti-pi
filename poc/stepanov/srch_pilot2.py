"""Pilot 2 (declared, not scored): exact rational components q_j(a,b) of T_{a,b}/T0 = sum_j q_j s^(a+b-2j) pi^-j,
and their valuations at inert primes 3, 7 against the full model a p/(p^2-1) and the ramp sum_{h odd}(a/p^h - b)_+."""
import mpmath as mp, math
from fractions import Fraction
mp.mp.dps = 900; R = 24
pts = [mp.mpc(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
w = [mp.exp(-mp.pi * abs(z) ** 2) for z in pts]; T0 = mp.fsum(w)
s = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi)) / mp.pi
def T(a, b): return mp.fsum(wi * z ** a * mp.conj(z) ** b for wi, z in zip(w, pts)).real / T0
def v(fr, p):
    if fr == 0: return None
    n, d, e = fr.numerator, fr.denominator, 0
    while n % p == 0: n //= p; e += 1
    while d % p == 0: d //= p; e -= 1
    return e
def ramp(a, b, p):
    tot, h = 0.0, 1
    while p ** h <= a: tot += max(a / p ** h - b, 0); h += 2
    return tot
print(" a  b | j : v3 (full a*3/8, ramp) | v7 (full 7a/48, ramp) | log|q|^2/(a log a)")
for b in (0, 1, 2, 3):
    for a in range(b + 4, 50, 4) if b < 2 else range(b + 4, 46, 4):
        t = T(a, b)
        js = [j for j in range(b + 1) if (j - b) % 2 == 0]
        basis = [s ** (a + b - 2 * j) / mp.pi ** j for j in js]
        rel = mp.pslq([t] + basis, maxcoeff=10 ** 120, maxsteps=10 ** 7)
        if not rel or rel[0] == 0: print(a, b, "pslq failed"); continue
        for j, c in zip(js, rel[1:]):
            q = Fraction(-c, rel[0])
            if q == 0: continue
            print(f"{a:2d} {b} | {j} : v3 {v(q,3):3d} ({3*a/8:5.1f}, {ramp(a,b,3):5.1f}) | v7 {v(q,7):3d} ({7*a/48:4.1f}, {ramp(a,b,7):4.1f}) | {math.log(abs(q.numerator)**2/q.denominator**2+1e-300)/(a*math.log(a)):.2f}")
