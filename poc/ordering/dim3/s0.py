"""Stage 0: 3x3 analogue of the ordering theorem.  A = diag(positive), B symmetric with positive
entries; classes of B: (i) entrywise positive symmetric, (ii) + positive definite, (iii) + totally
positive (all minors > 0, i.e. TP3), (iv) B = exp(S) with S symmetric, off-diagonal > 0.
For each random pair and each (m,n) with N<=12, is the Christoffel word the trace minimizer over
all cyclic words with m A's?  Report the fraction of pairs where it always is."""
import numpy as np, itertools, sys
from scipy.linalg import expm
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def canon(w):
    N=len(w); return min(w[i:]+w[:i] for i in range(N))
words={}
for N in range(2,13):
    for m in range(1,N):
        S=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            S.add(canon(tuple(w)))
        words[(m,N)]=sorted(S)
def minors_pos(B):
    d=len(B)
    for k in range(1,d+1):
        for r in itertools.combinations(range(d),k):
            for c in itertools.combinations(range(d),k):
                if np.linalg.det(B[np.ix_(r,c)])<=1e-12: return False
    return True
def gen(kind,d=3):
    while True:
        if kind=='exp':
            S=rng.normal(size=(d,d)); S=(S+S.T)/2; S[~np.eye(d,dtype=bool)]=np.abs(S[~np.eye(d,dtype=bool)])
            B=expm(S)
        else:
            M=np.exp(rng.normal(size=(d,d))); B=(M+M.T)/2
            if kind=='pd': B=B+np.eye(d)*abs(min(0,np.linalg.eigvalsh(B).min()))*rng.uniform(1,3)+np.eye(d)*rng.uniform(0,1)
            if kind=='tp':
                ok=minors_pos(B)
                if not ok: continue
        if kind in ('pd','tp','exp') and np.linalg.eigvalsh(B).min()<=0: continue
        B=B/abs(np.linalg.det(B))**(1/d) if np.linalg.det(B)>0 else B
        return B
def test(A,B):
    bad=0; tot=0; worst=0
    for (m,N),ws in words.items():
        def tr(w):
            M=np.eye(len(A))
            for c in w: M=M@(A if c else B)
            return np.trace(M)
        C=canon(christ(m,N)); tc=tr(C)
        tm=min(tr(w) for w in ws)
        tot+=1
        if tc>tm*(1+1e-10): bad+=1; worst=max(worst,tc/tm-1)
    return bad,tot,worst
for kind in ['pos','pd','tp','exp']:
    good=0; npairs=12; ex=None
    for k in range(npairs):
        lam=np.exp(rng.normal(size=3)); lam/=np.prod(lam)**(1/3); A=np.diag(lam)
        B=gen(kind)
        bad,tot,worst=test(A,B)
        good+= bad==0
        if bad and ex is None: ex=(np.round(lam,3),np.round(B,3).tolist(),bad,tot,worst)
    print(f"{kind:4s}: Christoffel always minimal in {good}/{npairs} pairs;  first failure: {ex}")
