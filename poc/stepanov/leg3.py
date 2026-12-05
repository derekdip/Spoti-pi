"""LEG-3 checks (docs/leg3-prereg.md)."""
import random
from fractions import Fraction as Fr
from math import comb
from lemniscate import v
PS = (3, 7, 11, 19, 23); NMAX = 40001
def vf(x, p): return None if x == 0 else v(abs(x.numerator), p) - v(x.denominator, p)
def lam(n, q):
    s, Q = 0, q
    while Q <= n: s += n // Q; Q *= q
    return s
KMAX = (NMAX - 1) // 4
u = [Fr(1)]
for k in range(1, KMAX + 1): u.append(u[-1] * Fr((2 * k) * (2 * k - 1), k * k * 4))   # binom(2k,k)/4^k
a = lambda n: u[(n - 1) // 4] / n if n % 4 == 1 else Fr(0)          # arcsl coefficients

for p in PS:
    q = p * p
    bad = {s: [] for s in (+1, -1)}
    for n in range(1, NMAX + 1, 4):
        for s in (+1, -1):
            c = a(n) + (s * a(n // q) / p if n % q == 0 and (n // q) % 4 == 1 else 0)
            if c and vf(c, p) < 0: bad[s].append(n)
    print(f"C1/C2 p={p}: + sign non-integral at {bad[1][:5]} ({len(bad[1])} n); - sign first failures {bad[-1][:3]} (q = {q})")
    worst = None; cnt = 0
    for n in range(q, NMAX + 1, 4):
        if n % q or (n // q) % 4 != 1: continue
        k, kp, nprime = (n - 1) // 4, (n // q - 1) // 4, n // q
        U = u[k] / (p * u[kp]); cnt += 1
        assert vf(U, p) == 0, (p, n)
        slack = vf(U + 1, p) - 1 - v(nprime, p) + vf(u[kp], p) if U + 1 != 0 else 99
        # (*) <=> v(u_k + p u_k') >= v(n) <=> 1 + v(u_k') + v(U+1) >= 2 + v(n')
        worst = slack if worst is None else min(worst, slack)
    print(f"C4 p={p}: {cnt} values n = q n', v_p(U) = 0 for all; min slack v(U+1) - 1 - v(n') + v(u_k') = {worst}")

random.seed(7); fails = 0; trials = 0
for p in (3, 7):
    q = p * p
    for t in range(150):
        D = 200; extreme = t % 3 == 0
        g = {m: Fr(random.randint(1, 10 ** 6) * (1 if random.random() < .5 else -1), 1) * Fr(1, p ** lam(m, q)) *
             (1 if extreme else p ** random.randint(0, 2)) for m in range(1, D + 1)}
        g = {m: x / (p ** v(x.numerator, p)) * p ** max(v(x.numerator, p) - 0, 0) for m, x in g.items()}
        for e in (1, 2):
            Q = q ** e
            if Q > D: continue
            # E^Q truncated at degree D by repeated squaring-ish multiplication
            def mul(A, B):
                C = {}
                for i, x in A.items():
                    for j, y in B.items():
                        if i + j <= D: C[i + j] = C.get(i + j, 0) + x * y
                return C
            P, base, k = {0: Fr(1)}, dict(g), Q
            while k:
                if k & 1: P = mul(P, base)
                base = mul(base, base); k >>= 1
            trials += 1
            if any(x and vf(x, p) < e - lam(n, q) for n, x in P.items()): fails += 1
print(f"C3: Lemma 2 failures {fails} of {trials} (series, e) trials")
