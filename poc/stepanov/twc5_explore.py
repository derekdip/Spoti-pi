import contextlib, io, sys
with contextlib.redirect_stdout(io.StringIO()):
    from twc_pilot import untwisted
    import twc1
from fractions import Fraction as Fr
twc1.NMAX = 220
P = twc1.Ppolys(220); U = untwisted(220)
with contextlib.redirect_stdout(io.StringIO()):
    T7 = twc1.twisted(7, P)
p = 109
md = lambda x: x.numerator * pow(x.denominator, -1, p) % p
for n in range(2, 110, 4):
    u, t = md(U[n]), md(T7[n])
    print(n, n + 2, "U", u, "T7", t, "ratio", (t * pow(u, -1, p)) % p if u else None)
