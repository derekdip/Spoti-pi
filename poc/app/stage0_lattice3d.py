"""Stage 0 (exploratory, lattice rules): in d=3, is an algebraic/recursive generating vector z=(1,a,a^2) mod p,
a a root mod p of a cubic, competitive with search (best Korobov, CBC)?  Criterion: worst-case error e(z) in the
unweighted Korobov space, alpha=2: e^2 = -1 + (1/p) sum_k prod_j (1 + 2 pi^2 B2({k z_j/p})), B2(x)=x^2-x+1/6.
Cubics: x^3+x^2-2x-1 (totally real, cyclic, disc 49 -- Frolov-type), x^3-x-1 (one real root, 'plastic'),
x^3-x^2-x-1 (tribonacci, one real root)."""
import numpy as np, sympy as sp, time, json
def wce_tab(p):
    x = np.arange(p) / p; return 1 + 2 * np.pi ** 2 * (x * x - x + 1 / 6)
def wce(z, p, T):
    k = np.arange(p); pr = np.ones(p)
    for zj in z: pr = pr * T[(k * zj) % p]
    return np.sqrt(max(pr.mean() - 1, 0))
def best_korobov(p, T):
    k = np.arange(p); best = (9, None)
    for a in range(1, p):
        e = wce((1, a, a * a % p), p, T)
        if e < best[0]: best = (e, a)
    return best
def cbc(p, T):
    k = np.arange(p); base = T[k]                 # z1 = 1
    e2 = [(base * T[(k * c) % p]).mean() for c in range(1, p)]; z2 = 1 + int(np.argmin(e2))
    base = base * T[(k * z2) % p]
    e3 = [(base * T[(k * c) % p]).mean() for c in range(1, p)]; z3 = 1 + int(np.argmin(e3))
    return wce((1, z2, z3), p, T), (1, z2, z3)
POLYS = {"totreal_x3+x2-2x-1": [1, 1, -2, -1], "plastic_x3-x-1": [1, 0, -1, -1], "tribonacci_x3-x2-x-1": [1, -1, -1, -1]}
def roots_mod(c, p): return [a for a in range(p) if (c[0] * a ** 3 + c[1] * a * a + c[2] * a + c[3]) % p == 0]
rng = np.random.default_rng(1); out = []
for p in [int(q) for q in sp.primerange(1000, 12000)][::37]:
    T = wce_tab(p); t = time.time(); ek, a = best_korobov(p, T); tk = time.time() - t
    ec, zc = cbc(p, T)
    rand = np.median([wce((1, *rng.integers(1, p, 2)), p, T) for _ in range(200)])
    row = dict(p=p, korobov=ek, cbc=ec, rand_med=rand)
    for name, c in POLYS.items():
        rs = roots_mod(c, p); row[name] = min(wce((1, r, r * r % p), p, T) for r in rs) / ek if rs else None
    out.append(row)
    print(p, f"Kor {ek:.2e} CBC/Kor {ec/ek:.2f} rand/Kor {rand/ek:.1f} |",
          " ".join(f"{n.split('_')[0]} {row[n]:.2f}" if row[n] else f"{n.split('_')[0]} --" for n in POLYS), flush=True)
json.dump(out, open("stage0_lattice3d.json", "w"))
