import sympy as sp, itertools
q=sp.symbols('q')
R=sp.Matrix([[q,1],[0,1]]); L=sp.Matrix([[q,0],[q,1]])
def trq(w):
    M=sp.eye(2)
    for c in w: M=M*(L if c=='A' else R)
    return sp.Poly(sp.expand(M.trace()),q)
def circ_fence_rank(steps):
    # steps: string of 'u'/'d' of length N; element i < i+1 if 'u', i > i+1 if 'd' (cyclic)
    N=len(steps); rel=[]
    for i,s in enumerate(steps):
        j=(i+1)%N
        rel.append((i,j) if s=='u' else (j,i))   # (small, big)
    coeffs=[0]*(N+1)
    for mask in range(1<<N):
        ok=all(not((mask>>b)&1) or ((mask>>a)&1) for a,b in rel)  # ideal: b in -> a in
        if ok: coeffs[bin(mask).count('1')]+=1
    return sp.Poly(sum(c*q**k for k,c in enumerate(coeffs)),q)
words=['AB','AAB','ABB','AABB','ABAB','AAABB','AABAB','AABBB','ABABB','AAABBB','AABABB','ABABAB','AABBAB']
for w in words:
    t=trq(w)
    # try mappings: A->'u', B->'d' with letter=step
    f=circ_fence_rank(''.join('u' if c=='A' else 'd' for c in w))
    print(w,' tr=',t.as_expr(),'  fence=',f.as_expr(),'  diff=',sp.expand(t.as_expr()-f.as_expr()))
