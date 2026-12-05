import numpy as np
from twc6_scan import sl_np, recip
from twc5_lib import bvec, fact
def series(p):
    a = [int(x) for x in sl_np(p, p - 2)]; N = len(a)
    b = [int(x) for x in recip(p, np.array(a, dtype=np.int64))]
    inv_sl = {m - 1: b[m] for m in range(len(b))}            # degree -> coeff
    sl = {d: a[d] for d in range(N)}
    sq = {m: int(sum(a[i] * a[m - i] for i in range(m + 1)) % p) for m in range(N)}
    c = bvec(p); wp = {n: c[n] for n in c}
    return dict(sl=sl, inv_sl=inv_sl, sl2=sq, wp=wp)
def search(p, S):
    hits = []
    F = {k: {d: v for d, v in s.items() if v and d >= 1} for k, s in S.items()}
    for fn, f in F.items():
        for gn, g in F.items():
            for C in range(2, 2 * p):
                ds = [d for d in f if (C - d) in g and d < C - d + (0 if fn == gn else 10**9) and d >= 1 and C - d >= 1]
                if len(ds) < 6: continue
                for e1 in (-1, 0, 1):
                    for e2 in (-1, 0, 1):
                        vals = set()
                        for d in ds:
                            v = f[d] * pow(fact(d, p), e1 % (p - 1) if e1 >= 0 else p - 2, p) % p
                            w = g[C - d] * pow(fact(C - d, p), e2 % (p - 1) if e2 >= 0 else p - 2, p) % p
                            vals.add(v * pow(w, -1, p) % p)
                            if len(vals) > 2: break
                        if len(vals) <= 2: hits.append((fn, gn, C, e1, e2, len(ds), sorted(vals)))
    return hits
if __name__ == "__main__":
    for p in (109, 397):
        S = series(p)
        h = search(p, S)
        print(p, len(h), h[:12])
