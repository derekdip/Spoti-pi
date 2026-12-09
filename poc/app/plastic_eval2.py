"""Evaluate F1-F4 of docs/plastic-results-and-prereg2.md (exact integer arithmetic)."""
import math, json
from plastic_rho import rho2
u = [0, 0, 1]
while u[-1] < 10 ** 82: u.append(u[-2] + u[-3])
R = [(u[m], rho2(u[m + 1], u[m]) / u[m]) for m in range(len(u) - 2) if 10 ** 15 < u[m] <= 10 ** 80]
lg = lambda n: math.log10(n)
A = [(n, r) for n, r in R if n < 1e66]
print("F1: n in (1e15,1e66):", len(A), "| max rho/n = 1/%.1f" % (1 / max(r for _, r in A)),
      "| frac in [1/145,1/138]: %.3f" % (sum(1 / 145 <= r <= 1 / 138 for _, r in A) / len(A)),
      "->", "PASS" if max(r for _, r in A) <= 1 / 140 and sum(1 / 145 <= r <= 1 / 138 for _, r in A) >= .85 * len(A) else "FAIL")
first = next(R[i][0] for i in range(len(R) - 2) if all(R[i + j][1] < 1 / 400 for j in range(3)))
print("F2: first run of 3 with rho/n<1/400 starts at n=1e%.2f -> %s" % (lg(first), "PASS" if 1e67 <= first <= 1e69 else "FAIL"))
C = [(n, r) for n, r in R if n >= 1e70]
print("F3: n in [1e70,1e80]:", len(C), "| max rho/n = 1/%.1f" % (1 / max(r for _, r in C)),
      "| frac in [1/660,1/630]: %.3f" % (sum(1 / 660 <= r <= 1 / 630 for _, r in C) / len(C)),
      "->", "PASS" if max(r for _, r in C) <= 1 / 600 and sum(1 / 660 <= r <= 1 / 630 for _, r in C) >= .8 * len(C) else "FAIL")
d1 = sum(r < 1 / 283 for _, r in A) / len(A); d2 = sum(r < 1 / 1291 for _, r in C) / len(C)
print("F4: dip fraction plateau1 %.3f, plateau2 %.3f -> %s" % (d1, d2, "PASS" if d1 <= .15 and d2 <= .15 else "FAIL"))
print("transition region:", [("1e%.1f" % lg(n), "1/%.0f" % (1 / r)) for n, r in R if 1e65 < n < 1e71])
json.dump([(str(n), r) for n, r in R], open("plastic_eval2.json", "w"))
