"""Step 6 checks (conventions of TWC: primary = 1 mod 2+2i; chi_3(alpha) = i^{ind_g alpha}, g^{(p-1)/4} = r = i mod lam).
 (i)   Ireland-Rosen: #E_D(F_q) = q + 1 - 2 Re(conj[(D/pi)_4] * pi)   for primary pi | q, pi not | 2D
 (ii)  quartic reciprocity (lam/pi)_4 = (pi/lam)_4 (-1)^{((p-1)/4)((q-1)/4)}; supplement (-1/pi)_4 = (-1)^{(q-1)/4}
 (iii) identity of characters: conj[(D/pi)_4] = chi_j(pi) for D = s lam^k, s = (-1)^{(p-1)/4}, (j,k)=(9,1),(3,3)."""
import random, sympy as sp
from twc7_lfun import primary
from twc16_selmer import gm, gpow
def r_of(pi, q): return (-pi[0] * pow(pi[1], -1, q)) % q          # i mod pi
def qsym(x, pi, q):
    """(x/pi)_4 as exponent e with x^{(q-1)/4} = i^e mod pi"""
    r = r_of(pi, q); v = pow((x[0] + x[1] * r) % q, (q - 1) // 4, q)
    return next(e for e in range(4) if pow(r, e, q) == v)
def count(D, pi, q):
    r = r_of(pi, q); d = (D[0] + D[1] * r) % q; n = 1
    for x in range(q):
        v = (x ** 3 - d * x) % q; n += 1 if v == 0 else (2 if pow(v, (q - 1) // 2, q) == 1 else 0)
    return n
I = [1, 1j, -1, -1j]
rng = random.Random(0); qs = [int(q) for q in sp.primerange(5, 400) if q % 4 == 1]
bad1 = 0; n1 = 0
for _ in range(300):
    D = (rng.randint(-30, 30), rng.randint(-30, 30)); q = rng.choice(qs); pi = primary(q)
    if D == (0, 0) or (D[0] + D[1] * r_of(pi, q)) % q == 0: continue
    a = q + 1 - count(D, pi, q); z = complex(*pi) * I[(-qsym(D, pi, q)) % 4]; n1 += 1; bad1 += round(2 * z.real) != a
print("(i) Ireland-Rosen formula: mismatches", bad1, "of", n1)
ps = [int(p) for p in sp.primerange(13, 3000) if p % 12 == 1]; bad2 = bad3 = bad4 = n2 = n4 = 0
for p in ps:
    lam = primary(p); s = 1 if (p - 1) // 4 % 2 == 0 else -1
    for q in qs[:25]:
        if q == p: continue
        pi = primary(q); n2 += 1
        lhs = qsym(lam, pi, q); rhs = (qsym(pi, lam, p) + 2 * (((p - 1) // 4) * ((q - 1) // 4) % 2)) % 4
        bad2 += lhs != rhs; bad3 += qsym((-1, 0), pi, q) != (2 * ((q - 1) // 4 % 2)) % 4
        for j, k in ((9, 1), (3, 3)):
            D = gm((s, 0), gpow(lam, k)); chi3 = qsym(pi, lam, p)          # chi_3(pi) = i^{ind pi} = (pi/lam)_4
            chij = chi3 if j == 3 else (-chi3) % 4
            n4 += 1; bad4 += (-qsym(D, pi, q)) % 4 != chij
print("(ii) quartic reciprocity mismatches", bad2, "of", n2, "| supplement (-1/pi)_4 mismatches", bad3)
print("(iii) conj[(s lam^k/pi)_4] == chi_j(pi): mismatches", bad4, "of", n4)
