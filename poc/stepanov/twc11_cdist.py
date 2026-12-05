"""TWC-11: distribution of the cofactor c (and 2-exponent k) for sl {7,11}, p = 1 mod 12, 5 mod 16, up to PMAX.
Fast double precision: sl(x+iy) by the lemniscatic addition formula from real-argument sl, cl (scipy ellipj)."""
import sys, math, json
import numpy as np, sympy as sp
from scipy.special import ellipj, gamma
from twc7_lfun import primary
from twc8_confirm import canon
VP = gamma(0.25) ** 2 / (2 * math.sqrt(2 * math.pi)); R2 = math.sqrt(2)
def sl_real(x):
    sn, cn, dn, _ = ellipj(R2 * x, 0.5); return sn / dn / R2
def sl_c(z):
    x, y = z.real, z.imag
    sa, ca = sl_real(x), sl_real(VP / 2 - x)            # sl, cl at real x
    sb, cb = 1j * sl_real(y), 1 / sl_real(VP / 2 - y)   # sl(iy) = i sl(y), cl(iy) = 1/cl(y)
    return (sa * cb + ca * sb) / (1 - sa * ca * sb * cb)
def S_pair(p):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    v = sl_c(2 * VP * t / lam)
    e = ind[t] % 12
    return [np.sum(np.exp(-2j * np.pi * j * e / 12) * v) for j in (7, 11)]
def odd_part(Y):
    best = None
    for k in range(-5, 40):
        c = Y / 2 ** k
        if c < 0.5: break
        rr = round(c)
        if rr % 2 == 1:
            err = abs(c - rr) / c
            if best is None or err < best[2]: best = (k, rr, err)
    return best
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); out = []
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1 or p % 16 != 5: continue
        S7, S11 = S_pair(p); P = abs(S7) * abs(S11)
        if P < 1e-3 * p ** 0.75:
            out.append((p, 0, None, None)); print(p, "ZERO", "%.1e" % P, flush=True); continue
        k, c, err = odd_part(P / p ** 0.75)
        out.append((p, c, k, err)); print(p, "c", c, "k", k, "err %.1e" % err, flush=True)
    json.dump(out, open(f"twc11_cdist_{lo}_{hi}.json", "w"))
