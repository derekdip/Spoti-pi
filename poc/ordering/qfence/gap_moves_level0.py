import sympy as sp, itertools, math
from functools import lru_cache
q=sp.symbols('q')
R=sp.Matrix([[q,1],[0,1]]); L=sp.Matrix([[q,0],[q,1]])
@lru_cache(None)
def trg(g):  # gap vector -> q-trace
    M=sp.eye(2)
    for k in g: M=M*L*R**k
    return sp.Poly(sp.expand(M.trace()),q)
def canon(g):
    g=tuple(g); rots=[g[i:]+g[:i] for i in range(len(g))]
    rev=g[::-1]; rots+= [rev[i:]+rev[:i] for i in range(len(g))]
    return min(rots)
def pos(p): return all(c>=0 for c in p.all_coeffs())
def balanced(g): return max(g)-min(g)<=1   # necessary; Christoffel needs more for m>=4
def christ_gaps(m,n):
    w=''.join('A' if ((i+1)*m//(m+n)-i*m//(m+n)) else 'B' for i in range(m+n))
    i=w.index('A'); w=w[i:]+w[:i]
    return canon([len(s) for s in w.split('A')[1:]])
for m in (4,5,6):
  for n in range(m+1, m+8):
    if math.gcd(m,n)!=1: continue
    C=christ_gaps(m,n)
    words=set(canon(g) for g in itertools.product(range(n+1),repeat=m) if sum(g)==n)
    fail_moves=0; moves=0; nopath=[]
    # positive moves: change one B between adjacent gaps (any direction) with tr increase in N[q]\{0}
    good={}
    for g in words:
        outs=[]
        for i in range(m):
            for j in ((i+1)%m,(i-1)%m):
                if g[i]>=1:
                    h=list(g); h[i]-=1; h[j]+=1; h=canon(h)
                    d=trg(h)-trg(g)
                    if g[i]>=g[j]+2:
                        moves+=1; fail_moves+= not pos(d)
                    if pos(d) and not d.is_zero: outs.append(h)
        good[g]=outs
    # reachability of C via N[q]-positive moves (any moves, not only gap-balancing)
    reach={C}; changed=True
    while changed:
        changed=False
        for g,outs in good.items():
            if g not in reach and any(h in reach for h in outs): reach.add(g); changed=True
    unreached=[g for g in words if g not in reach]
    direct=[g for g in words if g!=C and not pos(trg(C)-trg(g))]
    print(f"m={m} n={n} words={len(words)} balancing moves={moves} non-N[q] moves={fail_moves} unreached-by-positive-path={len(unreached)} direct C-W failures={len(direct)}")
