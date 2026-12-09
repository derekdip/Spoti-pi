"""Recompute egs(lambda) in Onishi-Sairaiji's normalization (l = 1 mod 8):
   egs = sum_{nu in S u iS} chi_lam(nu) psi(nu/lam), psi(u) = cl((1-i) varpi u), chi_lam(nu) = (nu/lam)_4,
   lam~ = gamma^{-1} prod_{r in S} phi(r/lam), phi(u) = sl((1-i) varpi u), lam~^4 = -lam (gamma a root of unity).
 Check: (1) S_9 (our cl series, all residues) = 2 egs; (2) A = egs / lam~^3 lies in (table factor) * Z with a_lam
 matching our v2 law, independent of the root-of-unity ambiguity in lam~."""
import numpy as np, json, cmath, math
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
from twc8_confirm import canon
Y = {}
for f in ("twc17_y_13_10000.json", "twc17_y_10000_20000.json"): Y.update(json.load(open(f)))
FAC = {(1, 0): 1j * 2 ** .5, (1, 2): 2 ** .5, (1, 1): cmath.exp(1j * math.pi / 4), (1, 3): 1j * cmath.exp(1j * math.pi / 4),
       (9, 0): 1j * cmath.exp(1j * math.pi / 4), (9, 2): cmath.exp(1j * math.pi / 4), (9, 1): 1j * 2 ** .5, (9, 3): 2 ** .5}
rows = []
for p in sorted(int(k) for k in Y):
    if p % 8 != 1 or p > 3000: continue
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p
    t = np.arange(1, p); e4 = np.array([0] * (p - 1))
    pw = np.array([pow(int(x), (p - 1) // 4, p) for x in t]); rp = [pow(r, k, p) for k in range(4)]
    chi = np.array([1j ** rp.index(v) for v in pw])                     # (t/lam)_4 with i = r mod lam
    cl = sl_c(VP / 2 - (1 - 1j) * VP * t / lam)                         # psi(t/lam)
    full = np.sum(chi * cl)
    # S: one rep per mu4-orbit {t, rt, -t, -rt}; S u iS: one rep per {+-} orbit
    seen = set(); S = []
    for x in range(1, p):
        if x in seen: continue
        orb = {x, r * x % p, (-x) % p, (-r * x) % p}; seen |= orb; S.append(x)
    SiS = S + [r * x % p for x in S]
    idx = {int(x): k for k, x in enumerate(t)}
    egs = sum(chi[idx[x]] * cl[idx[x]] for x in SiS)
    lt = np.prod(sl_c((1 - 1j) * VP * np.array(S) / lam))               # gamma * lam~
    g4 = lt ** 4 / (-lam)                                               # = gamma^4, a root of unity
    best = None
    for k in range(8):                                                  # resolve gamma in mu_8 ambiguity
        lam_t = lt * cmath.exp(-1j * math.pi * k / 4)
        A = egs / lam_t ** 3; x = Y[str(p)]["ind1i"] % 4; f = FAC[(p % 16, x)]; av = A / f
        if abs(av.imag) < 1e-6 * max(1, abs(av)) and (best is None or abs(av.real - round(av.real)) < best[1]): best = (k, abs(av.real - round(av.real)), round(av.real))
    rows.append((p, abs(full / egs - 2), abs(g4), best, Y[str(p)]["9"][1]))
bad = 0
for p, d2, g, best, y in rows:
    a_l = best[2] if best else None
    ok = best is not None and best[1] < 1e-6 and (a_l * a_l * 4 * (2 if abs(FAC[(p % 16, Y[str(p)]['ind1i'] % 4)]) > 1.2 else 1) == y)
    bad += not ok
    if p < 400 or not ok: print(p, "S9/egs=2 err %.1e" % d2, "|gamma^4| %.6f" % g, "gamma choice/frac err/a_lam:", best, "Y", y, "OK" if ok else "CHECK")
print("primes checked:", len(rows), "| problems:", bad)
