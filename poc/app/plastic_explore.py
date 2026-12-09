"""Exploratory: (1) roots/Pisot property; (2) continued fractions of theta, theta^2 with convergent denominators;
(3) ANOVA decomposition of the worst-case error into projections {1},{2},{3},{12},{13},{23},{123}
for recurrence lattices vs best Korobov at the same n."""
import numpy as np, mpmath as mp, itertools
from stage0_lattice3d import wce_tab
from stage0_lattice3d_rec import seq
mp.mp.dps = 80
SEQ = {"plastic": ((0, 1, 1), [1, 0, -1, -1]), "tribonacci": ((1, 1, 1), [1, -1, -1, -1]), "totreal": ((-1, 2, 1), [1, 1, -2, -1])}
def cf(x, n=30):
    a = []; qs = []; q0, q1 = 0, 1
    for _ in range(n):
        ai = int(mp.floor(x)); a.append(ai); q0, q1 = q1, ai * q1 + q0; qs.append(q1); x = 1 / (x - ai)
    return a, qs
for name, (c, poly) in SEQ.items():
    r = sorted(mp.polyroots(poly, maxsteps=200, extraprec=200), key=lambda z: -abs(z)); th = r[0].real
    print(f"\n{name}: |roots| =", [mp.nstr(abs(z), 6) for z in r])
    for lab, x in (("theta", th), ("theta^2", th ** 2)):
        a, qs = cf(x - mp.floor(x) if x > 1 else x)
        print(f"  CF({lab} frac): a =", a[1:24]); print("     denominators q:", qs[:24])
def anova(z, n):
    T = wce_tab(n) - 1; k = np.arange(n); cols = [T[(k * zj) % n] for zj in z]; out = {}
    for rr in (2, 3):
        for S in itertools.combinations(range(3), rr):
            out["".join(str(s + 1) for s in S)] = np.prod([cols[s] for s in S], axis=0).mean()
    return out
print("\nANOVA (projection contributions to e^2; 1-D terms are 0 for rank-1 lattices)")
for name, (c, _) in SEQ.items():
    u = seq(c, 25000)
    for m in range(len(u) - 2):
        n = abs(u[m])
        if n < 1000 or n > 25000: continue
        z = (1, u[m + 1] % n, u[m + 2] % n); A = anova(z, n)
        best = min(range(1, n), key=lambda a: sum(anova((1, a, a * a % n), n).values()))
        B = anova((1, best, best * best % n), n)
        print(f"{name:10s} n={n:6d} rec:", {k: f"{v:.1e}" for k, v in A.items()}, "| bestKor:", {k: f"{v:.1e}" for k, v in B.items()})
