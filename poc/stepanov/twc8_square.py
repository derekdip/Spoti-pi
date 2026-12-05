"""Is psi*chi_j = (conjugate-self-dual) * mu^2 ?  Necessary: p-part of central character omega^{j m} is a square
(possibly times the Legendre symbol) in the cyclic group of characters mod p  <=>  j*m even."""
import json, cmath
from collections import defaultdict, Counter
import sympy as sp
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
# 1) numeric check of the central character: phi((n))/n for integers n coprime to 2p, compared with omega^{j m}
def central_check(p, j):
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = canon(p, r); m = (p - 1) // 12
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    worst = 0
    for n in range(3, 400, 2):
        if n % p == 0: continue
        al = n if n % 4 == 1 else -n                       # primary generator of (n)
        phi = al * cmath.exp(2j * cmath.pi * j * (ind[al % p] % 12) / 12)
        pred = n * (1 if n % 4 == 1 else -1) * (-1) ** ((j * m) * (n % 4 == 3)) * cmath.exp(2j * cmath.pi * j * m * ind[n % p] / (p - 1))
        worst = max(worst, abs(phi - pred))
    return worst
print("central character = n * chi_-4(n) * (+-1) * omega^{jm}(n): max error",
      max(central_check(p, j) for p in (61, 109, 193, 409) for j in (7, 11)))
# 2) zeros vs the square condition, all p = 1 mod 12 < 16000 (series zero sets = L zero sets, TWC-8)
rows = json.load(open("twc7_order12.json"))["rows"]; T = Counter(); ex = defaultdict(list)
for p, F, z in rows:
    m = (p - 1) // 12
    for j in (7, 11):
        if not elig(F, p, j): continue
        cond = "square OK (m even)" if (j * m) % 2 == 0 else "NOT square (m odd)"
        T[(F, cond, j in z)] += 1
        if j in z and j == 7 and len(ex[(F, cond)]) < 8: ex[(F, cond)].append(p)
for F in ("cl", "sl", "1/sl"):
    for cond in ("square OK (m even)", "NOT square (m odd)"):
        z, n = T[(F, cond, True)], T[(F, cond, True)] + T[(F, cond, False)]
        print(f"{F:5s} j=7,11 {cond:20s}: zeros {z:3d} / {n:4d} positions", "examples", ex[(F, cond)])
