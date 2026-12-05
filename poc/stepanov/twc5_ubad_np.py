"""Same as twc5_ubad.py (U sporadic classes mod p via the b_k recursion), numpy convolution, range [PMIN, PMAX)."""
import sys, json
import numpy as np, sympy as sp
PMIN, PMAX = int(sys.argv[1]), int(sys.argv[2])
out = {}
for p in sp.primerange(PMIN, PMAX):
    p = int(p)
    if p % 4 != 1: continue
    K = (p - 3) // 2
    b = np.zeros(K + 1, dtype=np.int64); b[1] = pow(5, -1, p)
    for k in range(3, K):
        s = int(np.dot(b[1:k - 1], b[k - 2:0:-1]) % p)
        b[k] = 3 * s * pow((2 * k + 3) * (k - 2) % p, -1, p) % p
    out[p] = [2 * k + 2 for k in range(1, K) if (2 * k) % 4 == 2 and b[k] == 0]
json.dump(out, open(f"twc5_ubad_{PMIN}_{PMAX}.json", "w"))
