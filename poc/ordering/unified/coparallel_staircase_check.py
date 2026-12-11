"""Co-parallel (mu>4) joint-spectral-radius staircase: numerical checks.

For random co-parallel pairs (normal form S > c, scaled to SL2, randomly conjugated):
 1. classification: attractors adjacent on RP^1 and tr AB > trA trB / 2;
 2. plateau formula  L'(p/q+) - L'(p/q-) = q log((z^2-mu)/(z^2-4))  (negative: concave kinks),
    against difference quotients along Christoffel words X^k Y;
 3. strict concavity rho(XY) > rho(X) rho(Y) on Farey neighbours;
 4. complete locking: sum of plateaus over q <= QMAX vs L'(1-) - L'(0+);
 5. brute force JSR of {A, tB} (words of length <= NMAX) at t inside plateaus picks the
    Christoffel word predicted by the plateau.
Run: python3 -I coparallel_staircase_check.py
"""
import mpmath as mp, itertools, random, math
mp.mp.dps = 50
random.seed(7)
tr = lambda X: X[0, 0] + X[1, 1]
def rho(X):
    t = tr(X); d = mp.det(X); return (t + mp.sqrt(t*t - 4*d)) / 2

def pair():
    while True:
        x, y = random.uniform(.05, .9), random.uniform(.05, .9)
        c = (1-x)*(1-y); S = c*(1 + 10**random.uniform(-3, 2))
        A = mp.matrix([[x, 0], [1, 1]]) / mp.sqrt(x); B = mp.matrix([[1, S], [0, y]]) / mp.sqrt(y)
        G = mp.matrix([[random.uniform(-2, 2) for _ in range(2)] for _ in range(2)])
        if abs(mp.det(G)) < .2: continue
        return G*A*G**-1, G*B*G**-1, S, c

def stern(P, Q, A, B):
    if (P, Q) == (0, 1): return B
    if (P, Q) == (1, 1): return A
    a, b, c, d = 0, 1, 1, 1; X, Y = B, A
    while True:
        if (a+c, b+d) == (P, Q): return X*Y
        if P*(b+d) < (a+c)*Q: c, d, Y = a+c, b+d, X*Y
        else: a, b, X = a+c, b+d, X*Y

def farey_nb(P, Q):
    lo = hi = None
    for qq in range(1, Q+1):
        for pp in range(qq+1):
            if pp*Q - P*qq == -1: lo = (pp, qq) if lo is None or pp*lo[1] > lo[0]*qq else lo
            if pp*Q - P*qq == 1: hi = (pp, qq) if hi is None or pp*hi[1] < hi[0]*qq else hi
    return lo, hi

def angle(v): return math.atan2(float(v[1]), float(v[0])) % math.pi
def fixed(M):
    ev, V = mp.eig(M); i = 0 if abs(ev[0]) > abs(ev[1]) else 1
    return angle(V[:, i]), angle(V[:, 1-i])   # attractor, repeller

worst = 0; QMAX = 30; NMAX = 12
for trial in range(8):
    A, B, S, c = pair()
    mu = tr(A)**2 + tr(B)**2 + tr(A*B)**2 - tr(A)*tr(B)*tr(A*B)
    L = lambda P, Q: mp.log(rho(stern(P, Q, A, B))) / Q
    def deriv(P, Q, side, k=80):
        lo, hi = farey_nb(P, Q); nb = hi if side > 0 else lo
        n1 = (k*P + nb[0], k*Q + nb[1])
        return (L(*n1) - L(P, Q)) / (mp.mpf(n1[0])/n1[1] - mp.mpf(P)/Q)
    # 1 classification
    (ap, am), (bp, bm) = fixed(A), fixed(B)
    order = sorted([(ap, 'a+'), (am, 'a-'), (bp, 'b+'), (bm, 'b-')])
    labs = [o[1] for o in order]; i = labs.index('a+')
    adj = labs[(i+1) % 4] == 'b+' or labs[(i-1) % 4] == 'b+'
    cop = tr(A*B) > tr(A)*tr(B)/2
    # 2 plateaus
    errs = []
    for P, Q in [(1, 2), (1, 3), (2, 3), (2, 5), (3, 5), (3, 7), (5, 8)]:
        z = tr(stern(P, Q, A, B))
        num = deriv(P, Q, 1) - deriv(P, Q, -1); form = Q*mp.log((z*z - mu)/(z*z - 4))
        errs.append(abs(num - form) / abs(form))
    # 3 strict concavity on tree up to depth 8
    sc = True
    def walk(a, b, c2, d, X, Y, dep):
        global sc
        if dep == 0: return
        sc = sc and rho(X*Y) > rho(X)*rho(Y)
        walk(a, b, a+c2, b+d, X, X*Y, dep-1); walk(a+c2, b+d, c2, d, X*Y, Y, dep-1)
    with mp.workdps(400):  # relative gap ~ (mu-4)/z^2 is below 1e-50 deep in the tree
        walk(0, 1, 1, 1, B, A, 8)
    # 4 locking (A-frequency P/Q; endpoints via Perron projector)
    g = lambda X, Y: (tr(X*Y) - tr(Y)/rho(X)) / (rho(X) - 1/rho(X))
    d0 = mp.log(g(B, A)) - mp.log(rho(B)); d1 = mp.log(rho(A)) - mp.log(g(A, B))
    tot = sum(Q*mp.log((tr(stern(P, Q, A, B))**2 - mu)/(tr(stern(P, Q, A, B))**2 - 4))
              for Q in range(2, QMAX+1) for P in range(1, Q) if math.gcd(P, Q) == 1)
    # 5 brute force inside plateau 2/5
    lo, hi = deriv(2, 5, 1), deriv(2, 5, -1); tau = (lo + hi)/2; Bt = mp.e**tau * B
    best = (-mp.inf, '')
    for n in range(1, NMAX+1):
        for w in itertools.product('AB', repeat=n):
            X = mp.eye(2)
            for ch in w: X = X*(A if ch == 'A' else Bt)
            if tr(X) <= 0: continue
            v = mp.log(rho(X))/n
            if v > best[0] + mp.mpf(10)**-30: best = (v, ''.join(w))
    worst = max(worst, max(errs))
    print(f"mu={mp.nstr(mu,6):>10} S/c={S/c:9.4f} attr-adjacent={adj} trAB>trAtrB/2={cop} "
          f"plateau relerr={mp.nstr(max(errs),3)} strictconc={sc} "
          f"range={mp.nstr(d1-d0,8)} plateaus(q<={QMAX})={mp.nstr(tot,8)} "
          f"brute@2/5={best[1]} ({best[1].count('A')}/{len(best[1])})")
print("worst plateau relative error", mp.nstr(worst, 3))
