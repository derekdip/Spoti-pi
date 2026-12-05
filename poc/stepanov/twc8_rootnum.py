"""Are the order-12 central zeros forced by the root number? Needs self-duality (real a_n) and eps = -1."""
import sys, json, cmath
from collections import Counter
import sympy as sp
from twc7_lfun import primary
from twc7_lfun3 import isprim
from twc8_confirm import analyse, canon
def realness(p, j, NM=3000):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    inv = (j * ind[r]) % 12 == 9; R = int(NM ** .5) + 1; v = [0j] * (NM + 1)
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y; t = (X + Y * r) % p
            if 0 < n <= NM and t and (inv or isprim(X, Y)):
                v[n] += complex(X, Y) * cmath.exp(2j * cmath.pi * j * (ind[t] % 12) / 12) / (4 if inv else 1)
    return max(abs(c.imag) for c in v) / max(abs(c) for c in v)
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    tab = Counter(); rows = []
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1: continue
        o = analyse(p)
        for j, v in o.items():
            if not v["ok"]: tab["unvalidated"] += 1; continue
            eps = complex(*v["eps"]); zero = v["absL"] < 1e-10
            selfdual = realness(p, j) < 1e-9
            epsr = "+1" if abs(eps - 1) < 1e-6 else "-1" if abs(eps + 1) < 1e-6 else "complex"
            tab[(f"j={j}", "selfdual" if selfdual else "not-sd", epsr, "zero" if zero else "nonzero")] += 1
            rows.append((p, j, selfdual, [eps.real, eps.imag], v["absL"]))
        print(p, "zeros", [j for j in o if o[j]["ok"] and o[j]["absL"] < 1e-10],
              "eps at zeros", {j: tuple(round(x, 3) for x in o[j]["eps"]) for j in o if o[j]["ok"] and o[j]["absL"] < 1e-10}, flush=True)
    for k in sorted(tab, key=str): print(k, tab[k])
    json.dump(rows, open(f"twc8_rootnum_{lo}_{hi}.json", "w"))
