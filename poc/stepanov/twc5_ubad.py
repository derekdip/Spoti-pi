"""U sporadic classes mod p for all split p < PMAX via the b_k recursion mod p."""
import sys, json
import sympy as sp
PMAX = int(sys.argv[1])
out = {}
for p in sp.primerange(13, PMAX):
    p = int(p)
    if p % 4 != 1: continue
    inv = lambda x: pow(x % p, -1, p)
    b = [0, inv(5), 0]
    for k in range(3, (p - 3) // 2):
        s = sum(b[j] * b[k - 1 - j] for j in range(1, k - 1)) % p
        b.append(3 * s * inv((2 * k + 3) * (k - 2)) % p)
    # U_n = n! b_{n/2}; n = 2k <= p-5; class kk = n + 2
    bad = [2 * k + 2 for k in range(1, len(b)) if 2 * k % 4 == 2 and b[k] == 0]
    out[p] = bad
json.dump(out, open(f"twc5_ubad_{PMAX}.json", "w"))
