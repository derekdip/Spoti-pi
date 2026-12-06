"""TWC-16 inputs: lattice cell size per (class, series).
kappa_F: |L_j L_j'| = kappa_F * p^(s-1) * Y   (Y = |S_j S_j'|/p^s, Euler-corrected for 1/sl), measured on p < 1300.
Ymin_F: smallest non-zero Y over p < 60000."""
import json, math, cmath, numpy as np, sympy as sp
from collections import defaultdict
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
CL = [(1, 5), (2, 10), (4, 8), (7, 11), (3, 3), (6, 6), (9, 9)]
rows = json.load(open("twc8_rootnum_13_1300.json")); L = {(p, j): a for p, j, sd, eps, a in rows}
def Yvals(p):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12; i1 = int(ind[(1 + r) % p])
    s1 = sl_c(2 * VP * t / lam); vals = {"sl": s1, "1/sl": 1 / s1, "cl": sl_c(VP / 2 - (1 - 1j) * VP * t / lam)}
    out = {}
    for j, jp in CL:
        F = next(F for F in vals if elig(F, p, j)); v = vals[F]; scale = np.sqrt(np.sum(np.abs(v) ** 2))
        S = [np.sum(np.exp(-2j * np.pi * jj * e / 12) * v) for jj in (j, jp)]
        if min(map(abs, S)) < 1e-8 * scale: out[(j, jp)] = (F, 0.0); continue
        Y = abs(S[0]) * abs(S[1]) / p ** ((j + jp) / 24)
        if F == "1/sl": Y /= abs(1 - (1 + 1j) * cmath.exp(2j * math.pi * j * i1 / 12) / 2) * abs(1 - (1 + 1j) * cmath.exp(2j * math.pi * jp * i1 / 12) / 2)
        out[(j, jp)] = (F, Y)
    return out
kap = defaultdict(list); Ys = defaultdict(list)
for p in sp.primerange(13, 60000):
    p = int(p)
    if p % 12 != 1: continue
    for (j, jp), (F, Y) in Yvals(p).items():
        Ys[(j, jp, F)].append(Y)
        if (p, j) in L and Y > 0:
            s = (j + jp) / 24; kap[(j, jp, F)].append(L[(p, j)] * L[(p, jp)] * p ** (1 - s) / Y)
res = {}
for key in sorted(Ys):
    y = np.array(Ys[key]); nz = y[y > 1e-9]; k = np.array(kap.get(key, [np.nan]))
    ymin = nz.min() if len(nz) else None
    res[str(key)] = dict(kappa=float(np.median(k)), kappa_relspread=float(np.std(k) / np.median(k)) if len(k) > 1 else None,
                         n_kappa=len(k), Ymin=float(ymin) if ymin else None, n=len(y), zeros=int((y <= 1e-9).sum()),
                         Y_over_Ymin_small=sorted(set(np.round(nz / ymin, 3).tolist()))[:8] if ymin else None)
    print(key, res[str(key)])
json.dump(res, open("twc16_cells.json", "w"), indent=1)
