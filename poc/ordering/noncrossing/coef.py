import sympy as sp, itertools, random
random.seed(3)
w=sp.symbols('w')
def canon(v): return min(tuple(v[i:]+v[:i]) for i in range(len(v)))
fails=0; checked=0; tie=0
for (lam,kap) in [(sp.Rational(3,2),sp.Rational(5,4)),(2,3),(sp.Rational(11,10),4),(5,sp.Rational(6,5))]:
    A=sp.Matrix([[lam,0],[1,1/sp.S(lam)]]); B=sp.Matrix([[kap,w],[0,1/sp.S(kap)]])
    for N in range(4,11):
        for m in range(2,N-1):
            seen=set(); polys={}
            for pos in itertools.combinations(range(N),m):
                v=[1 if i in pos else 0 for i in range(N)]; c=canon(v)
                if c in seen: continue
                seen.add(c); M=sp.eye(2)
                for x in v: M=M*(A if x else B)
                polys[c]=sp.Poly(sp.expand(M.trace()),w).all_coeffs()[::-1]
            clus=canon([1]*m+[0]*(N-m)); pc=polys[clus]
            for c,pv in polys.items():
                if c==clus: continue
                checked+=1
                L=max(len(pv),len(pc)); pv2=pv+[0]*(L-len(pv)); pc2=pc+[0]*(L-len(pc))
                if any(a<b for a,b in zip(pv2,pc2)): fails+=1
print("coefficientwise domination of clustered: failures",fails,"/",checked)
