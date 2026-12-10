"""Exploratory: (1) check tr(XABY) - tr(XBAY) = tr(C YX), C = AB - BA; (2) in the crossing case, is C^2 = -det(C) I with
det C > 0 (an 'infinitesimal rotation'), and does the sign of tr(C N) for N = remaining cyclic word track a balance statistic?
Statistic tried: for the swap at the boundary between the A and B, sigma = (number of B in the first half of N) - (in the second half)."""
import numpy as np, math, random
rng = np.random.default_rng(4); prng = random.Random(4)
from swap_landscape import pair, tr
def mat(A, B, w):
    M = np.eye(2)
    for c in w: M = M @ (B if c else A)
    return M
worst = 0; agree = tot = 0
for _ in range(3000):
    mu = rng.uniform(-5, 3.9); x, y = rng.uniform(2.2, 5, 2); P = pair(x, y, mu)
    if P is None: continue
    A, B = P; C = A @ B - B @ A
    n = prng.randint(4, 14); w = [prng.randint(0, 1) for _ in range(n)]
    X, Y = w[:n // 2], w[n // 2:]
    lhs = tr(A, B, X + [0, 1] + Y) - tr(A, B, X + [1, 0] + Y); rhs = np.trace(C @ mat(A, B, Y + X))
    worst = max(worst, abs(lhs - rhs) / (1 + abs(lhs)))
    N = Y + X; h = len(N) // 2; sig = sum(N[:h]) - sum(N[len(N) - h:])
    if sig != 0: tot += 1; agree += (rhs > 0) == (sig < 0)
print("identity worst rel err", worst)
print("crossing case: sign tr(C N) matches -sign(sigma) in", agree, "/", tot)
