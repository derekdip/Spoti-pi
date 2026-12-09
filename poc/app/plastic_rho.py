"""Exact 2-D figure of merit rho(a,n) = min over nonzero (h0,h1), h0 + h1 a = 0 mod n, of max(1,|h0|) max(1,|h1|),
via convergents of a/n (relative minima of a 2-D lattice), plus the CF(theta) prediction formula."""
from fractions import Fraction
import math
def convergents(a, n):
    p0, q0, p1, q1 = 0, 1, 1, 0; x, y = a, n; out = []
    while y:
        t = x // y; p0, q0, p1, q1 = p1, q1, t * p1 + p0, t * q1 + q0; out.append((p1, q1)); x, y = y, x - t * y
    return out
def rho2(a, n):
    a %= n; best = n                                  # h = (n, 0)
    for p, q in convergents(a, n):
        if q == 0 or q > n: continue
        h0 = q * a - p * n                            # h1 = q, h0 = -(q a - p n) up to sign
        best = min(best, q * max(1, abs(h0)))
    return best
def rho2_brute(a, n):
    best = n
    for h1 in range(1, n):
        h0 = (-h1 * a) % n; h0 = min(h0, n - h0); best = min(best, h1 * max(1, h0))
    return best
def predict_from_cf(x_cf_pq, n):
    """x real in (0,1) given by its convergents [(p_k,q_k)] and float x; rho/n ~ min_k q_k*max(1, n*||q_k x||)/n."""
    x, conv = x_cf_pq; best = n
    for p, q in conv:
        if q > n: break
        best = min(best, q * max(1, round(n * abs(q * x - p))))
    return best
if __name__ == "__main__":
    import random; rng = random.Random(0); bad = 0
    for _ in range(3000):
        n = rng.randint(2, 3000); a = rng.randint(1, n - 1)
        bad += rho2(a, n) != rho2_brute(a, n)
    print("rho2 vs brute force mismatches in 3000 random (a,n):", bad)
