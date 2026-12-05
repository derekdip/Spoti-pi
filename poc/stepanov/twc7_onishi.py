"""TWC-7 (docs/twc7-prereg.md): the Onishi test."""
import sys, json, time
from math import comb
import numpy as np, sympy as sp, mpmath as mp
from twc6_scan import sl_np, recip
def cl_np(p, N):
    D = np.zeros(N + 1, dtype=np.int64); D[0] = 1; sq = np.zeros(N + 1, dtype=np.int64)
    for n in range(2, N + 1):
        m = n - 2
        sq[m] = int(np.dot(D[0:m + 1], D[m::-1]) % p)
        c = int(np.dot(sq[0:m + 1], D[m::-1]) % p)
        D[n] = (-2 * c * pow(n * (n - 1) % p, -1, p)) % p
    return [int(x) for x in D]
def mirror(zeros, elig, S):
    E = set(elig); z = [n for n in zeros if n in E]
    obs = sum(1 for n in z if S - n in z and S - n > n)
    null = comb(len(z), 2) / max(1, len(E) - 1)
    return obs, null, [(n, S - n) for n in z if S - n in z and S - n > n]
def minres(x, p): x %= p; return x - p if x > p // 2 else x
def egs(p):
    R = int(p ** .5) + 2
    a, b = next((a, b) for a in range(-R, R) for b in range(-R, R)
                if a * a + b * b == p and (a - 1 + b) % 4 == 0 and (b - a + 1) % 4 == 0)
    r = (-a * pow(b, -1, p)) % p          # i = r mod lambda (lambda | a + b i  =>  i == -a/b)
    assert (r * r + 1) % p == 0
    mp.mp.dps = 40
    w = mp.gamma(0.25) ** 2 / (2 * mp.sqrt(2 * mp.pi))
    sl = lambda z: mp.ellipfun('sn', mp.sqrt(2) * z, m=0.5) / mp.ellipfun('dn', mp.sqrt(2) * z, m=0.5) / mp.sqrt(2)
    assert abs(sl(w / 2) - 1) < mp.mpf(10) ** -30
    cl = lambda u: sl(u + w / 2)
    lam = mp.mpc(a, b); q4 = {1: 1, r: 1j, p - 1: -1, p - r: -1j}
    s = mp.mpc(0)
    for n in range(1, p):
        s += q4[pow(n, (p - 1) // 4, p)] * cl((1 - 1j) * w * n / lam)
    return s / 2, (a, b)
if __name__ == "__main__":
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16000
    EMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
    out = dict(O1=[], O2=[], O3=[], O4=[], O5=[])
    t0 = time.time()
    for p in sp.primerange(13, PMAX):
        p = int(p)
        if p % 4 != 1: continue
        d = 3 * (p - 1) // 4; S = 3 * (p - 1) // 2
        if p % 8 == 5:
            a = [int(x) for x in sl_np(p, p - 2)]
            if p % 16 == 13:
                A = minres(-a[d] * pow(4, -1, p), p); out["O1"].append((p, A, A % 2 == 1 and A != 0))
                out["O5"].append((p, "sl", a[d] != 0))
            else:
                b = [int(x) for x in recip(p, np.array(a, dtype=np.int64))]   # 1/sl degree m-1 <-> b[m]
                out["O5"].append((p, "inv_sl", b[d + 1] != 0))
            zeros = [n for n in range(1, len(a)) if n % 4 == 1 and a[n] == 0]
            elig = [n for n in range(1, len(a)) if n % 4 == 1 and n != d and 1 <= S - n < len(a)]
            out["O3"].append((p,) + mirror(zeros, elig, S))
        else:
            D = cl_np(p, p - 1)
            zeros = [n for n in range(0, p) if n % 2 == 0 and D[n] == 0]
            elig = [n for n in range(0, p) if n % 2 == 0 and n != d and 0 <= S - n < p]
            out["O4"].append((p, D[d] == 0) + mirror(zeros, elig, S))
            if p < EMAX:
                e, lam = egs(p); out["O2"].append((p, lam, float(abs(e)), D[d] == 0, bool(abs(e) < 1e-20)))
    print(f"computed in {time.time()-t0:.0f}s")
    o1 = out["O1"]; print("O1:", sum(x[2] for x in o1), "/", len(o1), "odd&nonzero; first", o1[:6])
    o2 = out["O2"]; agree = sum(1 for x in o2 if x[3] == x[4]); vz = sum(x[4] for x in o2)
    print("O2: agreement", agree, "/", len(o2), "; egs=0 share", round(vz / len(o2), 3), "; egs=0 primes", [x[0] for x in o2 if x[4]][:20])
    print("O2 sample |egs|:", [(x[0], f"{x[2]:.3g}") for x in o2[:8]])
    obs = sum(x[1] for x in out["O3"]); null = sum(x[2] for x in out["O3"])
    print("O3: sl mirror pairs", obs, "null", round(null, 3), [ (x[0], x[3]) for x in out["O3"] if x[1]][:10])
    obs4 = sum(x[2] for x in out["O4"]); null4 = sum(x[3] for x in out["O4"])
    print("O4: cl mirror pairs", obs4, "null", round(null4, 3), [(x[0], x[4]) for x in out["O4"] if x[2]][:10])
    cz = [x for x in out["O4"] if x[1]]
    print("cl central vanishing share (p=1 mod 8, all p<PMAX):", round(len(cz) / len(out["O4"]), 3))
    print("O5: central nonvanishing", sum(x[2] for x in out["O5"]), "/", len(out["O5"]), "fails:", [x for x in out["O5"] if not x[2]][:10])
    # O6
    for flag in (True, False):
        grp = [x for x in out["O4"] if x[1] == flag]
        print(f"O6: central zero={flag}: primes {len(grp)}, with off-centre cl mirror pair {sum(1 for x in grp if x[2])}, pairs {sum(x[2] for x in grp)} vs null {sum(x[3] for x in grp):.3f}")
    v = dict(O1=all(x[2] for x in o1), O2=agree == len(o2) and 0.08 <= vz / len(o2) <= 0.35,
             O3=obs >= max(3, 5 * null), O4=obs4 >= 3 * null4 and obs4 > 0, O5=all(x[2] for x in out["O5"]))
    print("verdict:", v)
    json.dump(dict(out=out, verdict=v), open("twc7.json", "w"), default=str)
