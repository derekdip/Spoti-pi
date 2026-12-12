"""Level-0 gap-move lemma for q-deformed traces: checks for each step of the proof.

Setting: L=[[q,0],[q,1]] (letter A), R=[[q,1],[0,1]] (letter B), tr_q(W) = trace.
Cyclic word  A B^a A B^b A B^{g3} ... A B^{gm},  m >= 3,  b <= a-2,  j = a-b-2 >= 0.
Gap move: (a,b) -> (a-1,b+1).

Claim 1 (local formula, symbolic in q^a, q^b): with O the path fence of the steps
    B^{g3} A B^{g4} ... A B^{gm}   (nonempty: it has g3+...+gm+m-2 >= 1 elements),
    w = its first element, z = its last, and G_{zw} = ideals of O with prescribed membership
    of z and w (0 = out, 1 = in), weighted by q^{size},
  Delta = q^{b+1} [ (1-q+q[j]) G00 + (1+q^2[j]) (G01+G10) + (1+q^2+q^3[j]) G11 ].
Claim 2 (endpoint lemma): for any nonempty path fence O,  q*G00(O) <= G(O) coefficientwise.
  Then for j >= 1 every coefficient above is in N[q]; for j = 0 the bracket equals
  G(O) - q G00(O) + q^2 G11(O), which is in N[q] by Claim 2, and it is nonzero because G11 != 0.
Claim 3: direct check of Delta in N[q] minus {0} against matrix traces.
"""
import sympy as sp, itertools

q = sp.symbols('q')

# ---------- Claim 1: symbolic local formula ----------
def claim1():
    Qa, Qb = sp.symbols('Qa Qb')              # Qa = q^a, Qb = q^b
    G00, G01, G10, G11 = sp.symbols('G00 G01 G10 G11')
    br = lambda P: (1 - P) / (1 - q)           # [n]_q with P = q^n
    G = G00 + G01 + G10 + G11
    Gw0 = G00 + G10; Gz1 = G10 + G11
    # boundary-state generating functions of the "rest" poset: chain of a elements hanging
    # off z, chain of b+1 elements hanging off w, joined through O
    N00 = Gw0 + q*br(Qb)*G
    N01 = q*Qb*G
    N10 = q*br(Qa/q)*(Gw0 + q*br(Qb)*G) + Qa*(G10 + q*br(Qb)*Gz1)
    N11 = q*Qb*(q*br(Qa/q)*G + Qa*Gz1)
    d = sp.expand(N11 + (1-q)*(N10 + N01) - q*N00)
    J = sp.symbols('J')                        # J = q^j, a = b+2+j
    d = d.subs(Qa, Qb*q**2*J)
    bj = br(J)
    target = q*Qb*((1 - q + q*bj)*G00 + (1 + q**2*bj)*(G01 + G10) + (1 + q**2 + q**3*bj)*G11)
    assert sp.simplify(d - target) == 0
    print('Claim 1 (local formula, symbolic in q^a, q^b): OK')
    return target

def path_G(steps):
    """G[(z,w)] for the path fence starting at w, reading steps ('A' up, 'B' down), ending at z."""
    out = {}
    for t in (0, 1):
        X = [sp.Integer(1), sp.Integer(0)] if t == 0 else [sp.Integer(0), q]
        for s in steps:
            if s == 'B':   # next element lies below the current one
                X = [X[0], sp.expand(q*(X[0] + X[1]))]
            else:          # next element lies above
                X = [sp.expand(X[0] + X[1]), sp.expand(q*X[1])]
        out[(0, t)] = X[0]; out[(1, t)] = X[1]
    return out

def nonneg(e):
    e = sp.expand(e)
    return e == 0 or all(c >= 0 for c in sp.Poly(e, q).all_coeffs())

# ---------- Claim 2: endpoint lemma, exhaustive on short paths ----------
def claim2(maxlen=10):
    n = 0
    for L_ in range(0, maxlen):
        for steps in itertools.product('AB', repeat=L_):
            G = path_G(steps); n += 1
            assert nonneg(sum(G.values()) - q*G[(0, 0)]), steps
    print(f'Claim 2 (q*G00 <= G) on all {n} path fences with <= {maxlen} elements: OK')

# ---------- Claim 1 against traces, and Claim 3 ----------
L = sp.Matrix([[q, 0], [q, 1]]); R = sp.Matrix([[q, 1], [0, 1]])
def tr(w):
    M = sp.eye(2)
    for c in w: M = M*(L if c == 'A' else R)
    return sp.expand(M.trace())
gw = lambda g: ''.join('A' + 'B'*x for x in g)

def claim3(target, mmax=5, nmax=10):
    G00, G01, G10, G11 = sp.symbols('G00 G01 G10 G11')
    Qb, J = sp.symbols('Qb J')
    tot = 0
    for m in range(3, mmax+1):
        for g in itertools.product(range(nmax+1), repeat=m):
            if sum(g) > nmax: continue
            a, b = g[0], g[1]
            if b > a - 2: continue
            D = sp.expand(tr(gw((a-1, b+1) + g[2:])) - tr(gw(g)))
            O = gw(g[2:])[1:]
            G = path_G(O)
            F = sp.cancel(target.subs({Qb: q**b, J: q**(a-b-2), G00: G[(0, 0)], G01: G[(0, 1)],
                                       G10: G[(1, 0)], G11: G[(1, 1)]}))
            assert sp.cancel(F - D) == 0, g
            assert D != 0 and nonneg(D), g
            tot += 1
    print(f'Claim 1 vs traces and Claim 3 (Delta in N[q]\\{{0}}): {tot} moves, m={3}..{mmax}, n<={nmax}: OK')

if __name__ == '__main__':
    t = claim1()
    claim2()
    claim3(t)
