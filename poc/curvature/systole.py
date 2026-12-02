"""Worst constants as a function of the systole: for each torus, max over cells to depth 6 of the contraction
ratio and of K/W, grouped by the smallest trace."""
import mpmath as mp
exec(open('audit.py').read().split('def run')[0].replace('mp.mp.dps = 400', 'mp.mp.dps = 300'))
rows = []
for X in [2.0001, 2.001, 2.01, 2.05, 2.1, 2.2, 2.5, 3]:
    best = None
    for Y in [3, 4, 6, 10, 30, 100, 1000]:
        X_, Y_ = mp.mpf(X), mp.mpf(Y); disc = X_**2*Y_**2 - 4*(X_**2 + Y_**2)
        if disc < 0: continue
        Z = (X_*Y_ + mp.sqrt(disc))/2; wc = kw = 0
        for (Tu, Tv, To) in ((Y_, Z, X_), (X_, Z, Y_)):
            lev = [((0, 1), (1, 1), Tu, Tv, To)]
            for d in range(6):
                nxt = []
                for (u, v, a, b, o) in lev:
                    if a*b > mp.mpf(10)**100: continue
                    w = (u[0]+v[0], u[1]+v[1]); c = a*b - o
                    W = (u[1]+v[1]) * Phi(a**-2, b**-2)
                    Wc = (u[1]+w[1]) * Phi(a**-2, c**-2) + (w[1]+v[1]) * Phi(c**-2, b**-2)
                    wc = max(wc, Wc/W); kw = max(kw, K(u, v, a, b, o, c)/W)
                    nxt += [(u, w, a, c, b), (w, v, c, b, a)]
                lev = nxt
        rows.append((X, Y, wc, kw))
print("systole trace X | other trace Y | max W_children/W_parent | max K/W   (all cells to depth 6, both orientations)")
for X, Y, wc, kw in rows:
    flag = "  <-- breaks 1/2" if wc > 0.5 else ""
    print("%9.4f | %6g | %8.4f | %8.3f%s%s" % (X, Y, wc, kw, flag, "  <-- breaks 9" if kw > 9 else ""))
