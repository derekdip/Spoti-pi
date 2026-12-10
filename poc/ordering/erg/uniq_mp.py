import numpy as np, math, random, itertools, mpmath as mp
mp.mp.dps=60
random.seed(3)
def canon(w): return min(tuple(w[i:]+w[:i]) for i in range(len(w)))
def chris(m,N): return [((t+1)*m)//N-(t*m)//N for t in range(N)]
ties=[]; checked=0; mingap=mp.mpf(1)
for trial in range(40):
    lam,p,mu=1+2*random.random(),0.3+2*random.random(),random.uniform(-2,3.9)
    L,P,MU=mp.mpf(lam),mp.mpf(p),mp.mpf(mu); r=mp.sqrt(4-MU)/(L-1/L); q=(1+r*r)/P
    A=mp.matrix([[L,0],[0,1/L]]); B=mp.matrix([[P,r],[r,q]])
    for N in range(4,15):
        for m in range(1,N):
            if math.gcd(m,N)==1 and random.random()<0.7: continue
            C=canon(chris(m,N)); seen=set(); best=None; bw=None
            for pos in itertools.combinations(range(N),m):
                w=[1 if i in pos else 0 for i in range(N)]; c=canon(w)
                if c in seen: continue
                seen.add(c); M=mp.eye(2)
                for x in w: M=M*(A if x else B)
                t=M[0,0]+M[1,1]
                if c==C: tC=t
                elif best is None or t<best: best,bw=t,c
            if best is not None:
                checked+=1; gap=(best-tC)/tC
                if gap<mingap: mingap=gap
                if gap<=0: ties.append((m,N,bw,gap))
print("classes",checked,"exact ties/violations",len(ties),"min relative gap",mp.nstr(mingap,5))
