"""TWC-12: recover gamma = x + y sqrt3 with |N gamma| = c from the ratio |S7|/|S11| (= |gamma/gamma'| * eps^n)."""
import sys, json, math
import numpy as np, sympy as sp
from twc11_cdist import S_pair, odd_part
EPS = 2 + math.sqrt(3); LE = math.log(EPS)
def reps(c):
    """x + y sqrt3 with |x^2-3y^2| = c, reduced mod units: 1 <= |g/g'| < eps^2 representatives."""
    out = []
    for y in range(0, int(math.sqrt(c)) + 3):
        for s in (1, -1):
            x2 = 3 * y * y + s * c
            if x2 < 0: continue
            x = math.isqrt(x2)
            if x * x == x2: out.append((x, y)); out.append((x, -y))
    return sorted(set(out))
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); rows = []
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1 or p % 16 != 5: continue
        S7, S11 = S_pair(p); P = abs(S7) * abs(S11)
        if P < 1e-3 * p ** 0.75: rows.append((p, 0)); continue
        k, c, err = odd_part(P / p ** 0.75)
        t = math.log(abs(S7) / abs(S11)) / LE                     # in units of log eps
        best = None
        for x, y in reps(c):
            g, gp = abs(x + y * math.sqrt(3)), abs(x - y * math.sqrt(3))
            if gp == 0: continue
            r = math.log(g / gp) / LE; dev = abs((t - r) - round(t - r))
            if best is None or dev < best[0]: best = (dev, x, y, round(t - r))
        rows.append((p, c, k, t, best)); print(p, "c", c, "k", k, "log_eps(|S7/S11|) = %.6f" % t, "best gamma", best[1:], "dev %.1e" % best[0], flush=True)
    json.dump(rows, open(f"twc12_gamma_{lo}_{hi}.json", "w"))
