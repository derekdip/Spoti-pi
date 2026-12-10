import numpy as np, math, random, itertools, collections
exec(open('s0.py').read().split('def run(')[0])
random.seed(12)
def make_nc():
    while True:
        lam=1+3*random.random(); s=10**random.uniform(-1.5,0.8); p=10**random.uniform(-1,1); q=(1-s*s)/p
        if p+q>2.05: break
    A=np.diag([lam,1/lam]); B=np.array([[p,s],[-s,q]])
    x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
    return A,B,('coparallel' if z>x*y/2 else 'antiparallel'),mu
stats=collections.Counter(); ex=collections.defaultdict(list)
for _ in range(250):
    A,B,orient,mu=make_nc()
    for (m,N),cls in CL.items():
        if m in (1,N-1) or random.random()<0.6: continue
        C=canon(chris(m,N)); clus=canon([1]*m+[0]*(N-m))
        vals=[]
        for w in cls:
            M=np.eye(2)
            for x in w: M=M@(A if x else B)
            vals.append((rho(M),w,M[0,0]+M[1,1]))
        vals.sort()
        if abs(vals[0][2])<2: stats[(orient,'min','ELLIPTIC word exists')]+=1; continue
        lo=vals[0][1]; hi=vals[-1][1]
        tag=lambda w: 'balanced' if w==C else ('clustered' if w==clus else 'other')
        stats[(orient,'min',tag(lo))]+=1; stats[(orient,'max',tag(hi))]+=1
        if tag(lo)=='other' and len(ex[orient])<4: ex[orient].append((round(mu,2),m,N,''.join('A' if c else 'B' for c in lo)))
for k in sorted(stats): print(k,stats[k])
print(dict(ex))
