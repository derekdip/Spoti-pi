"""Checks on the exact (1+i)-adic image table, and exact recomputation of TWC-17 Selmer ranks."""
import json, itertools
from twc16_selmer import gm, gpow, val, PI, cls_l
from twc18_local2 import U7, eqmod, canon2 as cls2
from twc7_lfun import primary
T = {k: {(c[0], tuple(c[1])) for c in v} for k, v in json.load(open("twc18_local2_table.json")).items()}
# representatives for the 16 square classes
REP = {}
for a in range(-8, 9):
    for b in range(-8, 9):
        if (a, b) != (0, 0): REP.setdefault(cls2((a, b)), (a, b))
assert len(REP) == 16
mul = lambda c, d: cls2(gm(REP[c], REP[d]))
sub = all(all(mul(c, d) in S for c in S for d in S) for S in T.values())
print("every image is a subgroup:", sub, "| distinct images:", len({frozenset(S) for S in T.values()}))
def key(D):
    v, u = val(D, PI); r = next(r for r in U7 if eqmod(u, r, 7)); return f"{v % 4}|{r[0]},{r[1]}"
def keyN(k, N):
    v, uu = k.split("|"); u = tuple(map(int, uu.split(","))); r = next(r for r in U7 if eqmod(u, r, N)) if N else (1, 0)
    return (v, r)
for N in range(8):
    g = {}; ok = all(g.setdefault(keyN(k, N), frozenset(S)) == frozenset(S) for k, S in T.items())
    if ok: print("image determined by v(D) mod 4 and unit part mod pi^%d (%d groups)" % (N, len(g))); break
# per valuation: which precision suffices
for v in "0123":
    for N in range(8):
        g = {}; ok = all(g.setdefault(keyN(k, N), frozenset(S)) == frozenset(S) for k, S in T.items() if k.startswith(v))
        if ok: print("  v(D)=%s: unit part mod pi^%d suffices (%d distinct images)" % (v, N, len(set(g.values())))); break
# exact global Selmer for TWC-17 primes
S17 = json.load(open("twc17_selmer_13_20000.json")); agree = 0; tot = 0; mism = []
for p, row in S17.items():
    p = int(p); lam = primary(p); r = (-lam[0] * pow(lam[1], -1, p)) % p
    for j in ("3", "9"):
        D = tuple(row[j]["D"]); W2 = T[key(D)]
        Wl = {cls_l((1, 0), lam, r, p), cls_l(gm((-1, 0), D), lam, r, p)}
        G = []
        for e in itertools.product((0, 1), repeat=3):
            d = (1, 0)
            for g_, ee in zip([(0, 1), PI, lam], e):
                if ee: d = gm(d, g_)
            G.append(d)
        n = sum(cls2(d) in W2 and cls_l(d, lam, r, p) in Wl for d in G); s = n.bit_length() - 2
        tot += 1; agree += s == row[j]["s"]
        if s != row[j]["s"]: mism.append((p, j, s, row[j]["s"]))
print("exact-image Selmer ranks vs TWC-17 sampled:", agree, "/", tot, "mismatches:", mism[:10])
