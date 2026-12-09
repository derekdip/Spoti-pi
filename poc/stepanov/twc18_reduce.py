"""Reduction: s = dim{ d in <i,1+i> : d square mod lambda, d in W2(D) }. Tabulate A(D) = <i,1+i> cap W2(D)."""
import json, collections
from twc16_selmer import val, PI, cls_l
from twc18_local2 import canon2, gm, gpow, U7, eqmod
from twc7_lfun import primary
T = {k: frozenset((c[0], tuple(c[1])) for c in v) for k, v in json.load(open("twc18_local2_table.json")).items()}
def key(D):
    v, u = val(D, PI); r = next(r for r in U7 if eqmod(u, r, 7)); return f"{v % 4}|{r[0]},{r[1]}"
NAMES = {"i": (0, 1), "1+i": (1, 1), "i(1+i)": (-1, 1)}
CL = {n: canon2(g) for n, g in NAMES.items()}
A = {k: tuple(n for n in NAMES if CL[n] in W) for k, W in T.items()}
print("A(D) = which of i, 1+i, i(1+i) lie in W2(D), counts over the 256 D-classes:", collections.Counter(A.values()))
S17 = json.load(open("twc17_selmer_13_20000.json")); ok = 0; tot = 0; summ = collections.Counter()
for p, row in S17.items():
    p = int(p); lam = primary(p); r = (-lam[0] * pow(lam[1], -1, p)) % p
    Q = tuple(n for n, g in NAMES.items() if cls_l(g, lam, r, p) == (0, 1))
    for j in ("3", "9"):
        D = tuple(row[j]["D"]); a = A[key(D)]; s = len(set(a) & set(Q)); s = {0: 0, 1: 1, 3: 2}[s]
        tot += 1; ok += s == row[j]["s"]
        summ[(j, p % 16, Q, a)] += 1
print("reduction formula reproduces s:", ok, "/", tot)
print("\n(j, p mod 16, squares-mod-lambda among {i,1+i,i(1+i)}, A(D)) -> count")
for k, v in sorted(summ.items()): print(" ", k, v)
