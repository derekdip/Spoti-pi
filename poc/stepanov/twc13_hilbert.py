"""TWC-13: Tunnell-type screen over F = Q(sqrt3) (preregistered in docs/twc13-prereg.md).
Elements of O_F = Z[sqrt3] are integer pairs (A,B) = A + B*sqrt3.
r_Q(mu) = #{x in O_F^3 : a1 x1^2 + a2 x2^2 + a3 x3^2 = mu} for totally positive a_i, mu."""
import math, itertools, sys
import numpy as np
from scipy import fft as sfft
S3 = math.sqrt(3.0); EPS = (2, 1)
def mul(x, y): return (x[0]*y[0] + 3*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def emb(x): return (x[0] + x[1]*S3, x[0] - x[1]*S3)
s = (3, -1)
COEF = [mul((n, 0), u) for n in (1, 2, 3, 4, 6) for u in ((1, 0), EPS)] + \
       [mul(mul((n, 0), s), u) for n in (1, 2) for u in ((1, 0), EPS)]
MULT = {"1": (1, 0), "2": (2, 0), "3": (3, 0), "4": (4, 0), "s": s}
FORMS = list(itertools.combinations_with_replacement(range(len(COEF)), 3))

def nu_of(p):
    """totally positive generator of a prime above p with 1 <= nu/nu' < eps."""
    e = 2 + S3
    for B in range(1, int(math.isqrt(p // 3)) + 2):
        A2 = p + 3*B*B; A = math.isqrt(A2)
        if A*A == A2:
            x = (A, B)                         # norm p, totally positive (A > B*sqrt3)
            # move into ratio window [1, eps) using x -> eps^k x and conjugation
            for _ in range(200):
                n1, n2 = emb(x); r = n1 / n2
                if 1 <= r < e: return x
                if r < 1 / e: x = mul(x, EPS)          # ratio *= eps^2
                elif r >= e * e: x = mul(x, (2, -1))   # ratio /= eps^2
                elif r < 1: x = (x[0], -x[1])          # 1/eps <= r < 1 -> conj has ratio in (1, eps]
                else: x = mul((x[0], -x[1]), EPS)      # eps <= r < eps^2 -> eps*conj has ratio eps^2/r in (1, eps]
    raise ValueError(p)

def theta_grid(a, E1, E2, Amax, Bmin, Bmax):
    """counts of a*x^2 (x in O_F) inside box emb <= (E1,E2), as array [A, B-Bmin]."""
    a1, a2 = emb(a); X1, X2 = math.sqrt(E1 / a1), math.sqrt(E2 / a2)
    g = np.zeros((Amax + 1, Bmax - Bmin + 1), dtype=np.float64)
    U = int((X1 + X2) / 2) + 1; V = int((X1 + X2) / (2 * S3)) + 1
    for u in range(-U, U + 1):
        for v in range(-V, V + 1):
            if abs(u + v*S3) > X1 + 1e-9 or abs(u - v*S3) > X2 + 1e-9: continue
            y = mul(a, mul((u, v), (u, v))); e1, e2 = emb(y)
            if e1 <= E1 + 1e-9 and e2 <= E2 + 1e-9 and y[0] <= Amax and Bmin <= y[1] <= Bmax:
                g[y[0], y[1] - Bmin] += 1
    return g

def features(primes, mkey):
    m = MULT[mkey]; m1, m2 = emb(m); pmax = max(primes)
    E1, E2 = m1 * math.sqrt(pmax * (2 + S3)) + 1, m2 * math.sqrt(pmax) + 1
    Amax = int((E1 + E2) / 2) + 1; Bmin, Bmax = -int(E2 / (2*S3)) - 1, int(E1 / (2*S3)) + 1
    W = Bmax - Bmin + 1; shape = (3*Amax + 1, 3*(W - 1) + 1)
    FT = [sfft.rfft2(theta_grid(a, E1, E2, Amax, Bmin, Bmax), shape, workers=4) for a in COEF]
    tg = [mul(m, nu_of(p)) for p in primes]
    ia = np.array([t[0] for t in tg]); ib = np.array([t[1] - 3*Bmin for t in tg])
    out = np.zeros((len(FORMS), len(primes)), dtype=np.int64)
    for k, (i, j, l) in enumerate(FORMS):
        r = sfft.irfft2(FT[i] * FT[j] * FT[l], shape, workers=4)
        out[k] = np.rint(r[ia, ib]).astype(np.int64)
    return out

def brute(a3, mu):
    """direct count for testing."""
    m1, m2 = emb(mu); cnt = 0; pts = []
    X = math.sqrt(max(m1, m2) / min(min(emb(a)) for a in a3)) + 1
    R = range(-int(X) - 2, int(X) + 3)
    cand = [(u, v) for u in R for v in R if abs(u + v*S3) <= X and abs(u - v*S3) <= X]
    vals = [{}, {}, {}]
    for t in range(3):
        for x in cand:
            y = mul(a3[t], mul(x, x)); vals[t][y] = vals[t].get(y, 0) + 1
    for y1, c1 in vals[0].items():
        for y2, c2 in vals[1].items():
            rest = (mu[0] - y1[0] - y2[0], mu[1] - y1[1] - y2[1])
            cnt += c1 * c2 * vals[2].get(rest, 0)
    return cnt

if __name__ == "__main__" and sys.argv[1:] == ["test"]:
    import random
    primes = [p for p in range(13, 3000) if p % 12 == 1 and all(p % q for q in range(2, int(p**.5) + 1))]
    for p in primes[:5]: print(p, nu_of(p), [round(z, 2) for z in emb(nu_of(p))])
    for mk in ("1", "s"):
        F = features(primes, mk); random.seed(1)
        for _ in range(6):
            k = random.randrange(len(FORMS)); q = random.randrange(len(primes))
            a3 = [COEF[i] for i in FORMS[k]]; mu = mul(MULT[mk], nu_of(primes[q]))
            print(mk, a3, primes[q], F[k, q], brute(a3, mu))
