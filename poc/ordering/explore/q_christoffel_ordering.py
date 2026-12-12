"""q-deformed Christoffel ordering (observed).

Morier-Genoud--Ovsienko matrices R_q = [[q,1],[0,1]] (letter B), L_q = [[q,0],[q,1]] (letter A).
For q > 0 the pair is co-parallel (mu = q + 3 + 1/q >= 5), and in normal form x = y = q, T = q,
S = 1 - q + q^2.  Claim tested: for gcd(m,n) = 1 and every word W with m A's, n B's,
    tr_q(C_{m,n}) - tr_q(W)  has nonnegative integer coefficients in q.
For gcd > 1 the analogous claim (Christoffel power) fails, always by q^k (q^2 - q + 1).
"""
import sympy as sp, itertools, math
from collections import Counter
q = sp.symbols('q')
R = sp.Matrix([[q, 1], [0, 1]]); L = sp.Matrix([[q, 0], [q, 1]])
def necklaces(m, n):
    seen = set(); out = []
    for pos in itertools.combinations(range(m+n), m):
        w = ['B']*(m+n)
        for p in pos: w[p] = 'A'
        w = ''.join(w); r = min(w[i:]+w[:i] for i in range(len(w)))
        if r not in seen: seen.add(r); out.append(r)
    return out
christ = lambda m, n: ''.join('A' if ((i+1)*m//(m+n) - i*m//(m+n)) else 'B' for i in range(m+n))
can = lambda w: min(w[i:]+w[:i] for i in range(len(w)))
cache = {}
def tr(w):
    if w not in cache:
        M = sp.eye(2)
        for c in w: M = M*(L if c == 'A' else R)
        cache[w] = sp.Poly(sp.expand(M.trace()), q)
    return cache[w]
bad = []; tot = 0
for m in range(1, 10):
    for n in range(1, 10):
        if m + n > 13: continue
        g = math.gcd(m, n); C = can(christ(m//g, n//g)*g)
        for w in necklaces(m, n):
            if w == C: continue
            tot += 1; d = tr(C) - tr(w)
            if any(c < 0 for c in d.all_coeffs()): bad.append((m, n, w, sp.factor(d.as_expr())))
print('words tested', tot, 'non-N[q] differences', len(bad))
print('coprime failures', [b for b in bad if math.gcd(b[0], b[1]) == 1])
print('gcd>1 failures', bad)
