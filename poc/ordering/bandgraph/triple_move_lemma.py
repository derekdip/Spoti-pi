"""Triple-move lemma on the once-punctured torus (arc-labelled F-polynomials).

Torus labels: tile i+1 has arc label (label_i + 1) mod 3 after an A (left turn), (label_i - 1) after a B.
F_W(y0,y1,y2) = tr prod_i diag(1, y_{label_i}) K_{W[i]},  K_A=[[1,0],[1,1]], K_B=[[1,1],[0,1]]
(order ideals of the circular fence, tile i weighted by y_{label_i}).

Triple move: in a cyclic word  A B^a A B^b A R  (at least 3 A's, R = rest), with a - b >= 6,
move three B's:  A B^(a-3) A B^(b+3) A R.  The labels of all tiles outside the head are unchanged and
the arc-crossing counts are preserved (the three moved tiles' labels are cyclically shifted).

Claim: F_new - F_old = tr(E * P), where P = transfer matrix of R (entries in N[y], positive diagonal)
and E = H_new - H_old (head matrices).  Every entry of E lies in N[y0,y1,y2], for all a, b with
a - b >= 6 and every starting label.  Hence F_new - F_old is in N[y] (and nonzero, checked below).

Proof of the claim (computer-assisted, exact):
 * write b = 3*beta + rb, a - b - 6 = 3*delta + rj (27 residue/label cases, 4 entries each);
 * a full period of three B-steps is T = [[1, s],[0, pi]], pi = y0*y1*y2, so T^k = [[1, s[k]_pi],[0, pi^k]]
   is affine in pi^k; hence each entry f(beta, delta) lies in span{ pi^(u*beta + v*delta) : u<=2, v<=1 }.
   Matching the bilinear prediction on the grid {0,1,2}^2 forces u <= 1, so
     f(beta,delta) = sum over the basis  {pi^beta, [beta]} x {1, [delta]}  with coefficients
     g = values/differences at beta, delta in {0,1};
 * all those coefficients are checked to lie in N[y]  ([n] = 1 + pi + ... + pi^(n-1) and pi^n are in N[y]).
"""
import sympy as sp, itertools, collections, random
y = sp.symbols('y0 y1 y2'); pi = y[0]*y[1]*y[2]
KA = sp.Matrix([[1, 0], [1, 1]]); KB = sp.Matrix([[1, 1], [0, 1]])
def hm(word, l0):
    M = sp.eye(2); l = l0
    for c in word:
        M = M*sp.diag(1, y[l % 3])*(KA if c == 'A' else KB); l += (1 if c == 'A' else -1)
    return M.applyfunc(sp.expand), l % 3
def Emat(l0, a, b):
    Hn, ln = hm('A'+'B'*(a-3)+'A'+'B'*(b+3)+'A', l0); Ho, lo = hm('A'+'B'*a+'A'+'B'*b+'A', l0)
    assert ln == lo
    return (Hn - Ho).applyfunc(sp.expand)
def nn(e):
    e = sp.expand(e); return e == 0 or all(c > 0 for c in sp.Poly(e, *y).coeffs())
br = lambda n: sum(pi**t for t in range(n))

def certificate():
    ok_all = True
    for l0, rb, rj in itertools.product(range(3), repeat=3):
        Es = {(p, q): Emat(l0, 3*p + rb + 6 + 3*q + rj, 3*p + rb) for p in range(3) for q in range(3)}
        for i, k in itertools.product(range(2), repeat=2):
            v = {pq: Es[pq][i, k] for pq in Es}
            ind = lambda g0, g1, n: sp.expand(pi**n*g0 + br(n)*(g1 - pi*g0))       # 'P' form
            for p, q in Es:                                                     # structure check
                r0 = sp.expand(v[0, 0] + br(q)*(v[0, 1] - v[0, 0]))              # 'U' form in delta
                r1 = sp.expand(v[1, 0] + br(q)*(v[1, 1] - v[1, 0]))
                assert sp.expand(ind(r0, r1, p) - v[p, q]) == 0, (l0, rb, rj, i, k, p, q)
            d0 = (v[0, 0], sp.expand(v[0, 1] - v[0, 0])); d1 = (v[1, 0], sp.expand(v[1, 1] - v[1, 0]))
            coeffs = [d0[t] for t in range(2)] + [sp.expand(d1[t] - pi*d0[t]) for t in range(2)]
            if not all(nn(c) for c in coeffs): ok_all = False; print('NOT certified', l0, rb, rj, i, k)
        # strictness: some diagonal entry of E nonzero (P has positive diagonal)
        assert any(sp.expand(Es[0, 0][t, t]) != 0 for t in range(2))
    print('Certificate: every entry of E in N[y] for all a-b>=6, all labels:', ok_all)

def F(word):
    M, _ = hm(word, 0); return sp.expand(M.trace())
def end_to_end(trials=150, seed=1):
    rnd = random.Random(seed); n_ok = 0
    for _ in range(trials):
        m = rnd.randint(3, 5); b = rnd.randint(0, 3); a = b + 6 + rnd.randint(0, 3)
        rest = [rnd.randint(0, 5) for _ in range(m - 2)]
        old = 'A'+'B'*a+'A'+'B'*b+''.join('A'+'B'*g for g in rest)
        new = 'A'+'B'*(a-3)+'A'+'B'*(b+3)+''.join('A'+'B'*g for g in rest)
        if (old.count('A') - old.count('B')) % 3:      # must close on the torus
            continue
        D = sp.expand(F(new) - F(old)); assert D != 0 and nn(D), (old, new); n_ok += 1
    print('End-to-end exact (no relabelling) on random closing words:', n_ok, 'moves, all in N[y] minus {0}')

if __name__ == '__main__':
    certificate(); end_to_end()
