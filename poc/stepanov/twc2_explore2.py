"""Exploration (post-hoc): ratio T_q,n / U_n mod p over one period, to look for a structural congruence."""
import io, contextlib
from fractions import Fraction as Fr
with contextlib.redirect_stdout(io.StringIO()):
    import twc1
    from twc_pilot import untwisted
    P = twc1.Ppolys(twc1.NMAX)
    O = {"U": untwisted(twc1.NMAX), **{f"T{q}": twc1.twisted(q, P) for q in (3, 7, 11)}}
def md(x, p):
    x = Fr(x); return None if x.denominator % p == 0 else x.numerator * pow(x.denominator, -1, p) % p
def dlog(a, p, g):
    x = 1
    for k in range(p - 1):
        if x == a: return k
        x = x * g % p
from sympy import primitive_root
for p in (109, 61, 197, 53):
    g = primitive_root(p)
    for q in (3, 7, 11):
        row = []
        for n in range(2, min(twc1.NMAX, 2 + p - 1), 4):
            u, t = md(O["U"][n], p), md(O[f"T{q}"][n], p)
            if u in (None, 0) or t == 0: row.append((n, "u0" if u == 0 else "t0" if t == 0 else "?")); continue
            row.append((n, dlog(t * pow(u, -1, p) % p, p, g)))
        # test: is dlog(T/U) affine in n mod (p-1)?
        pts = [(n, d) for n, d in row if isinstance(d, int)]
        diffs = {((d2 - d1) * pow((n2 - n1) // 4, -1, (p - 1) // 4) if False else (d2 - d1)) % (p - 1) for (n1, d1), (n2, d2) in zip(pts, pts[1:]) if n2 - n1 == 4}
        print(f"p={p} q={q}: dlog(T/U) step differences over n->n+4: {sorted(diffs)[:6]} ({len(diffs)} distinct); zeros: {[x for x in row if not isinstance(x[1], int)]}")
