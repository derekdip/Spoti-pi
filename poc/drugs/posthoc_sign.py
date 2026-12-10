"""POST-HOC: sign of det(AB-BA) for (a) random positive 2x2 matrices, (b) exponentials of independent random Metzler matrices,
(c) which eigenvector configuration gives det<0."""
import numpy as np, math
from scipy.linalg import expm
rng = np.random.default_rng(1)
def dc(A, B): A = A / math.sqrt(abs(np.linalg.det(A))); B = B / math.sqrt(abs(np.linalg.det(B))); return np.linalg.det(A @ B - B @ A)
pos = [dc(rng.uniform(0, 1, (2, 2)), rng.uniform(0, 1, (2, 2))) for _ in range(20000)]
pos = [d for d in pos if np.isfinite(d)]
print("(a) random positive matrices (det A, det B of either sign allowed): share det(comm)<0 = %.1f%%" % (100 * np.mean(np.array(pos) < 0)))
pp = []
for _ in range(20000):
    A, B = rng.uniform(0, 1, (2, 2)), rng.uniform(0, 1, (2, 2))
    if np.linalg.det(A) > 0 and np.linalg.det(B) > 0: pp.append(dc(A, B))
print("    ... restricted to det A, det B > 0: share det(comm)<0 = %.1f%%" % (100 * np.mean(np.array(pp) < 0)))
me = []
for _ in range(20000):
    MA = rng.normal(0, 1, (2, 2)); MB = rng.normal(0, 1, (2, 2))
    MA[0, 1], MA[1, 0], MB[0, 1], MB[1, 0] = np.abs([MA[0, 1], MA[1, 0], MB[0, 1], MB[1, 0]])
    me.append(dc(expm(MA), expm(MB)))
print("(b) exponentials of independent Metzler generators: share det(comm)<0 = %.1f%%" % (100 * np.mean(np.array(me) < 0)))
# generator-level identity check: sign det(comm of exps) vs sign det(MA MB - MB MA)
agree = 0; n = 0
for _ in range(5000):
    MA = rng.normal(0, 1, (2, 2)); MB = rng.normal(0, 1, (2, 2)); t = rng.uniform(.05, 3)
    d1 = dc(expm(t * MA), expm(t * MB)); d2 = np.linalg.det(MA @ MB - MB @ MA)
    if abs(d1) > 1e-12 and abs(d2) > 1e-12: n += 1; agree += (d1 > 0) == (d2 > 0)
print("(c) sign det[e^{tA}, e^{tB}] == sign det[A, B] for general real generators: %d/%d" % (agree, n))
