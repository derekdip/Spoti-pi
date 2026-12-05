"""TWC-8 fix: when alpha*chi_j(alpha) is unit-invariant, the character is unramified at 2 and a_n for even n must be kept.
Build a_n = (1/4) * sum over ALL alpha with N alpha = n of alpha*chi_j(alpha mod lambda) (zero on non-invariant classes)."""
import sys, json, cmath
from collections import defaultdict
import cypari2, sympy as sp
from twc7_lfun import primary
from twc8_hecke import pari, elig
def analyse(p, js):
    NM = 110 * p if p > 100 else 15000
    a, b = primary(p); r = (-a * pow(b, -1, p)) % p; g = int(sp.primitive_root(p))
    ind = {}; x = 1
    for s in range(p - 1): ind[x] = s; x = x * g % p
    R = int(NM ** .5) + 1; pts = []
    for X in range(-R, R + 1):
        for Y in range(-R, R + 1):
            n = X * X + Y * Y; t = (X + Y * r) % p
            if 0 < n <= NM and t: pts.append((n, complex(X, Y), ind[t] % 12))
    out = {}
    for j in js:
        v = [0j] * NM
        for n, al, e in pts: v[n - 1] += al * cmath.exp(2j * cmath.pi * j * e / 12) / 4
        vec = pari([pari.complex(c.real, c.imag) for c in v]); fe = []
        for k in range(0, 10):
            L = pari.lfuncreate([vec, 1, [0, 1], 2, 2 ** k * p, 0])
            try: pari.lfunrootres(L); fe.append((int(pari.lfuncheckfeq(L)), k, L))
            except cypari2.PariError: pass
        fe.sort(key=lambda t: t[0]); ok = fe[0][0] <= -30 and fe[1][0] >= -15
        out[j] = dict(ok=ok, k=fe[0][1], fe=fe[0][0], absL=abs(complex(pari.lfun(fe[0][2], 1))) if ok else None)
    return out
if __name__ == "__main__":
    raw = json.load(open("twc8_raw.json")); rows = json.load(open("twc7_order12.json"))["rows"]; Z = defaultdict(dict)
    for p, F, z in rows: Z[p][F] = sorted(z)
    fixed = {}
    for ps in sorted(raw, key=int):
        p = int(ps); js = [j for j in range(1, 12) if not raw[ps][f"0,{j}"]["ok"]]
        if not js: continue
        o = analyse(p, js); fixed[ps] = o
        print(p, p % 16, {j: (o[j]["ok"], o[j]["k"], o[j]["fe"], None if o[j]["absL"] is None else float("%.2e" % o[j]["absL"])) for j in js}, flush=True)
    json.dump(fixed, open("twc8_fixed.json", "w"))
    # rescore trivial eta with fixes merged
    for F in ("cl", "sl", "1/sl"):
        agree = tot = ne = agree_ne = unk = 0; miss = []
        for ps in sorted(raw, key=int):
            p = int(ps); js = [j for j in range(1, 12) if elig(F, p, j)]
            if not js: continue
            vs = {j: fixed.get(ps, {}).get(j, raw[ps][f"0,{j}"]) for j in js}
            if not all(v["ok"] for v in vs.values()): unk += 1; continue
            Lz = [j for j in js if vs[j]["absL"] < 1e-10]; Sz = [j for j in Z[p][F] if j in js]
            tot += 1; agree += Lz == Sz
            if Lz or Sz: ne += 1; agree_ne += Lz == Sz
            if Lz != Sz: miss.append((p, Sz, Lz))
        print(F, "trivial eta (fixed):", agree, "/", tot, "| nonempty", agree_ne, "/", ne, "| unvalidated", unk, "| misses", miss)
