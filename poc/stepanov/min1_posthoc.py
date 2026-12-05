"""MIN-1 post-hoc (not in the prereg): (i) are exp(+beta) and exp(-beta) coefficients related by a sign?
(ii) the product-vanishing lemma of Rubinstein 6.4, checked symbolically: in a product of C minors
det(X_i + s b, Y_i + t b) (same direction b), the coefficient of s^j t^k vanishes unless j + k <= C."""
from fractions import Fraction as Fr
import sympy as sp
from min1 import beta, expser
B = beta((Fr(0), Fr(-1))); Ep, Em = expser(B, 1), expser(B, -1)
rel = {}
for k in Ep:
    if k[0] and k[1]:
        x, y = Ep[k], Em.get(k)
        rel[k] = "+" if x == y else "-" if y == (-x[0], -x[1]) else "other"
print("(i) exp(-beta) vs exp(+beta), per coefficient:", {r: sum(1 for v in rel.values() if v == r) for r in ("+", "-", "other")})
print("    sign = (-1)^b ?", all(rel[k] == ("+" if k[1] % 2 == 0 else "-") for k in rel))
s, t = sp.symbols("s t")
for C in range(1, 5):
    P = 1
    for i in range(C):
        X = sp.symbols(f"x{i}_1:3"); Y = sp.symbols(f"y{i}_1:3"); b = sp.symbols("b1:3")
        P *= sp.Matrix([[X[0] + s * b[0], Y[0] + t * b[0]], [X[1] + s * b[1], Y[1] + t * b[1]]]).det()
    terms = sp.Poly(sp.expand(P), s, t).monoms()
    print(f"(ii) C={C}: max total degree in (s, t) = {max(j + k for j, k in terms)}; max s-degree {max(j for j, _ in terms)}")
