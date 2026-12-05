"""LEG-2 D4 (post-hoc, declared family) + undeclared extras, labelled."""
import json
from collections import defaultdict
from lemniscate import v
R = {int(p): {int(n): r for n, r in d.items()} for p, d in json.load(open("leg2_801.json")).items()}
def carries(a, b, p):
    c = k = 0
    while a or b or c:
        s = a % p + b % p + c; c = 1 if s >= p else 0; k += c; a //= p; b //= p
    return k
def dsum(n, q):
    s = 0
    while n: s += n % q; n //= q
    return s
fam = {}
for j in range(-4, 5):
    fam[f"v_p(n{j:+d})"] = lambda n, p, j=j: v(n + j, p) if n + j > 0 else None
    fam[f"v_p(k{j:+d})"] = lambda n, p, j=j: v((n - 1) // 4 + j, p) if (n - 1) // 4 + j > 0 else None
fam["v_p((n+1)/2)"] = lambda n, p: v((n + 1) // 2, p)
fam["v_p((n-1)/2)"] = lambda n, p: v((n - 1) // 2, p) if n > 1 else None
for j in range(1, 9):
    fam[f"carries(n,{j})"] = lambda n, p, j=j: carries(n, j, p)
    fam[f"carries(k,k*{j})"] = lambda n, p, j=j: carries((n - 1) // 4, ((n - 1) // 4) * j, p)
fam["(n*p - (p^2-1)F)?? base-p^2 digit sum"] = lambda n, p: dsum(n, p * p)
print("D4 declared family: functions matching r exactly at all n and all p:")
hits = [name for name, f in fam.items() if all(f(n, p) == r for p in R for n, r in R[p].items())]
print("  ", hits or "none")
best = sorted(((sum(f(n, p) == r for p in R for n, r in R[p].items()), name) for name, f in fam.items()), reverse=True)[:4]
tot = sum(len(d) for d in R.values())
print(f"  best partial matches (of {tot}):", best)
print("\nExtra, not in the prereg: is r periodic in n modulo (p^2-1)p^e for small e?")
for p in R:
    for e in range(0, 3):
        M = (p * p - 1) * p ** e; cls = defaultdict(set)
        for n, r in R[p].items(): cls[n % M].add(r)
        if M < 801 / 2:
            amb = sum(1 for s in cls.values() if len(s) > 1)
            print(f"  p={p} mod {M}: {amb} of {len(cls)} residue classes have more than one value of r")
print("\nExtra: positivity pattern for p=3, n<=200 (n, r):", [(n, r) for n, r in R[3].items() if n <= 200 and r])
