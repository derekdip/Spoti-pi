"""Do zeros occur only for some 2-adic classes? Tabulate zero rate by (series, class, ind(1+i) mod 12, p mod 16)."""
import json, glob, sys
from collections import defaultdict
from twc7_lfun import primary
from twc8_confirm import canon
from twc15_fitclass import CLASSES
R = {}
for f in glob.glob("twc11_zeros_*.json"): R.update({int(k): v for k, v in json.load(open(f)).items()})
def ind12(p):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r); e = (p - 1) // 12
    h = pow((1 + r) % p, e, p); G = pow(g, e, p)
    return next(k for k in range(12) if pow(G, k, p) == h)
I = {p: ind12(p) for p in R}
json.dump(I, open("twc16_ind1i.json", "w"))
for cls in CLASSES:
    for F in ("sl", "1/sl", "cl"):
        tab = defaultdict(lambda: [0, 0])
        for p, d in R.items():
            z, el = d[F]
            if cls[0] not in el: continue
            key = (I[p], p % 16); tab[key][0] += 1; tab[key][1] += cls[0] in z
        if not tab or sum(v[1] for v in tab.values()) == 0: continue
        tot = sum(v[0] for v in tab.values()); zt = sum(v[1] for v in tab.values())
        allowed = {k: v for k, v in tab.items() if v[1] > 0}
        frac = sum(v[0] for v in allowed.values()) / tot
        print(f"{F:4s} {str(cls):8s} trials {tot:5d} zeros {zt:4d} | classes (ind(1+i) mod 12, p mod 16) with zeros: {len(allowed)}/{len(tab)} covering {frac:.2f} of primes; "
              f"rate within those {zt / sum(v[0] for v in allowed.values()):.3f}")
        print("      zero-free classes with >=40 trials:", sorted([k for k, v in tab.items() if v[1] == 0 and v[0] >= 40]))
