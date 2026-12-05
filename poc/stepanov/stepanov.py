"""STEP-1: Stepanov's method for |S| = #{x in F_p : f(x) a nonzero square}, f cubic, with multiplicity m as a dial.
See docs/stepanov-toy-prereg.md. (a) counting optimizer, (b) exact construction over F_p, (c) m^3 counterfactual."""
from __future__ import annotations
import math, sys, json
import numpy as np

D = 3  # deg f

# ---------- polynomials mod p: int64 arrays, low degree first ----------
def trim(a):
    a = np.asarray(a, dtype=np.int64); nz = np.nonzero(a)[0]
    return a[: nz[-1] + 1] if len(nz) else a[:0]

def padd(a, b, p):
    n = max(len(a), len(b)); r = np.zeros(n, np.int64); r[: len(a)] += a; r[: len(b)] += b; return trim(r % p)

def pmul(a, b, p):
    if len(a) == 0 or len(b) == 0: return np.zeros(0, np.int64)
    r = np.zeros(len(a) + len(b) - 1, dtype=object)
    for i, ai in enumerate(a.tolist()):
        if ai: r[i: i + len(b)] += ai * b.astype(object)
    return trim(np.array([int(x) % p for x in r], dtype=np.int64))

def pscale(a, s, p): return trim((a * (s % p)) % p)

def pder(a, p):
    if len(a) <= 1: return np.zeros(0, np.int64)
    return trim((a[1:] * np.arange(1, len(a))) % p)

def ppow(a, e, p):
    r = np.array([1], np.int64); b = a.copy()
    while e:
        if e & 1: r = pmul(r, b, p)
        b = pmul(b, b, p); e >>= 1
    return r

def peval(a, x, p):
    r = 0
    for c in reversed(a.tolist()): r = (r * x + c) % p
    return r

def mult_at(a, s, p, cap):
    """multiplicity of the root s of a (up to cap) by repeated synthetic division."""
    k = 0; a = a.tolist()
    while k < cap and a:
        q = [0] * (len(a) - 1); acc = 0
        for i in range(len(a) - 1, 0, -1):
            acc = (acc * s + a[i]) % p; q[i - 1] = acc
        if (acc * s + a[0]) % p != 0: break
        a = q; k += 1
    return k

# ---------- (a) counting optimizer ----------
def best_bound(p, m, cube=False):
    """min over K <= (p-D)/2 of deg R / m with the least J giving more unknowns than conditions."""
    c = (p - 1) // 2
    extra = (D - 1) * m * m * (m - 1) // 2 if cube else (D - 1) * m * (m - 1) // 2
    K = np.arange(m // 2 + 1, (p - D) // 2 + 1, dtype=np.int64)
    K = K[2 * K > m]
    if len(K) == 0: return None
    J = (m * (K - 1) + extra) // (2 * K - m) + 1
    degR = (J - 1) * p + c * D + K - 1
    i = int(np.argmin(degR))
    return (degR[i] / m, int(J[i]), int(K[i]))

def sweep(p, cube=False, mmax=None):
    mmax = mmax or min(p - 1, int(6 * (p ** (1/3 if cube else 1/2))) + 8)
    rows = []
    for m in range(1, mmax + 1):
        r = best_bound(p, m, cube)
        if r: rows.append((m, r[0] - p / 2, r[1], r[2]))
    return rows

# ---------- (b) exact construction ----------
def make_f(p, seed=0):
    rng = np.random.default_rng(seed + p)
    while True:
        a, b = int(rng.integers(1, p)), int(rng.integers(1, p))
        if (4 * a ** 3 + 27 * b ** 2) % p: return np.array([b, a, 0, 1], np.int64)

def nullvec(M, p):
    """a nonzero vector v with M v = 0 mod p (M: E x U, U > E)."""
    M = M.copy() % p; E, U = M.shape; piv = []; r = 0
    for col in range(U):
        if r == E: break
        rows = np.nonzero(M[r:, col])[0]
        if len(rows) == 0: continue
        i = r + rows[0]; M[[r, i]] = M[[i, r]]
        M[r] = (M[r] * pow(int(M[r, col]), p - 2, p)) % p
        others = np.nonzero(M[:, col])[0]; others = others[others != r]
        if len(others): M[others] = (M[others] - np.outer(M[others, col], M[r])) % p
        piv.append(col); r += 1
    free = [c for c in range(U) if c not in set(piv)][0]
    v = np.zeros(U, np.int64); v[free] = 1
    for k, col in enumerate(piv): v[col] = (-M[k, free]) % p
    return v

def construct(p, m, J, K, f):
    c = (p - 1) // 2; fd = pder(f, p)
    fpow = [np.array([1], np.int64)]
    for _ in range(m): fpow.append(pmul(fpow[-1], f, p))
    degs = [J + K - 1 + l * (D - 1) for l in range(m)]       # length of T_l coefficient vector (deg+1)
    offs = np.cumsum([0] + degs); E = int(offs[-1]); U = 2 * J * K
    M = np.zeros((E, U), np.int64)
    for k in range(K):
        mono = np.zeros(k + 1, np.int64); mono[k] = 1
        s = mono.copy(); ders = mono.copy()
        for l in range(m):
            t0 = pmul(fpow[l], ders, p)   # f^l r^(l)
            for j in range(J):
                for e, t in ((0, t0), (1, s)):
                    col = (j * 2 + e) * K + k
                    if len(t):
                        assert j + len(t) <= degs[l], (l, j, len(t), degs[l])
                        M[offs[l] + j: offs[l] + j + len(t), col] = t
            ders = pder(ders, p)
            s = padd(pscale(pmul(fd, s, p), c - l, p), pmul(f, pder(s, p), p), p)
    v = nullvec(M, p)
    assert not np.any((M @ v) % p)
    fc = ppow(f, c, p); R = np.zeros(0, np.int64)
    for j in range(J):
        r0 = trim(v[(j * 2) * K:(j * 2 + 1) * K]); r1 = trim(v[(j * 2 + 1) * K:(j * 2 + 2) * K])
        term = padd(r0, pmul(r1, fc, p), p)
        if len(term):
            shifted = np.zeros(j * p + len(term), np.int64); shifted[j * p:] = term; R = padd(R, shifted, p)
    S = [x for x in range(p) if peval(f, x, p) and pow(peval(f, x, p), c, p) == 1]
    if len(R) == 0: return dict(p=p, m=m, J=J, K=K, R_zero=True, S=len(S))
    mults = [mult_at(R, s, p, m + 5) for s in S]
    degR = len(R) - 1
    return dict(p=p, m=m, J=J, K=K, R_zero=False, degR=degR, S=len(S), min_mult=min(mults),
                bound=degR / m, ok=min(mults) >= m and m * len(S) <= degR)

if __name__ == "__main__":
    out = {}
    # (b) exact construction
    print("== (b) exact construction over F_p ==")
    ex = []
    for p in (31, 53, 101, 151):
        f = make_f(p)
        rows = sweep(p); mstar = min(rows, key=lambda r: r[1])[0]
        for m in sorted({2, max(2, mstar // 2), mstar, mstar + 2}):
            b, J, K = best_bound(p, m)
            r = construct(p, m, J, K, f); ex.append(r)
            print(r, flush=True)
    out["exact"] = ex
    # (a) optimizer: the balance
    print("\n== (a) best bound - p/2 against m ==")
    res = {}
    for cube in (False, True):
        tab = []
        for p in (1009, 10007, 100003, 1000003):
            rows = sweep(p, cube)
            m, err, J, K = min(rows, key=lambda r: r[1])
            tab.append((p, m, err))
            print(f"{'m^3' if cube else 'real'} p={p}: m*={m} (m*/sqrt p={m/math.sqrt(p):.3f}, m*/p^(1/3)={m/p**(1/3):.3f}); "
                  f"best error={err:.1f} (/sqrt p={err/math.sqrt(p):.3f}, /p^(2/3)={err/p**(2/3):.3f})")
            if p == 10007 and not cube:
                print("   U-shape at p=10007:", [(r[0], round(r[1])) for r in rows if r[0] in (1, 2, 4, 8, 16, 32, 64, 100, 150, 200, 300)])
        lp = np.log([t[0] for t in tab]); le = np.log([t[2] for t in tab]); lm = np.log([t[1] for t in tab])
        res["cube" if cube else "real"] = dict(table=tab, err_exp=float(np.polyfit(lp, le, 1)[0]), m_exp=float(np.polyfit(lp, lm, 1)[0]))
        print(f"   fitted exponents: error ~ p^{res['cube' if cube else 'real']['err_exp']:.3f}, m* ~ p^{res['cube' if cube else 'real']['m_exp']:.3f}")
    out["opt"] = res
    # verdict
    S1 = all(not r["R_zero"] and r["ok"] for r in ex)
    S5 = all(r["bound"] >= r["S"] for r in ex if not r["R_zero"])
    t = res["real"]["table"]; ms = [x[1] / math.sqrt(x[0]) for x in t]; es = [x[2] / math.sqrt(x[0]) for x in t]
    S2 = max(ms) / min(ms) <= 4 and all(np.mean(ms) / 2 <= v <= 2 * np.mean(ms) for v in ms)
    S3 = max(es) / min(es) <= 2
    S4 = 0.6 <= res["cube"]["err_exp"] <= 0.72
    print(f"\nS1 {S1}; S2 {S2}; S3 {S3}; S4 {S4} (exp {res['cube']['err_exp']:.3f}); S5 {S5}")
    out["verdict"] = dict(S1=S1, S2=S2, S3=S3, S4=S4, S5=S5)
    json.dump(out, open(__file__.replace("stepanov.py", "step1.json"), "w"), indent=1, default=float)
