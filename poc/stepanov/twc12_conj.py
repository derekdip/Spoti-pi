"""Does the order-12 zero pattern depend on p only, or on lambda vs lambda-bar?  Recompute sl/1/sl/cl zero sets with
the conjugate primary prime lambda-bar (a - b i is also primary when a + b i is? check and use the primary associate)."""
import json, sys
import numpy as np, sympy as sp
import twc7_lfun, twc11_zeros
from twc7_lfun3 import isprim
orig = twc7_lfun.primary
def primary_bar(p):
    a, b = orig(p)
    for u, (x, y) in enumerate([(a, -b), (b, a), (-a, b), (-b, -a)]):     # associates of a - b i
        if isprim(x, y): return (x, y)
res = {"same": 0, "diff": 0}; ex = []
for p in sp.primerange(13, int(sys.argv[1])):
    p = int(p)
    if p % 12 != 1: continue
    A = twc11_zeros.zsets(p)
    twc11_zeros.primary = primary_bar; B = twc11_zeros.zsets(p); twc11_zeros.primary = orig
    for F in ("sl", "1/sl", "cl"):
        za, zb = sorted(A[F][0]), sorted(B[F][0])
        if za or zb:
            k = "same" if za == zb else "diff"; res[k] += 1
            if len(ex) < 12: ex.append((p, F, za, zb))
print(res); print(ex)
