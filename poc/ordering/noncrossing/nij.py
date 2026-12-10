# verify N(i,j) >= (m-i)(n-j) exhaustively, and that S_1 formula matches the w-coefficient of the trace
import itertools, sympy as sp
def canon(v): return min(tuple(v[i:]+v[:i]) for i in range(len(v)))
bad=0; tot=0
for N in range(3,15):
    for m in range(1,N):
        n=N-m; seen=set()
        for pos in itertools.combinations(range(N),m):
            v=[1 if i in pos else 0 for i in range(N)]; c=canon(v)
            if c in seen: continue
            seen.add(c)
            Bs=[t for t in range(N) if v[t]==0]; As=[t for t in range(N) if v[t]==1]
            cnt={}
            for b in Bs:
                for a in As:
                    d=(a-b)%N; between=[v[(b+s)%N] for s in range(1,d)]
                    al=sum(between); be=len(between)-al; cnt[(al,be)]=cnt.get((al,be),0)+1
            for i in range(1,m):
                for j in range(1,n):
                    Nij=sum(c2 for (al,be),c2 in cnt.items() if al>=i and be>=j); tot+=1
                    if Nij<(m-i)*(n-j): bad+=1
print("N(i,j) >= (m-i)(n-j): violations",bad,"of",tot)
# S_1 check against trace coefficient for one word
w,l,k=sp.symbols('w lambda kappa',positive=True)
A=sp.Matrix([[l,0],[1,1/l]]); B=sp.Matrix([[k,w],[0,1/k]])
v=[1,0,1,1,0,0,1,0]; M=sp.eye(2)
for x in v: M=M*(A if x else B)
c1=sp.Poly(sp.expand(M.trace()),w).coeff_monomial(w)
N=len(v); m=sum(v); n=N-m; S=0
for b in [t for t in range(N) if v[t]==0]:
    for a in [t for t in range(N) if v[t]==1]:
        d=(a-b)%N; bt=[v[(b+s)%N] for s in range(1,d)]; al=sum(bt); be=len(bt)-al
        S+=l**(m-1-2*al)*k**(n-1-2*be)
print("S_1 formula matches w-coefficient:",sp.simplify(c1-S)==0)
