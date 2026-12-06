"""TWC-15 validity checks on a sample of test primes: integrality of Y and zero/non-zero separation."""
import sys, numpy as np, sympy as sp, random
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
from twc14_c import fit, CLASSES
random.seed(5); ps = random.sample([int(p) for p in sp.primerange(200000, 500000) if p % 12 == 1], 40)
worst_fit = 0; worst_sep = np.inf
for p in ps:
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12
    v = sl_c(VP / 2 - (1 - 1j) * VP * t / lam); scale = np.sqrt(np.sum(np.abs(v) ** 2))
    S = {j: np.sum(np.exp(-2j * np.pi * j * e / 12) * v) for j in range(1, 12)}
    for cl in CLASSES:
        j, jp = cl[0], cl[-1]
        if not elig("cl", p, j): continue
        m = min(abs(S[j]), abs(S[jp]))
        if m < 1e-8 * scale: continue
        worst_sep = min(worst_sep, m / (1e-8 * scale))
        k, c, err = fit(abs(S[j]) * abs(S[jp]) / p ** ((j + jp) / 24)); worst_fit = max(worst_fit, err)
print(f"cl sample of {len(ps)} primes: worst integer-fit rel err {worst_fit:.1e} (need < 1e-7); min nonzero |S| / threshold {worst_sep:.1e} (need > 1e4)")
