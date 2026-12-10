"""Sanity check of the provable partial results, using classes where the FULL conjecture fails:
 (P1) A pos diagonal, B entrywise >=0 (NOT nec. PD): Christoffel minimal whenever n|m or n<=3
      (n = number of B's).  Test in the 'positive but not PD' class, where violations exist.
 (P2) n=2: A PD, B ANY symmetric (general PD class / indefinite B): Christoffel minimal.
Also report where the positive-non-PD violations occur (n values)."""
import numpy as np, itertools
rng=np.random.default_rng(9)
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
words={}
for N in range(2,13):
    for m in range(1,N):
        S=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            S.add(canon(tuple(w)))
        words[(m,N)]=sorted(S)
def tr(w,A,B):
    M=np.eye(len(A))
    for c in w: M=M@(A if c else B)
    return np.trace(M)
p1=[0,0]; viol_n={}; p2=[0,0]
for t in range(150):
    d=int(rng.integers(3,6)); A=np.diag(np.exp(rng.normal(size=d)*rng.uniform(.5,3)))
    M=np.exp(rng.normal(size=(d,d))*rng.uniform(.5,2)); B=(M+M.T)/2      # positive, usually not PD
    G=rng.normal(size=(d,d)); A2=G@G.T+0.01*np.eye(d); S=rng.normal(size=(d,d)); B2=(S+S.T)/2  # PD A2, indefinite B2
    for (m,N),ws in words.items():
        n=N-m; C=canon(christ(m,N))
        tc=tr(C,A,B); mn=min(tr(w,A,B) for w in ws)
        bad= mn<tc*(1-1e-10)
        if n<=3 or m%n==0:
            p1[1]+=1; p1[0]+=bad
        elif bad: viol_n[n]=viol_n.get(n,0)+1
        if n==2:
            tc=tr(C,A2,B2); mn=min(tr(w,A2,B2) for w in ws); p2[1]+=1; p2[0]+= mn<tc-1e-9*abs(tc)
print("P1 (n<=3 or n|m, positive non-PD B): violations",p1[0],"/",p1[1])
print("   violations elsewhere in that class, by n:",viol_n)
print("P2 (n=2, A PD, B indefinite symmetric): violations",p2[0],"/",p2[1])
