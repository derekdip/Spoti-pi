import json, sys
import numpy as np, sympy as sp
from math import factorial
def sl_np(p, N):
    a = np.zeros(N + 1, dtype=np.int64); a[1] = 1
    sq = np.zeros(N + 1, dtype=np.int64)  # sl^2 coefficients
    for n in range(2, N + 1):
        # sl^2 coefficient at n-2 (needs a up to n-2)
        m = n - 2
        sq[m] = int(np.dot(a[0:m + 1], a[m::-1]) % p)
        c = int(np.dot(sq[0:m + 1], a[m::-1]) % p)
        if n % p == 0 or (n - 1) % p == 0: return a[:n]
        a[n] = (-2 * c * pow(n * (n - 1) % p, -1, p)) % p
    return a
def recip(p, a):
    g = a[1:]; L = len(g); b = np.zeros(L, dtype=np.int64); b[0] = 1
    for m in range(1, L):
        b[m] = (-int(np.dot(g[1:m + 1], b[m - 1::-1]))) % p
    return b   # 1/sl = sum b[m] z^(m-1)
def main(PMIN, PMAX):
  out = {}
  for p in sp.primerange(PMIN, PMAX):
      p = int(p)
      if p % 4 != 1: continue
      a = sl_np(p, p - 2); b = recip(p, a)
      Dk = [m for m in range(1, len(b)) if (m - 1) % 4 == 3 and b[m] == 0]   # classes k = degree+1
      out[p] = dict(D=Dk, slzero=[n for n in range(1, len(a)) if n % 4 == 1 and a[n] == 0], Dlen=len(b))
  json.dump(out, open(f"twc6_D_{PMIN}_{PMAX}.json", "w"))

if __name__ == "__main__": main(int(sys.argv[1]), int(sys.argv[2]))