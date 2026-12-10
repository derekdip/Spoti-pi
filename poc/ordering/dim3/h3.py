"""Two salvage hypotheses in d>=3.
 H_pos: A positive diagonal, B symmetric positive definite with positive entries
        -> Christoffel minimizes tr?  does (star) hold?
 H_rho: A,B general PD -> Christoffel minimizes the spectral radius rho?
Exhaustive cyclic words N<=11 for minimality; random words for (star)."""
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
words={}
for N in range(2,12):
    for m in range(1,N):
        S=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            S.add(canon(tuple(w)))
        words[(m,N)]=sorted(S)
def M(w,A,B):
    X=np.eye(len(A))
    for c in w: X=X@(A if c else B)
    return X
def pospd(d):
    while True:
        S=rng.normal(size=(d,d))*rng.uniform(0.3,3); S=(S+S.T)/2; w,V=np.linalg.eigh(S); B=V@np.diag(np.exp(w))@V.T
        if (B>0).all(): return B
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
res={'pos_tr':[0,0],'pos_rho':[0,0],'pd_rho':[0,0],'pos_star':[0,0]}
ex=[]
for t in range(int(sys.argv[2])):
    d=int(rng.integers(3,6))
    A=np.diag(np.exp(rng.normal(size=d)*rng.uniform(0.3,3))); B=pospd(d)
    A2=randpd(d,rng.uniform(0.5,3)); B2=randpd(d,rng.uniform(0.5,3))
    for (m,N),ws in words.items():
        if N>9 and d>3: continue
        C=canon(christ(m,N))
        tr=[np.trace(M(w,A,B)) for w in ws]; tc=np.trace(M(C,A,B))
        res['pos_tr'][1]+=1
        if min(tr)<tc*(1-1e-9): res['pos_tr'][0]+=1; ex.append(('pos_tr',d,m,N))
        rh=[max(abs(np.linalg.eigvals(M(w,A,B)))) for w in ws]; rc=max(abs(np.linalg.eigvals(M(C,A,B))))
        res['pos_rho'][1]+=1
        if min(rh)<rc*(1-1e-9): res['pos_rho'][0]+=1
        rh=[max(abs(np.linalg.eigvals(M(w,A2,B2)))) for w in ws]; rc=max(abs(np.linalg.eigvals(M(C,A2,B2))))
        res['pd_rho'][1]+=1
        if min(rh)<rc*(1-1e-9): res['pd_rho'][0]+=1; ex.append(('pd_rho',d,m,N,float(rc/min(rh))))
    for k in range(50):
        def rw():
            L=int(rng.integers(0,8)); return ''.join('A' if rng.random()<0.5 else 'B' for _ in range(L))
        pw,qw=rw(),rw(); P=M(pw.replace('A','1').replace('B','0') and [c=='A' for c in pw],A,B); Q=M([c=='A' for c in qw],A,B)
        AB,BA=A@B,B@A; T=lambda X,Y: np.trace(P@X@Q@Y)
        res['pos_star'][1]+=1
        if T(BA,BA)*T(AB,AB)>T(AB,BA)*T(BA,AB)*(1+1e-10): res['pos_star'][0]+=1; ex.append(('pos_star',d,pw,qw))
for k,v in res.items(): print(f"{k}: violations {v[0]} / {v[1]}")
for e in ex[:8]: print(e)
