"""B4-1 extension (post-hoc, not in the predictions): push the one-variable test further and add l = 19."""
from fractions import Fraction as Fr
from b4 import mu_series, test1, test3, gpow
negI, m1mi, ONE = (Fr(0), Fr(-1)), (Fr(-1), Fr(-1)), (Fr(1), Fr(0))
h = mu_series(404)
for l, c, N in ((3, negI, 400), (7, m1mi, 400), (11, negI, 400), (19, negI, 400), (3, ONE, 400)):
    q = l * l; cq = gpow(c, (q - 1) // 4)
    bad, n = test1(l, c, N, 1, h)
    print(f"l={l} c={c[0]}+{c[1]}i (c^((q-1)/4) = {cq[0]}+{cq[1]}i): {n} terms up to N={N}; first non-integral: {bad}")
bad, n = test3(3, negI, 28, 1); print("three-variable Delta1, l=3, c=-i, total degree 28:", n, "coefficients; first non-integral:", bad)
