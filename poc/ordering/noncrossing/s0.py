# Stage 0: non-crossing hyperbolic pairs (mu>4). Which positive cyclic word minimizes / maximizes rho at fixed counts?
import numpy as np, math, random, itertools, collections
random.seed(11)
def canon(w): return min(tuple(w[i:]+w[:i]) for i in range(len(w)))
def chris(m,N): return [((t+1)*m)//N-(t*m)//N for t in range(N)]
def classes(m,N):
    seen=set()
    for pos in itertools.combinations(range(N),m):
        w=[1 if i in pos else 0 for i in range(N)]; c=canon(w)
        if c not in seen: seen.add(c); yield c
CL={}
for N in range(4,13):
    for m in range(1,N): CL[(m,N)]=list(classes(m,N))
def rho(M):
    t=M[0,0]+M[1,1]; return (abs(t)+math.sqrt(max(t*t-4,0)))/2
def run(make, label, trials=60):
    stats=collections.Counter(); kinds=collections.Counter()
    for _ in range(trials):
        A,B,info=make()
        if A is None: continue
        kinds[info]+=1
        for (m,N),cls in CL.items():
            if random.random()<0.6: continue
            C=canon(chris(m,N)); clus=canon([1]*m+[0]*(N-m))
            vals=[]
            for w in cls:
                M=np.eye(2)
                for x in w: M=M@(A if x else B)
                vals.append((rho(M),w))
            vals.sort()
            lo=vals[0][1]; hi=vals[-1][1]
            tag=lambda w: 'balanced' if w==C else ('clustered' if w==clus else 'other')
            if len(vals)>1 and vals[1][0]-vals[0][0] < 1e-9*vals[0][0]: stats[(info,'min','TIE')]+=1
            else: stats[(info,'min',tag(lo))]+=1
            stats[(info,'max',tag(hi))]+=1
    print("==",label,dict(kinds))
    for k in sorted(stats): print("  ",k,stats[k])
def make_nc():
    lam=1+3*random.random(); s=10**random.uniform(-1.5,0.8); p=10**random.uniform(-1,1)
    q=(1-s*s)/p if True else 0
    # pq + s^2 = 1 -> q=(1-s^2)/p ; need tr B=p+q>2 for hyperbolic, else resample
    if p+q<=2.05: return None,None,None
    A=np.diag([lam,1/lam]); B=np.array([[p,s],[-s,q]])
    x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
    assert mu>4-1e-9
    orient='coparallel' if z>x*y/2 else 'antiparallel'
    return A,B,orient
def make_cr():
    lam=1+3*random.random(); p=0.2+3*random.random(); mu=random.uniform(-3,3.9)
    r=math.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    return np.diag([lam,1/lam]),np.array([[p,r],[r,q]]),'crossing'
run(make_cr,"crossing control")
run(make_nc,"non-crossing mu>4",trials=200)
