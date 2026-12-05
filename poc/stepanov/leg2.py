"""LEG-2 (docs/leg2-prereg.md): v_p(A_n) vs sum_{h odd} floor(n/p^h) at inert primes."""
import json, sys, time
from collections import Counter
from lemniscate import lemniscate, v
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 801
PS = (3, 7, 11, 19, 23)
def F(n, p):
    s, h = 0, 1
    while p ** h <= n: s += n // p ** h; h += 2
    return s
def ndig(n, p):
    d = 0
    while n: n //= p; d += 1
    return d
if __name__ == "__main__":
    t = time.time(); A = lemniscate(NMAX); print(f"lemniscate({NMAX}) in {time.time() - t:.1f}s")
    R = {}
    for p in PS:
        R[p] = {n: v(A[n], p) - F(n, p) for n in range(1, NMAX + 1, 4)}
        neg = [n for n, r in R[p].items() if r < 0]; big = [n for n, r in R[p].items() if r > ndig(n, p)]
        print(f"p={p:2d}: residual counts {dict(sorted(Counter(R[p].values()).items()))}; D1 violations {neg[:5]}; "
              f"D3 violations {big[:5]}")
        print(f"       first residuals (n, r): {[(n, R[p][n]) for n in range(1, 120, 4) if R[p][n]][:14]}")
    json.dump({str(p): {str(n): r for n, r in R[p].items()} for p in PS}, open(__file__.replace("leg2.py", f"leg2_{NMAX}.json"), "w"))
