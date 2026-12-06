"""TWC-15 prep: how does |L(1,psi chi_j)| scale against the Gauss-sum cofactor |S_j S_j'|/p^s?"""
import json, numpy as np, cmath, math
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
from twc8_hecke import elig
rows = json.load(open("twc8_rootnum_13_1300.json"))
L = {(p, j): a for p, j, sd, eps, a in rows}
CL = [(1, 5), (2, 10), (4, 8), (7, 11), (3, 3), (6, 6), (9, 9)]
out = []
for p in sorted({p for p, j in L}):
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p; g = canon(p, r)
    t = np.arange(1, p); ind = np.zeros(p, dtype=np.int64); x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    e = ind[t] % 12; i1 = int(ind[(1 + r) % p])
    s1 = sl_c(2 * VP * t / lam); vals = {"sl": s1, "1/sl": 1 / s1, "cl": sl_c(VP / 2 - (1 - 1j) * VP * t / lam)}
    for j, jp in CL:
        if (p, j) not in L or (p, jp) not in L: continue
        F = next(F for F in vals if elig(F, p, j))
        S = [abs(np.sum(np.exp(-2j * np.pi * jj * e / 12) * vals[F])) for jj in (j, jp)]
        Y = S[0] * S[1] / p ** ((j + jp) / 24)
        if F == "1/sl": Y /= abs(1 - (1 + 1j) * cmath.exp(2j * math.pi * j * i1 / 12) / 2) * abs(1 - (1 + 1j) * cmath.exp(2j * math.pi * jp * i1 / 12) / 2)
        X = L[(p, j)] * L[(p, jp)]
        if X > 1e-8 and Y > 1e-8: out.append((p, j, F, X, Y))
for cls in CL:
    sub = [(p, F, X / Y) for p, j, F, X, Y in out if j == cls[0]]
    if len(sub) < 5: continue
    P = np.array([s[0] for s in sub]); R = np.array([s[2] for s in sub])
    sl, ic = np.polyfit(np.log(P), np.log(R), 1)
    byF = {F: np.round(np.median([r for _, f, r in sub if f == F]), 4) for F in ("sl", "1/sl", "cl") if any(f == F for _, f, _ in sub)}
    print(cls, "n", len(sub), "log(L L'/Y) slope in log p: %.3f" % sl, "| spread sd %.3f" % np.std(np.log(R) - (sl * np.log(P) + ic)), "| median ratio by series", byF)
