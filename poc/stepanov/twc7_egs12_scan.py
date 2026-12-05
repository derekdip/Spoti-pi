import sys, json
import sympy as sp, numpy as np
from twc7_egs12 import sums
from twc6_scan import sl_np, recip
from twc7_onishi import cl_np
rows = []
for p in sp.primerange(13, int(sys.argv[1])):
    p = int(p)
    if p % 12 != 1: continue
    o = sums(p, dps=25); m = (p - 1) // 12
    nontriv = {}
    for t, F in enumerate(["sl", "1/sl", "cl"]):
        nz = [j for j in range(12) if o[j][t] > 1e-12]
        if F == "cl": allowed = [j for j in range(12) if j % 2 == 0]
        else:
            cls = {j % 4 for j in nz}; allowed = [j for j in range(12) if j % 4 in cls]
        nontriv[F] = [j for j in allowed if o[j][t] < 1e-12]
    a = [int(x) for x in sl_np(p, p - 2)]; b = [int(x) for x in recip(p, np.array(a, dtype=np.int64))]
    D = cl_np(p, p - 1)
    modp = {"sl": [j for j in range(1, 12) if j * m < len(a) and a[j * m] == 0 and (j * m) % 4 == 1],
            "1/sl": [j for j in range(1, 12) if j * m + 1 < len(b) and b[j * m + 1] == 0 and (j * m) % 4 == 3],
            "cl": [j for j in range(1, 12) if j * m < p and D[j * m] == 0 and (j * m) % 2 == 0]}
    rows.append(dict(p=p, complex=nontriv, modp=modp))
    print(p, p % 16, "complex zeros", nontriv, "| mod-p zero coefficients at degree j*m:", modp, flush=True)
json.dump(rows, open("twc7_egs12_scan.json", "w"))
