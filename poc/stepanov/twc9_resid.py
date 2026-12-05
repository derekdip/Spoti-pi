"""Are normalized order-12 coefficients small integers mod p (like Asai's A_lambda)?"""
import sys
import numpy as np, sympy as sp
from twc6_scan import sl_np, recip
from twc7_onishi import cl_np, minres
from twc8_hecke import elig
PMAX = int(sys.argv[1]); acc = {}
for p in sp.primerange(13, PMAX):
    p = int(p)
    if p % 12 != 1: continue
    m = (p - 1) // 12
    a = [int(x) for x in sl_np(p, p - 2)]; b = [int(x) for x in recip(p, np.array(a, dtype=np.int64))]; D = cl_np(p, p - 1)
    fac = [1]
    for n in range(1, p): fac.append(fac[-1] * n % p)
    get = {"sl": lambda d: a[d], "1/sl": lambda d: b[d + 1], "cl": lambda d: D[d]}
    for F in get:
        for j in range(1, 12):
            if not elig(F, p, j): continue
            d = j * m
            try: c = get[F](d) % p
            except IndexError: continue
            for nm, v in (("c", c), ("d!c", c * fac[d]), ("c/d!", c * pow(fac[d], -1, p))):
                acc.setdefault((F, j, nm), []).append(abs(minres(v % p, p)) / p)
for k in sorted(acc):
    v = np.array(acc[k]); print(k, "n", len(v), "frac<0.01: %.2f" % (v < 0.01).mean(), "median %.3f" % np.median(v))
