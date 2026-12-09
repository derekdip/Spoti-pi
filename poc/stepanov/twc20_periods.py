"""TWC-20: periods T_k of Psi_t = cl((1-i) varpi t / lam) over chi_lam cosets; P_lam = prod (X - T_k); 2-adic data.
See docs/twc20-prereg.md."""
import numpy as np, json, math, sys
from twc11_cdist import sl_c, VP
from twc7_lfun import primary
import sympy
Y = {}
for f in ("twc17_y_13_10000.json", "twc17_y_10000_20000.json"): Y.update(json.load(open(f)))
SQ2 = {(1, 0), (1, 2), (9, 1), (9, 3)}; ASAI = {(1, 0), (9, 1)}
def v2int(n):
    n = abs(int(n)); return 99 if n == 0 else (n & -n).bit_length() - 1
def vg(z):  # v_{1+i} of a Gaussian integer = v_2 of its norm
    a, b = int(round(z.real)), int(round(z.imag)); return v2int(a * a + b * b)
def polymul(P, Q):
    out = [0j] * (len(P) + len(Q) - 1)
    for i, x in enumerate(P):
        for j, y in enumerate(Q): out[i + j] += x * y
    return out
rows = []
for p in sorted(int(k) for k in Y):
    if p % 8 != 1 or p >= 3000: continue
    a, b = primary(p); lam = complex(a, b); r = (-a * pow(b, -1, p)) % p
    rp = [pow(r, k, p) for k in range(4)]
    t = np.arange(1, (p - 1) // 2 + 1)
    kk = np.array([rp.index(pow(int(x), (p - 1) // 4, p)) for x in t])
    psi = sl_c(VP / 2 - (1 - 1j) * VP * t / lam)
    T = [complex(np.sum(psi[kk == k])) for k in range(4)]
    P = [1 + 0j]
    for Tk in T: P = polymul(P, [-Tk, 1])           # coefficients low->high
    err = max(abs(c - complex(round(c.real), round(c.imag))) for c in P)
    R = T[0] + 1j * T[1] - T[2] - 1j * T[3]
    x = Y[str(p)]["ind1i"] % 4; cell = (p % 16, x)
    y = Y[str(p)]["9"][1]; a2 = y / (4 * (2 if cell in SQ2 else 1)); al = round(math.sqrt(a2))
    vR_pred = 2 * v2int(al) + (cell in SQ2) if al else 99
    vR4 = vg(R ** 4) if abs(R) > 1e-6 else 99       # R^4 in K
    Pm = [int(round(c.real)) + int(round(c.imag)) for c in P]   # reduce mod (1+i): a+bi -> a+b mod 2
    fac = sympy.factor_list(sympy.Poly(list(reversed(Pm)), sympy.Symbol('X'), modulus=2))
    degs = sorted(sum([[f.degree()] * e for f, e in fac[1]], []))
    sep = all(e == 1 for f, e in fac[1])
    tr = sum(T); n02 = ((T[0] - T[2]) * (T[1] - T[3])) ** 2; n01 = (T[0] - T[1]) * (T[1] - T[2]) * (T[2] - T[3]) * (T[3] - T[0])
    disc = 1
    for i in range(4):
        for j in range(i + 1, 4): disc *= (T[i] - T[j]) ** 2
    rows.append(dict(p=p, cell=cell, asai=cell in ASAI, al=al, err=err, vR4=vR4, vR_pred=vR_pred,
                     degs=degs, sep=sep, vtr=vg(tr), v02=vg(n02), v01=vg(n01), vdisc=vg(disc),
                     P=[[int(round(c.real)), int(round(c.imag))] for c in P], maxT=max(abs(z) for z in T)))
json.dump(rows, open("twc20_rows.json", "w"))
print("primes", len(rows), "max rounding err %.2e" % max(r['err'] for r in rows), "max|T| %.1f" % max(r['maxT'] for r in rows))
print("G1b vR4 == 4*vR_pred:", sum(r['vR4'] == 4 * r['vR_pred'] or (r['al'] == 0 and r['vR4'] == 99) for r in rows), "/", len(rows))
from collections import Counter
print("G1c (cell -> residue-degree multiset, separable):")
for c in sorted({r['cell'] for r in rows}):
    print(" ", c, Counter((tuple(r['degs']), r['sep']) for r in rows if r['cell'] == c))
