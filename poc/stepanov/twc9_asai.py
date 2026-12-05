"""Order-12 analogue of Asai's rule: are zeros at j=7,11 confined to specific values of ind(1+i) mod 12 (canonical g)?"""
import json
from collections import defaultdict, Counter
import sympy as sp
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
rows = json.load(open("twc7_order12.json"))["rows"]; Z = defaultdict(dict)
for p, F, z in rows: Z[p][F] = z
T = defaultdict(Counter)
for p in sorted(Z):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    e = sp.discrete_log(p, (1 + r) % p, g) % 12
    for F in ("cl", "sl", "1/sl"):
        for j in (7, 1, 9, 3, 6, 2, 4):
            if elig(F, p, j): T[(F, j, p % 16)][(e, j in Z[p][F])] += 1
for k in sorted(T):
    c = T[k]; es = sorted({e for e, _ in c})
    print(k, " ".join(f"ind(1+i)={e}: {c[(e, True)]}/{c[(e, True)] + c[(e, False)]}" for e in es))
