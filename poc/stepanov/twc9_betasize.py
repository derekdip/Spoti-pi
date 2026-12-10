"""Double precision, large p: Y = |S_j||S_j'| / p^{b/4}  should be 2^k * (odd integer c); c measures beta (c=1: unit)."""
import sys, math, json
import mpmath as mp, sympy as sp
import twc9_egs; mp.mp.dps = 20
twc9_egs.VP = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi))
from twc9_egs import sums
def odd_part(Y):
    best = None
    for k2 in range(-20, 240):
        k = k2 / 2
        c = Y / 2 ** k
        if c < 0.5: break
        r = round(c)
        if r % 2 == 1:
            err = abs(c - r) / c
            if best is None or err < best[2]: best = (k, r, err)
    return best
if __name__ != "__main__": pass
lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if __name__ == "__main__" else (0, 0); out = []
twc9_egs.FUNC = sys.argv[3] if len(sys.argv) > 3 else "sl"
ONLY = int(sys.argv[4]) if len(sys.argv) > 4 else None
for p in sp.primerange(lo, hi):
    p = int(p)
    if p % 12 != 1 or p % 16 not in (5, 13) or (ONLY and p % 16 != ONLY): continue
    S = sums(p)
    pair = (7, 11) if (p % 16 == 5) == (twc9_egs.FUNC == 'sl') else (1, 5)
    b = 3 if pair == (7, 11) else 1
    P = float(abs(S[pair[0]]) * abs(S[pair[1]]))
    if P < 1e-6: print(p, p % 16, "ZERO", flush=True); out.append((p, 0, 0)); continue
    k, c, err = odd_part(P / p ** (b / 4))
    if err > 1e-10:
        alts = [(odd_part(P / p ** (bb / 4)), bb) for bb in range(0, 8)]
        (k, c, err), b = min(alts, key=lambda t: (t[0][2] > 1e-10, t[0][1]))
    print(p, p % 16, "pair", pair, "b=%d" % b, "c =", c, "2^%s" % k, "fit err %.1e" % err, flush=True); out.append((p, c, err))
json.dump(out, open(f"twc9_betasize_{twc9_egs.FUNC.replace(chr(47),chr(95))}_{lo}_{hi}.json", "w"))
