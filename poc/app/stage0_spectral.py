"""Applications Stage 0 #3: spectral test of LCG multipliers (see docs/app-stage0-spectral-prereg.md)."""
import math, random, sys, json, itertools
from fpylll import IntegerMatrix, LLL, GSO, Enumeration
import cypari2
pari = cypari2.Pari()
HERM = {2: 4/3, 3: 2, 4: 4, 5: 8, 6: 64/3, 7: 64, 8: 256}   # gamma_t^t
def nu2(a, m, t):
    B = IntegerMatrix(t, t); B[0, 0] = m
    for i in range(1, t): B[i, 0] = -pow(a, i, m); B[i, i] = 1
    LLL.reduction(B); best = min(sum(B[i, j] ** 2 for j in range(t)) for i in range(t))
    M = GSO.Mat(B); M.update_gso()
    try:
        sol = Enumeration(M).enumerate(0, t, best * (1 + 1e-9), 0)
        for _, c in sol:
            v = [sum(int(round(c[i])) * B[i, j] for i in range(t)) for j in range(t)]
            n = sum(x * x for x in v)
            if n: best = min(best, n)
    except Exception: pass   # EnumerationError: nothing strictly shorter than the LLL vector
    return best
def f(a, m, t): return math.sqrt(nu2(a, m, t)) / (HERM[t] ** (1 / (2 * t)) * m ** (1 / t))
def score(a, m): fs = [f(a, m, t) for t in range(2, 9)]; return min(fs), fs
def brute(a, m, t, R=None):
    R = R or int(math.isqrt(m) + 2); best = None
    for h in itertools.product(range(-R, R + 1), repeat=t - 1):
        s = sum(h[i] * pow(a, i + 1, m) for i in range(t - 1)) % m
        for h0 in (-s, m - s, -s - m, m - s + m):  # nearby lifts
            pass
        h0 = -s % m; h0 = min(h0, h0 - m, key=abs)
        n = h0 * h0 + sum(x * x for x in h)
        if n and (best is None or n < best): best = n
    return best
def prim_factors(m): return [int(q) for q in pari(f"factor({m-1})[,1]")]
def is_prim(a, m, P): return all(pow(a, (m - 1) // q, m) != 1 for q in P)
def roots(poly, m): return [int(pari(f"lift({r})")) for r in pari(f"polrootsmod({poly},{m})")]
if __name__ == "__main__":
    rng = random.Random(1)
    # C0
    bad = 0; primes = [p for p in range(500, 2000) if pari(f"isprime({p})")]
    for _ in range(500):
        m = rng.choice(primes); a = rng.randrange(2, m); t = rng.choice([2, 3, 4])
        R = int(m ** (1 / t) * 1.5) + 2
        bad += nu2(a, m, t) != brute(a, m, t, R)
    mm = 2**31 - 1
    print("C0 brute mismatches:", bad, "/500; MINSTD nu2^2 =", nu2(16807, mm, 2), "(expect 282475250)", flush=True)
    out = {}
    for m in (2**31 - 1, 2**61 - 1):
        P = prim_factors(m); res = {}
        phi = (1 + 5 ** .5) / 2; th = 1.324717957244746
        c1 = {"golden round(m/phi)": round(m / phi), "plastic round(m/theta)": round(m / th)}
        for name, pol in (("plastic root", "x^3-x-1"), ("tribonacci root", "x^3-x^2-x-1")):
            for r in roots(pol, m): c1[f"{name} {r}"] = r
        for k, a in c1.items():
            s, fs = score(a, m); res[k] = (s, fs, is_prim(a, m, P))
            print(m, k, "S=%.3f" % s, "f2..f8=", [round(x, 3) for x in fs], "prim" if is_prim(a, m, P) else "notprim", flush=True)
        N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
        rand = []
        while len(rand) < N:
            a = rng.randrange(2, m)
            if is_prim(a, m, P): rand.append(score(a, m)[0])
        nf = []; tried = 0
        while len(nf) < N:
            c = [rng.choice((-1, 0, 1)) for _ in range(7)] + [rng.choice((-1, 1))]
            pol = "x^8" + "".join(f"{'+' if ci > 0 else '-'}x^{7-i}" for i, ci in enumerate(c[:7]) if ci) + ("+1" if c[7] > 0 else "-1")
            tried += 1
            for r in roots(pol, m):
                if is_prim(r, m, P) and len(nf) < N: nf.append(score(r, m)[0])
        rand.sort(); nf.sort()
        st = lambda v: dict(best=v[-1], median=v[len(v) // 2], p99=v[int(.99 * len(v))])
        print(m, "random:", st(rand), "\n", m, "deg8 roots:", st(nf), "polys tried", tried, flush=True)
        out[str(m)] = dict(c1={k: v[0] for k, v in res.items()}, rand=st(rand), nf=st(nf))
    json.dump(out, open("stage0_spectral.json", "w"), indent=1)
