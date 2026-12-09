"""Evaluate P1-P4 of docs/plastic-prereg.md."""
import mpmath as mp, numpy as np, json
from plastic_rho import rho2, predict_from_cf
mp.mp.dps = 120
th = max(mp.polyroots([1, 0, -1, -1], maxsteps=300, extraprec=400), key=lambda z: abs(z)).real
def conv(x, K=60):
    out = []; p0, q0, p1, q1 = 0, 1, 1, 0; y = x
    for _ in range(K):
        t = int(mp.floor(y)); p0, q0, p1, q1 = p1, q1, t * p1 + p0, t * q1 + q0; out.append((p1, q1)); y = 1 / (y - t)
    return out
X12 = (th - 1, conv(th - 1)); X13 = (th ** 2 - 1, conv(th ** 2 - 1))
def pred(X, n):
    x, cv = X; best = n
    for p, q in cv:
        if q > n: break
        best = min(best, q * max(1, int(mp.nint(n * abs(q * x - p)))))
    return best
u = [0, 0, 1]
while u[-1] < 10 ** 16: u.append(u[-2] + u[-3])
rows = []
for m in range(len(u) - 2):
    n = u[m]
    if not (25000 < n < 10 ** 15): continue
    r12, r13 = rho2(u[m + 1], n), rho2(u[m + 2], n)
    rows.append(dict(n=n, r12=r12, r13=r13, p12=pred(X12, n), p13=pred(X13, n)))
ok = sum(max(r["r12"] / r["p12"], r["p12"] / r["r12"]) <= 2 and max(r["r13"] / r["p13"], r["p13"] / r["r13"]) <= 2 for r in rows)
print(f"P1: {ok}/{len(rows)} n values agree within 2x (need >= 95%)")
for r in rows:
    print(f"  n={r['n']:>16d}  rho12/n=1/{r['n']/r['r12']:8.1f} (pred 1/{r['n']/r['p12']:8.1f})   rho13/n=1/{r['n']/r['r13']:8.1f} (pred 1/{r['n']/r['p13']:8.1f})")
f12 = next(r["n"] for r in rows if r["r12"] / r["n"] < 1 / 30); f13 = next(r["n"] for r in rows if r["r13"] / r["n"] < 1 / 30)
print(f"P2: first rho12/n<1/30 at n={f12} (window [2e5,1e6]) -> {'PASS' if 2e5 <= f12 <= 1e6 else 'FAIL'};"
      f" first rho13/n<1/30 at n={f13} (window [6e5,3e6]) -> {'PASS' if 6e5 <= f13 <= 3e6 else 'FAIL'}")
v12 = [r for r in rows if r["n"] >= 2.3e6 and r["r12"] / r["n"] > 1 / 120]; v13 = [r for r in rows if r["n"] >= 7e6 and r["r13"] / r["n"] > 1 / 120]
print(f"P3: violations rho12 {len(v12)}, rho13 {len(v13)} -> {'PASS' if not v12 and not v13 else 'FAIL'}", [r['n'] for r in v12 + v13])
def e12sq(a, n):
    k = np.arange(n, dtype=np.int64); x = (k * (a % n)) % n / n; y = k / n
    B = lambda t: 2 * np.pi ** 2 * (t * t - t + 1 / 6)
    return float((B(y) * B(x)).mean())
n0 = next(r["n"] for r in rows); n1 = next(r["n"] for r in rows if r["n"] > 2.3e6)
m0 = u.index(n0); m1 = u.index(n1)
t0 = n0 ** 2 * e12sq(u[m0 + 1], n0); t1 = n1 ** 2 * e12sq(u[m1 + 1], n1)
print(f"P4: n^2 e12^2 at n={n0}: {t0:.3g}; at n={n1}: {t1:.3g}; ratio {t1/t0:.1f} (need >= 50) -> {'PASS' if t1/t0 >= 50 else 'FAIL'}")
print("  trajectory n^2 e12^2:", [(u[m], round(u[m] ** 2 * e12sq(u[m + 1], u[m]), 2)) for m in range(m0, m1 + 1)])
json.dump(rows, open("plastic_eval.json", "w"))
