"""Checks for the by-hand derivations in docs/twc4-hand.md (each claim was derived first, then checked here)."""
import contextlib, io
from fractions import Fraction as Fr
from math import comb
import sympy as sp
with contextlib.redirect_stdout(io.StringIO()):
    from twc_pilot import untwisted
U = untwisted(1000)
md = lambda x, p: x.numerator * pow(x.denominator, -1, p) % p
split = [int(p) for p in sp.primerange(5, 1000) if p % 4 == 1]
h1 = h2 = h3 = 0
for p in split:
    m = (p - 1) // 2
    c = (-1) ** (m // 2) * comb(m, m // 2) % p
    a = next(a for a in range(-p, p) if a % 4 == 1 and any(a * a + b * b == p for b in range(1, p)))
    h1 += c == ((-1) ** ((p - 1) // 4) * 2 * a) % p                       # H1: Gauss form of the Hasse invariant
    h2 += md(p * U[p - 3], p) == (-c) % p                                   # H2: Hurwitz-type denominator
    F = lambda k: (8 * (49 - pow(7, k, p)) - 48 * (9 - pow(3, k, p))) % p
    qr = lambda x: pow(x, (p - 1) // 2, p) == 1
    if qr(3) and qr(7): h3 += F((p - 1) // 2 + 2) == 0                       # H3: auxiliary zero
print(f"H1 Hasse = (-1)^((p-1)/4) 2a: {h1}/{len(split)}")
print(f"H2 p*U_(p-3) = -c_p mod p: {h2}/{len(split)}")
print(f"H3 F_((p-1)/2+2) = 0 when 3,7 both squares: {h3}/{sum(1 for p in split if pow(3,(p-1)//2,p)==1 and pow(7,(p-1)//2,p)==1)}")
print("H3 primes with k=(p-1)/2+2 = 0 mod 4 (visible in V2-type data):",
      [p for p in split if p % 24 == 13 and p % 7 in (1, 2, 4)][:6])
p = 61; b = {1: Fr(1, 5), 2: Fr(0)}
for k in range(3, 18): b[k] = Fr(3, (2 * k + 3) * (k - 2)) * sum(b[j] * b[k - 1 - j] for j in range(1, k - 1))
print("U at 61, b_k mod 61 (k odd):", [(k, md(b[k], 61)) for k in range(1, 18, 2)])
