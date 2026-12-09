"""Exploratory: 2-adic structure of |a_lambda| (sign not available) for l = 1 mod 8, j = 9 (E_lam) and j = 3 (E_lam^3).
Y = 4 c a^2, c = 2 for sqrt2-cells, 1 for zeta8-cells. Invariants: v = v2(a), w = (a/2^v)^2 mod 16 in {1, 9} (odd part = +-1 or +-3 mod 8)."""
import json, collections, itertools
from twc7_lfun import primary
R = [r for r in json.load(open("twc17_rows.json")) if r["p"] % 8 == 1]
C2 = {(1, 0), (1, 2), (9, 1), (9, 3)}
def inv(r):
    c = 2 if (r["p16"], r["i1"] % 4) in C2 else 1
    if r["zero"]: return None
    a2 = r["y"] // (4 * c); v = 0
    while a2 % 4 == 0: a2 //= 4; v += 1
    return v, a2 % 16
data = []
for r in R:
    a, b = primary(r["p"])
    data.append(dict(j=r["j"], p=r["p"], s=r["s"], x=r["i1"] % 4, inv=inv(r), a=a, b=b))
def table(keyf, j, filt=lambda d: True):
    T = collections.defaultdict(collections.Counter)
    for d in data:
        if d["j"] == j and filt(d): T[keyf(d)][d["inv"] if d["inv"] else "Z"] += 1
    return T
for j in (9, 3):
    print(f"\n=== j={j}: (p mod 32, chi(1+i) exp) -> (v2(a), oddpart^2 mod 16) ===")
    for k, v in sorted(table(lambda d: (d["p"] % 32, d["x"]), j).items()): print(" ", k, dict(v))
# determinism search outside the class (s=0): is w = oddpart^2 mod 16 a function of lambda mod 2^M ?
for j in (9, 3):
    for M in (3, 4, 5, 6):
        T = table(lambda d: (d["a"] % 2 ** M, d["b"] % 2 ** M, d["x"]), j, lambda d: d["s"] == 0)
        det = sum(1 for v in T.values() if len(v) == 1); 
        print(f"j={j} s=0: invariant determined by (lam mod 2^{M}, chi exp)? cells {len(T)}, single-valued {det}")
