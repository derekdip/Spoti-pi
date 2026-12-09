"""High-precision recheck of P_lam integrality for the prime that exceeded the float64 threshold (2377)."""
import mpmath as mp, numpy as np, sys
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
mp.mp.dps = 40
vp = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
sl = lambda z: mp.ellipfun('sd', mp.sqrt(2) * z, m=mp.mpf(1) / 2) / mp.sqrt(2)
z0 = 0.3 + 0.2j; print("sl check", complex(sl(z0)), complex(sl_c(np.array([z0]))[0]))
p = int(sys.argv[1]); a, b = primary(p); lam = mp.mpc(a, b); r = (-a * pow(b, -1, p)) % p
rp = [pow(r, k, p) for k in range(4)]; T = [mp.mpc(0)] * 4
for t in range(1, (p - 1) // 2 + 1):
    T[rp.index(pow(t, (p - 1) // 4, p))] += sl(vp / 2 - (1 - 1j) * vp * t / lam)
P = [mp.mpc(1)]
for Tk in T:
    Q = [mp.mpc(0)] * (len(P) + 1)
    for i, c in enumerate(P): Q[i] += -Tk * c; Q[i + 1] += c
    P = Q
print(p, "coeffs", [(int(mp.nint(c.real)), int(mp.nint(c.imag))) for c in P],
      "max err", mp.nstr(max(abs(c - mp.mpc(mp.nint(c.real), mp.nint(c.imag))) for c in P), 3))
