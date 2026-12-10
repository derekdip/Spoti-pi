# exhaustive: is C_{m,n} the UNIQUE trace minimizer (up to rotation), incl. gcd>1?
import numpy as np, math, random, itertools
random.seed(3)
def pair(lam,p,mu):
    r=math.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    return np.diag([lam,1/lam]), np.array([[p,r],[r,q]])
def canon(w): return min(tuple(w[i:]+w[:i]) for i in range(len(w)))
def chris(m,N): return [((t+1)*m)//N-(t*m)//N for t in range(N)]
ties=0; checked=0; mingap=1e9
for trial in range(40):
    A,B=pair(1+2*random.random(),0.3+2*random.random(),random.uniform(-2,3.9))
    for N in range(4,15):
        for m in range(1,N):
            if math.gcd(m,N)==1 and random.random()<0.7: continue
            C=canon(chris(m,N)); seen=set(); best=None
            for pos in itertools.combinations(range(N),m):
                w=[1 if i in pos else 0 for i in range(N)]; c=canon(w)
                if c in seen: continue
                seen.add(c); M=np.eye(2)
                for x in w: M=M@(A if x else B)
                t=M[0,0]+M[1,1]
                if c==C: tC=t
                else: best=t if best is None else min(best,t)
            if best is not None:
                checked+=1; gap=(best-tC)/tC; mingap=min(mingap,gap)
                if gap<=1e-12: ties+=1
print("classes checked",checked,"ties/violations",ties,"min relative gap",mingap)
