"""Conjecture PD: for positive definite A,B (any d), the Christoffel word minimizes tr over all cyclic
words with m A's, n B's; also check the clustered word A^mB^n maximizes (AHO-type direction).
Random PD pairs from Wishart and from exp(symmetric), d=2..5, N<=Nmax.  Reports violations with
relative size; float with a 1e-11 relative tolerance, violations rechecked in mpmath."""
import numpy as np, itertools, sys, mpmath as mp
mp.mp.dps=50
rng=np.random.default_rng(int(sys.argv[1])); Nmax=int(sys.argv[2]); npairs=int(sys.argv[3])
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
words={}
for N in range(2,Nmax+1):
    for m in range(1,N):
        S=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            S.add(canon(tuple(w)))
        words[(m,N)]=sorted(S)
def randpd(d,kind):
    if kind=='wish':
        G=rng.normal(size=(d,d+rng.integers(0,3))); M=G@G.T+1e-3*np.eye(d)
    else:
        S=rng.normal(size=(d,d))*rng.uniform(0.2,2); S=(S+S.T)/2; w,V=np.linalg.eigh(S); M=V@np.diag(np.exp(w))@V.T
    return M/np.linalg.det(M)**(1/d)
def trw(w,A,B):
    M=np.eye(len(A))
    for c in w: M=M@(A if c else B)
    return np.trace(M)
def trw_mp(w,A,B):
    A=mp.matrix(A.tolist()); B=mp.matrix(B.tolist()); M=mp.eye(A.rows)
    for c in w: M=M*(A if c else B)
    return sum(M[i,i] for i in range(A.rows))
vmin=0; vmax=0; cases=0; ex=[]
for k in range(npairs):
    d=int(rng.integers(2,6)); kind=['wish','exp'][k%2]
    A=randpd(d,kind); B=randpd(d,kind)
    for (m,N),ws in words.items():
        trs=[trw(w,A,B) for w in ws]
        C=canon(christ(m,N)); tc=trw(C,A,B); cl=canon(tuple([1]*m+[0]*(N-m))); tcl=trw(cl,A,B)
        cases+=1
        j=int(np.argmin(trs))
        if trs[j]<tc*(1-1e-11):
            a=trw_mp(ws[j],A,B); b=trw_mp(C,A,B)
            if a<b: vmin+=1; ex.append(('min',d,m,N,ws[j],float(b/a-1)))
        j=int(np.argmax(trs))
        if trs[j]>tcl*(1+1e-11):
            a=trw_mp(ws[j],A,B); b=trw_mp(cl,A,B)
            if a>b: vmax+=1; ex.append(('max',d,m,N,ws[j],float(a/b-1)))
print(f"cases={cases}  Christoffel-not-min={vmin}  clustered-not-max={vmax}")
for e in ex[:10]: print(e)
