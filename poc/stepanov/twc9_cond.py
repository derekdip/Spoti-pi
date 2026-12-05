"""Is the order-12 zero triggered by a residuosity condition on p? Contingency of zero(F, j=7) vs ind(x) mod 12 for small x."""
import json
from collections import defaultdict, Counter
import sympy as sp
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
rows = json.load(open("twc7_order12.json"))["rows"]; Z = defaultdict(dict)
for p, F, z in rows: Z[p][F] = z
def index_data(p):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    # discrete logs mod p only for the few elements we need (baby-step via sympy)
    els = {"1+i": (1 + r) % p, "2": 2, "3": 3, "1-i": (1 - r) % p, "2+i": (2 + r) % p, "lam_bar": (a - b * r) % p}
    return {k: sp.discrete_log(p, v, g) % 12 for k, v in els.items()}
T = defaultdict(Counter)
for p in sorted(Z):
    if p > 16000: continue
    I = index_data(p)
    for F in ("cl", "sl", "1/sl"):
        if not elig(F, p, 7): continue
        z = 7 in Z[p][F]
        for k, v in I.items():
            T[(F, k, "mod3")][(v % 3, z)] += 1
            T[(F, k, "mod4")][(v % 4, z)] += 1
for (F, k, md), c in sorted(T.items()):
    cls = sorted({x for x, _ in c})
    rates = {x: "%d/%d" % (c[(x, True)], c[(x, True)] + c[(x, False)]) for x in cls}
    print(F, k, md, rates)
