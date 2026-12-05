"""Illustration (not an experiment): Theorem J's exponent for one top row, from the explainer's formulas
(III.83)-(III.84), (III.98). Shows what the linked-site cap (number of minors) does to the gain."""
from fractions import Fraction as F
l = 3; g = F(l, l * l - 1); rho = F(1, l * l - 1)
def top(A, w):  # sum_{h odd} (A/l^h - w)_+
    s, h = F(0), 1
    while l ** h <= A: s += max(F(A, l ** h) - w, 0); h += 2
    return s
A = 3 ** 8
print(f"l={l}, top row length A={A}: full gain gamma*A = {float(g * A):.1f}")
for w in (0, 1, 10, 100, 1000, A // 3, A):
    print(f"  linked-site cap w={w:5d}: top(s) = {float(top(A, w)):8.1f}  ({float(top(A, w) / (g * A)):.3f} of full)")
def Fd2(D0, D1):  # (III.98), d = 2
    if D1 * F(1, l) <= D0 <= l * D1: return rho * (D0 + D1)
    if l * D1 <= D0: return g * D0 - (1 - g) * D1
    return g * D1 - (1 - g) * D0
for D in ((1000, 1000), (3000, 1000), (1000, 0)):
    print(f"  ordinary rows D={D}: F(D) = {float(Fd2(*map(F, D))):.1f} = {float(Fd2(*map(F, D)) / sum(D)):.4f} per box "
          f"(rho = {float(rho):.4f}, gamma = {float(g):.4f})")
print("one variable with exceptional terms (III.92): rate rho =", rho, "instead of gamma =", g)
