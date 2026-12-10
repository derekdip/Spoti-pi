"""Stage 0 #7 E1/E2: exact quadratic checks (docs/app-stage0-training-order-prereg.md)."""
import numpy as np, math
rng = np.random.default_rng(3)
def christ(a, b): n = a + b; return [((k + 1) * b) // n - (k * b) // n for k in range(n)]
def prod(A, B, w):
    M = np.eye(A.shape[0])
    for c in w: M = M @ (B if c else A)
    return M
rho = lambda M: max(abs(np.linalg.eigvals(M)))
def allorders(A, B, nmax=12):
    """yield (a, b, rho_christ, rho_min, rho_max) for every composition"""
    lvl = np.array([np.eye(A.shape[0])]); cnt = np.array([0])
    for n in range(1, nmax + 1):
        lvl = np.concatenate([lvl @ A, lvl @ B]); cnt = np.concatenate([cnt, cnt + 1])
        if n < 2: continue
        r = np.abs(np.linalg.eigvals(lvl)).max(axis=1)
        for b in range(1, n):
            sel = r[cnt == b]; yield n - b, b, rho(prod(A, B, christ(n - b, b))), sel.min(), sel.max()
def spd():
    t = rng.uniform(0, math.pi); R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    return R @ np.diag(np.exp(rng.uniform(math.log(.01), 0, 2))) @ R.T
def hb(h, eta, beta): return np.array([[1 + beta - eta * h, -beta], [1, 0.]])
def tally(gen, want):
    ok = tot = 0
    for a, b, rc, rmin, rmax in gen:
        tot += 1; ok += (rc <= rmin * (1 + 1e-9)) if want == "min" else (rc >= rmax * (1 - 1e-9))
    return ok, tot
# (a) plain GD
ok = tot = 0
for _ in range(200):
    HA, HB = spd(), spd(); eta = rng.uniform(.2, 1.9) / max(np.linalg.eigvalsh(HA).max(), np.linalg.eigvalsh(HB).max())
    o, t = tally(allorders(np.eye(2) - eta * HA, np.eye(2) - eta * HB), "min"); ok += o; tot += t
print(f"E1a plain GD: interleaved is the fastest order in {ok}/{tot} = {ok / tot:.4%}")
# (b) heavy ball overdamped, one direction
ok = tot = 0; draws = []
while len(draws) < 200:
    beta = rng.uniform(.5, .99); lim = (1 - math.sqrt(beta)) ** 2          # overdamped iff eta*h < (1-sqrt(beta))^2
    x1, x2 = rng.uniform(.02, .98, 2) * lim
    if abs(x1 - x2) < 1e-3 * lim: continue
    draws.append((hb(x1, 1, beta), hb(x2, 1, beta), beta))
for A, B, beta in draws:
    o, t = tally(allorders(A, B), "max"); ok += o; tot += t
print(f"E1b heavy ball, overdamped: interleaved is the SLOWEST order in {ok}/{tot} = {ok / tot:.4%}")
# (c) report: underdamped heavy ball; heavy ball on 2-D quadratics (4x4)
res = {"min": 0, "max": 0, "neither": 0}
for _ in range(200):
    beta = rng.uniform(.5, .99); lo = (1 - math.sqrt(beta)) ** 2; hi = (1 + math.sqrt(beta)) ** 2
    x1, x2 = rng.uniform(lo, hi, 2)
    for a, b, rc, rmin, rmax in allorders(hb(x1, 1, beta), hb(x2, 1, beta), 10):
        res["min" if rc <= rmin * (1 + 1e-9) else "max" if rc >= rmax * (1 - 1e-9) else "neither"] += 1
print("E1c heavy ball underdamped (one direction): interleaved is", res)
res = {"min": 0, "max": 0, "neither": 0}
def hb2(H, eta, beta): return np.block([[(1 + beta) * np.eye(2) - eta * H, -beta * np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
for _ in range(100):
    HA, HB = spd(), spd(); beta = rng.uniform(.5, .95); eta = rng.uniform(.05, 1.)
    for a, b, rc, rmin, rmax in allorders(hb2(HA, eta, beta), hb2(HB, eta, beta), 9):
        res["min" if rc <= rmin * (1 + 1e-9) else "max" if rc >= rmax * (1 - 1e-9) else "neither"] += 1
print("E1c heavy ball on 2-D quadratics (4x4, outside theorem): interleaved is", res)
# E2 effect size: steps to 1e-6, best order vs interleaved, (b) draws at composition (4,4) and (6,2)
for (a, b) in ((4, 4), (6, 2)):
    sav = []
    for A, B, beta in draws:
        best = min((rho(prod(A, B, [(m >> i) & 1 for i in range(a + b)])), m) for m in range(2 ** (a + b)) if bin(m).count("1") == b)[0]
        rc = rho(prod(A, B, christ(a, b)))
        sav.append(1 - math.log(rc) / math.log(best))        # fraction of steps saved by the best order
    print(f"E2 heavy ball overdamped ({a},{b}): steps saved by best order vs interleaved: median {np.median(sav):.3%}, 90th pct {np.percentile(sav, 90):.3%}, max {max(sav):.3%}")
