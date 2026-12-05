"""Search: S_7 = 0  <=>  sum_k c_k * ind(x_k) = 0 mod 3, x_k in {1+i, a, b, 3, 2+i, 1+2i}, (a+bi = lambda primary)."""
import json, itertools
from collections import defaultdict
import sympy as sp
from twc7_lfun import primary
from twc8_hecke import elig
rows = json.load(open("twc7_order12.json"))["rows"]; Z = defaultdict(dict)
for p, F, z in rows: Z[p][F] = z
names = ["1+i", "a", "b", "3", "2+i", "2-i"]
data = []
for p in sorted(Z):
    if p > 8000: continue
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p
    g = int(sp.primitive_root(p))
    els = [(1 + r) % p, a % p, b % p, 3, (2 + r) % p, (2 - r) % p]
    I = [sp.discrete_log(p, x, g) % 3 for x in els]
    for F in ("cl", "sl", "1/sl"):
        if elig(F, p, 7): data.append((F, p, I, 7 in Z[p][F]))
print("cases", len(data))
for F in ("cl", "sl", "1/sl"):
    D = [d for d in data if d[0] == F]; best = []
    for c in itertools.product(range(3), repeat=len(names)):
        if not any(c): continue
        pred = [sum(ci * Ii for ci, Ii in zip(c, I)) % 3 == 0 for _, _, I, _ in D]
        acc = sum(pr == z for pr, (_, _, _, z) in zip(pred, D)) / len(D)
        best.append((acc, c))
    best.sort(reverse=True)
    print(F, "n", len(D), "zero rate %.3f" % (sum(d[3] for d in D) / len(D)), "best:", [(round(a, 3), {n: ci for n, ci in zip(names, c) if ci}) for a, c in best[:4]])
