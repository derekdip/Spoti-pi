"""Stable-norm corners for one-holed / punctured / cone tori: numerical checks.

Pair with traces (a, b, c) = (tr A, tr B, tr AB), mu = a^2+b^2+c^2-abc = 2 - 2 cosh(delta/2)
(delta = boundary length; delta = 0 cusp; delta = i*theta cone of angle theta).
L(alpha) = (1/q) arccosh(tr C_{p/q} / 2) = half the stable norm on the line through the
classes of the two generators (Sorrentino-Veselov's psi; Fock's psi when (a,b,c) = (3,3,6)).

Checks:
 K1 corner (jump) at p/q = q log((z^2-mu)/(z^2-4)) = q log((cosh l + cosh(delta/2))/(cosh l - 1)),
    against difference quotients along Christoffel words;
 K2 one-sided derivatives (Hines form, valid for every mu):
    psi'(p/q+) = log[ ((t'' e^{l/2} - t')/(e^{l/2}-e^{-l/2}))^q e^{-l q''} ],
    psi'(p/q-) = -log[ ((t' - t'' e^{-l/2})/(e^{l/2}-e^{-l/2}))^q e^{l q''} ]... (see note) ;
    checked in the equivalent Perron-projector form;
 K3 Sorrentino-Veselov a-family (traces a^2+2, a^2+2, 4a^2+2; mu = 4 - 4a^6):
    psi_a'(1/2 +-) = +- log(1 + a^4/(4(a^2+1)));  a = 1 is Fock/Markov: +- log(9/8);
 K4 quadrant product identity (complete locking):
    prod_{p/q in (0,1)} ((z^2-mu)/(z^2-4))^q = rho_A^2 rho_B^2 sqrt(a^2-4) sqrt(b^2-4)
                                               / ((c rho_A - b)(c rho_B - a));
 K5 homology minimality (mu <= 0): among ALL cyclically reduced words in A^{+-1}, B^{+-1}
    with exponent sums (m, n) >= 0 and length <= NW, min |tr| is attained by C_{m,n}
    (for gcd > 1: by the power of the primitive Christoffel word).
Run: python3 -I corners_check.py
"""
import mpmath as mp, itertools, math
mp.mp.dps = 60
tr = lambda X: X[0, 0] + X[1, 1]
def rho(X): t = tr(X); return (t + mp.sqrt(t*t - 4))/2
def mats(a, b, c):
    s = (c + mp.sqrt(c*c - 4))/2
    return mp.matrix([[a, -1], [1, 0]]), mp.matrix([[0, s], [-1/s, b]])
def stern(P, Q, A, B):           # Christoffel-tree word of A-frequency P/Q, root (B, A)
    if (P, Q) == (0, 1): return B
    if (P, Q) == (1, 1): return A
    a, b, c, d = 0, 1, 1, 1; X, Y = B, A
    while True:
        if (a+c, b+d) == (P, Q): return X*Y
        if P*(b+d) < (a+c)*Q: c, d, Y = a+c, b+d, X*Y
        else: a, b, X = a+c, b+d, X*Y
def nbrs(P, Q):
    lo = hi = None
    for qq in range(1, Q+1):
        for pp in range(qq+1):
            if pp*Q - P*qq == -1 and (lo is None or pp*lo[1] > lo[0]*qq): lo = (pp, qq)
            if pp*Q - P*qq == 1 and (hi is None or pp*hi[1] < hi[0]*qq): hi = (pp, qq)
    return lo, hi
def setup(a, b, c):
    A, B = mats(mp.mpf(a), mp.mpf(b), mp.mpf(c))
    mu = tr(A)**2 + tr(B)**2 + tr(A*B)**2 - tr(A)*tr(B)*tr(A*B)
    L = lambda P, Q: mp.acosh(tr(stern(P, Q, A, B))/2)/Q
    def d(P, Q, side, k=120):
        lo, hi = nbrs(P, Q); nb = hi if side > 0 else lo
        n1 = (k*P + nb[0], k*Q + nb[1])
        return (L(*n1) - L(P, Q))/(mp.mpf(n1[0])/n1[1] - mp.mpf(P)/Q)
    return A, B, mu, L, d

print("K1/K2: corners and one-sided derivatives")
for (a, b, c) in [(3, 3, 6), (mp.mpf('3.2'), mp.mpf('3.2'), mp.mpf('3.2')), (5, 4, 3), (mp.mpf('2.3'), mp.mpf('2.6'), mp.mpf('2.5'))]:
    A, B, mu, L, d = setup(a, b, c)
    delta = 2*mp.acosh((2 - mu)/2)       # complex (i*theta) when 0 < mu < 4
    worst1 = worst2 = 0
    for P, Q in [(1, 2), (1, 3), (2, 3), (2, 5), (3, 5), (3, 8), (5, 13)]:
        C = stern(P, Q, A, B); z = tr(C); l = 2*mp.acosh(z/2)
        jump = Q*mp.log((mp.cosh(l) + mp.cosh(delta/2))/(mp.cosh(l) - 1))
        worst1 = max(worst1, abs((d(P, Q, 1) - d(P, Q, -1)) - jump)/abs(jump))
        # Perron form: parents X (a/b), Y (c/d), C = XY
        (pa, qa), (pc, qc) = nbrs(P, Q)
        X, Y = stern(pa, qa, A, B), stern(pc, qc, A, B); r = rho(C)
        right = Q*mp.log((tr(Y)*r - tr(X))/(r - 1/r)) - qc*mp.log(r)
        left = qa*mp.log(r) - Q*mp.log((tr(X)*r - tr(Y))/(r - 1/r))
        worst2 = max(worst2, abs(right - d(P, Q, 1)), abs(left - d(P, Q, -1)))
    print(f"  (a,b,c)=({mp.nstr(a,3)},{mp.nstr(b,3)},{mp.nstr(c,3)}) mu={mp.nstr(mu,6)} "
          f"delta={mp.nstr(delta,6)}  jump relerr {mp.nstr(worst1,3)}  one-sided abserr {mp.nstr(worst2,3)}")

print("K3: Sorrentino-Veselov a-family at the symmetric point x = 1/2")
for a in [1, 2, 3, 5]:
    A, B, mu, L, d = setup(a*a + 2, a*a + 2, 4*a*a + 2)
    pred = mp.log(1 + mp.mpf(a)**4/(4*(a*a + 1)))
    print(f"  a={a} mu={mp.nstr(mu,8)} psi'(1/2+)={mp.nstr(d(1,2,1),15)} psi'(1/2-)={mp.nstr(d(1,2,-1),15)} "
          f"pred=+-{mp.nstr(pred,15)}")

print("K4: quadrant product identity (complete locking), truncated at q <= QMAX")
for (a, b, c) in [(3, 3, 6), (5, 4, 3), (mp.mpf('3.2'), mp.mpf('3.2'), mp.mpf('3.2'))]:
    A, B, mu, L, d = setup(a, b, c); a, b, c = map(mp.mpf, (a, b, c))
    rA, rB = rho(A), rho(B)
    rhs = mp.log(rA**2*rB**2*mp.sqrt(a*a - 4)*mp.sqrt(b*b - 4)/((c*rA - b)*(c*rB - a)))
    for QMAX in (20, 40):
        lhs = sum(Q*mp.log((tr(stern(P, Q, A, B))**2 - mu)/(tr(stern(P, Q, A, B))**2 - 4))
                  for Q in range(2, QMAX+1) for P in range(1, Q) if math.gcd(P, Q) == 1)
        print(f"  mu={mp.nstr(mu,6)} QMAX={QMAX}: log LHS={mp.nstr(lhs,15)} log RHS={mp.nstr(rhs,15)} "
              f"gap={mp.nstr(rhs-lhs,3)}  (range check d(1-)-d(0+) = {mp.nstr(d(1,1,-1)-d(0,1,1),15)})")

print("K5: homology minimality over all reduced words (mu <= 0)")
mp.mp.dps = 30
NW = 10
for (a, b, c) in [(3, 3, 6), (mp.mpf('3.2'), mp.mpf('3.2'), mp.mpf('3.2')), (5, 4, 3)]:
    A, B = mats(mp.mpf(a), mp.mpf(b), mp.mpf(c))
    gens = {'a': A, 'A': A**-1, 'b': B, 'B': B**-1}; inv = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
    best = {}
    def rec(w, M):
        if w and w[-1] != inv[w[0]]:
            m = w.count('a') - w.count('A'); n = w.count('b') - w.count('B')
            if m >= 0 and n >= 0 and m + n > 0:
                t = abs(tr(M))
                if (m, n) not in best or t < best[(m, n)][0] - mp.mpf(10)**-20: best[(m, n)] = (t, w)
        if len(w) == NW: return
        for g in 'aAbB':
            if w and g == inv[w[-1]]: continue
            rec(w + g, M*gens[g])
    rec('', mp.eye(2))
    bad = 0; tested = 0
    for (m, n), (t, w) in best.items():
        if m + n > NW: continue
        g = math.gcd(m, n); C = stern(m//g, (m+n)//g, A, B)
        tc = abs(tr(C**g)); tested += 1
        if t < tc - mp.mpf(10)**-15: bad += 1; print("   VIOLATION", (m, n), w, t, tc)
    print(f"  mu={mp.nstr(a*a+b*b+c*c-a*b*c,5)}: classes tested {tested}, violations {bad}")
