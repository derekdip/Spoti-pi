"""Worst contraction ratio and K/W over a grid of cusped tori, all cells to depth 6 (the worst cell was always the root)."""
import mpmath as mp
exec(open('audit.py').read().split('def run')[0].replace('mp.mp.dps = 400', 'mp.mp.dps = 300'))
worst_c = (0, None); worst_kw = (0, None); n = 0
for X in [2.0001, 2.001, 2.01, 2.05, 2.2, 2.5, 3, 3.5, 4, 6, 10, 30]:
    for Y in [2.0001, 2.01, 2.2, 2.5, 3, 3.5, 4, 6, 10, 30, 100]:
        X_, Y_ = mp.mpf(X), mp.mpf(Y)
        disc = X_**2 * Y_**2 - 4*(X_**2 + Y_**2)
        if disc < 0: continue
        for Z in ((X_*Y_ + mp.sqrt(disc))/2, (X_*Y_ - mp.sqrt(disc))/2):
            if Z <= 2: continue
            # the slice (0, 1) between e1 and e0+e1; the opposite vertex e0 must be the smaller root for a rising tree
            for (Tu, Tv, To) in ((Y_, Z, X_), (X_, Z, Y_)):
                if To > Tu * Tv - To: continue
                lev = [((0, 1), (1, 1), Tu, Tv, To)]
                for d in range(6):
                    nxt = []
                    for (u, v, a, b, o) in lev:
                        if a*b > mp.mpf(10)**100: continue
                        w = (u[0]+v[0], u[1]+v[1]); c = a*b - o
                        k = K(u, v, a, b, o, c)
                        W = (u[1]+v[1]) * Phi(a**-2, b**-2)
                        Wc = (u[1]+w[1]) * Phi(a**-2, c**-2) + (w[1]+v[1]) * Phi(c**-2, b**-2)
                        n += 1
                        if Wc/W > worst_c[0]: worst_c = (Wc/W, (X, Y, mp.nstr(Z, 6), u, v))
                        if k/W > worst_kw[0]: worst_kw = (k/W, (X, Y, mp.nstr(Z, 6), u, v))
                        nxt += [(u, w, a, c, b), (w, v, c, b, a)]
                    lev = nxt
print("cells checked:", n)
print("max W_children/W_parent = %s at %s" % (mp.nstr(worst_c[0], 6), worst_c[1]))
print("max K/W = %s at %s" % (mp.nstr(worst_kw[0], 6), worst_kw[1]))
