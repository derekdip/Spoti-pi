"""TWC-17 evaluation of T1-T4 (prereg docs/twc17-prereg.md)."""
import json
from collections import defaultdict, Counter
S = {int(k): v for k, v in json.load(open("twc17_selmer_13_20000.json")).items()}
Y = {}
for f in ("twc17_y_13_10000.json", "twc17_y_10000_20000.json"): Y.update({int(k): v for k, v in json.load(open(f)).items()})
def ev(y):
    if y == 0 or not isinstance(y, int): return None
    e = 0
    while y % 2 == 0: y //= 2; e += 1
    m = int(round(y ** .5)); return e if m * m == y else ("nonsq", y)
def chi(j, i1, sg): return (sg * j * i1) % 12          # exponent of zeta12
rows = []
for p in sorted(S):
    for j in (3, 9):
        F, y = Y[p][str(j)]; rows.append(dict(p=p, j=j, F=F, y=y, e=ev(y), zero=(y == 0), s=S[p][str(j)]["s"],
                                             p16=p % 16, i1=Y[p]["ind1i"]))
print("cases", len(rows), "zeros", sum(r["zero"] for r in rows), "non-square-form Y:", [r for r in rows if isinstance(r["e"], tuple)])
# convention for chi_j(1+i): pick the sign under which TWC-16's zero rule holds
def asai(r, sg):
    c = chi(r["j"], r["i1"], sg); return (r["p16"] == 1 and c == 0) or (r["p16"] == 9 and c == 3)
for sg in (1, -1): print("sign", sg, "zeros outside Asai class:", sum(r["zero"] and not asai(r, sg) for r in rows))
sg = min((1, -1), key=lambda g: sum(r["zero"] and not asai(r, g) for r in rows)); A = lambda r: asai(r, sg)
print("\nT1 zeros with s=0:", [(r["p"], r["j"]) for r in rows if r["zero"] and r["s"] < 1], "| zero s-dist", Counter(r["s"] for r in rows if r["zero"]))
reg5 = [r for r in rows if r["p"] % 8 == 5]
print("T2 p=5 mod 8 cases", len(reg5), "with s>0:", [(r["p"], r["j"], r["s"]) for r in reg5 if r["s"] > 0])
cl = [r for r in rows if r["p"] % 8 == 1]
print("T3 s>=1 outside Asai class:", sum(r["s"] >= 1 and not A(r) for r in rows), "of", sum(r["s"] >= 1 for r in rows), "s>=1 cases")
cell = lambda r: (r["j"], r["p16"], chi(r["j"], r["i1"], sg) % 12)
e0 = defaultdict(set)
for r in cl:
    if r["p"] < 10000 and r["s"] == 0 and not r["zero"]: e0[cell(r)].add(r["e"])
print("\nT4a training e0 per cell:", dict(sorted(e0.items())))
bad_a = [(r["p"], r["j"], cell(r), r["e"]) for r in cl if r["s"] == 0 and not r["zero"] and (len(e0[cell(r)]) != 1 or r["e"] not in e0[cell(r)])]
print("T4a violations (incl. multi-valued cells, new cells):", len(bad_a), bad_a[:20])
tb = [r for r in cl if r["s"] >= 1 and not r["zero"]]
test = [r for r in tb if len(e0.get(cell(r), ())) == 1]
bad_b = [(r["p"], r["j"], cell(r), r["e"], r["s"]) for r in test if not ((r["e"] - min(e0[cell(r)])) % 2 == 0 and r["e"] - min(e0[cell(r)]) >= 2)]
print("T4b testable", len(test), "violations", len(bad_b), bad_b[:20], "| untestable cells", sorted({cell(r) for r in tb if len(e0.get(cell(r), ())) != 1}))
print("\nDescriptive (cl regime): cell -> n, s-dist, zeros, e-dist by s")
tab = defaultdict(list)
for r in cl: tab[cell(r)].append(r)
for c in sorted(tab):
    R = tab[c]; d = defaultdict(Counter)
    for r in R: d[r["s"]]["Z" if r["zero"] else r["e"]] += 1
    print(c, "Asai" if A(R[0]) else "    ", len(R), {s: dict(v) for s, v in sorted(d.items())})
print("\nsl/1/sl regime: cell -> e-dist")
tab = defaultdict(Counter)
for r in reg5: tab[(r["j"], r["F"], r["p16"], chi(r["j"], r["i1"], sg))][(r["s"], r["e"])] += 1
for c in sorted(tab): print(c, dict(tab[c]))
json.dump(rows, open("twc17_rows.json", "w"))
