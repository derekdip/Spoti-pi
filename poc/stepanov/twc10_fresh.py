"""TWC-10: order-12 zero sets for fresh primes 16000<p<32000 (exact mod p), scored by s-class."""
import sys, json, time
from collections import Counter
import numpy as np, sympy as sp
from twc6_scan import sl_np, recip
from twc7_onishi import cl_np
from twc8_hecke import elig
conj = {j: next(k for k in range(12) if k % 4 == j % 4 and (k + j) % 3 == 0) for j in range(12)}
lo, hi = int(sys.argv[1]), int(sys.argv[2]); rows = []; t0 = time.time()
for p in sp.primerange(lo, hi):
    p = int(p)
    if p % 12 != 1: continue
    m = (p - 1) // 12
    a = [int(x) for x in sl_np(p, p - 2)]; b = [int(x) for x in recip(p, np.array(a, dtype=np.int64))]; D = cl_np(p, p - 1)
    get = {"sl": lambda d: a[d] if d < len(a) else None, "1/sl": lambda d: b[d + 1] if d + 1 < len(b) else None, "cl": lambda d: D[d] if d < p else None}
    for F, g in get.items():
        z = [j for j in range(1, 12) if elig(F, p, j) and g(j * m) is not None and g(j * m) % p == 0]
        e = [j for j in range(1, 12) if elig(F, p, j) and g(j * m) is not None]
        rows.append((p, F, z, e))
    if len(rows) % 60 == 0: print(p, round(time.time() - t0), flush=True); json.dump(rows, open(f"twc10_fresh_{lo}_{hi}.json", "w"))
json.dump(rows, open(f"twc10_fresh_{lo}_{hi}.json", "w"))
pos = Counter(); zer = Counter()
for p, F, z, e in rows:
    for j in e: s = (j + conj[j]) / 24; pos[(F, s)] += 1; zer[(F, s)] += j in z
for k in sorted(pos): print("RATE", k, "%d/%d = %.4f" % (zer[k], pos[k], zer[k] / pos[k]))
