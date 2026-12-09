"""What are the D's? D = eps * lam^k * (1+i)^t with eps a unit; tabulate (j, k, t, eps) and i in W2(D) vs Asai."""
import json, collections
from twc16_selmer import gm, gpow, gdivexact, val, PI
from twc7_lfun import primary
from twc18_reduce import A, key
S17 = json.load(open("twc17_selmer_13_20000.json")); Y = {}
for f in ("twc17_y_13_10000.json", "twc17_y_10000_20000.json"): Y.update(json.load(open(f)))
tab = collections.Counter()
for p, row in S17.items():
    lam = primary(int(p)); ip = int(p)
    for j in ("3", "9"):
        D = tuple(row[j]["D"]); t, u = val(D, PI); k = 0
        while True:
            q = gdivexact(u, lam)
            if q is None: break
            u = q; k += 1
        i1 = Y[p]["ind1i"]; chi = (int(j) * i1) % 12            # exponent of zeta12, sign convention of TWC-17
        asai = (ip % 16 == 1 and chi == 0) or (ip % 16 == 9 and chi == 3)
        tab[(j, k, t, u, ip % 16 in (1, 9), asai, "i" in A[key(D)])] += 1
print("(j, k, t, unit eps, p=1 mod 8, Asai, i in W2(D)) -> count")
for kk, v in sorted(tab.items()): print(" ", kk, v)
