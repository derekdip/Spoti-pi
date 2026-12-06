"""Standalone check of the p = 109 point on the {7,11} abelian surface (via E_D over L3).
Rebuilds L3 (cubic ray class field of Q(i) mod lambda = 3-10i), D = quartic twist with character psi*chi_3,
and checks: point on curve, infinite order, and P - sigma(P) of infinite order (so it is not from Q(i))."""
from twc14_b711 import pari, field
from twc14_quartic import find_D
from twc14_b711d import nonK
p = 109; N, iN = field(p); pol = N[0]
D = find_D(p)[3][0]; Dn = pari.Mod(pari(f"{D[0]}") + pari(f"{D[1]}") * pari.lift(iN), pol)
x = pari("-y^5 - 67/2*y^4 - 48*y^3 - 445/2*y^2 - 205*y - 52")
y = pari("-1893/4*y^5 - 81/4*y^4 - 10997/4*y^3 + 7301/4*y^2 + 4453*y + 2877/2")
E = pari.ellinit([0, 0, 0, -pari.lift(Dn), 0], N); P = [x, y]
print("L3 polynomial:", pol, "| i =", pari.lift(iN))
print("D =", D, "(= -lambda^3)")
print("on curve:", bool(pari.ellisoncurve(E, P)))
print("order (0 = infinite):", pari.ellorder(E, P))
print("not from Q(i):", nonK(N, E, P, iN))
