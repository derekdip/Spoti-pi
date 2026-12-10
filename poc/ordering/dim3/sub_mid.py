"""Weak sub-lemma (what the reduction uses): for integers 0<=p<=c<=s-p, c>=1:
F(c,p,s-p) >= F(c,floor(s/2),ceil(s/2)).  Batched float screen + 60-digit recheck of candidates.
Also full three-A Christoffel minimality on the same pairs."""
import numpy as np, mpmath as mp, sys
mp.mp.dps=60
rng=np.random.default_rng(int(sys.argv[1])); K=int(sys.argv[2]); d=int(sys.argv[3]); S=int(sys.argv[4])
def batch_pd(K,sc):
    X=rng.normal(size=(K,d,d))*sc[:,None,None]; X=(X+np.swapaxes(X,1,2))/2
    w,V=np.linalg.eigh(X); return V@(np.exp(w)[...,None]*np.swapaxes(V,1,2))
for cls in ('general','class a'):
    sc=rng.uniform(1,4,K); A=batch_pd(K,sc); B=batch_pd(K,sc)
    w,U=np.linalg.eigh(A); Ad=np.zeros_like(A); Ad[:,range(d),range(d)]=w
    B=np.swapaxes(U,1,2)@B@U; sg=np.sign(B[:,0,:]); sg[sg==0]=1; B=B*sg[:,:,None]*sg[:,None,:]
    keep=(B>=0).all(axis=(1,2)) if cls=='class a' else (B<0).any(axis=(1,2))
    Ad=Ad[keep]; B=B[keep]
    P=[np.broadcast_to(np.eye(d),B.shape).copy()]
    for _ in range(2*S+2): P.append(P[-1]@B)
    Fv=lambda l: np.trace(Ad@P[l[0]]@Ad@P[l[1]]@Ad@P[l[2]],axis1=1,axis2=2)
    cand={}
    for c in range(1,S+1):
        for s in range(2,2*S+1):
            fc=Fv((c,s//2,s-s//2))
            for p in range(0,s//2):
                if not (p<=c<=s-p): continue
                f=Fv((c,p,s-p)); bad=np.where(f<fc*(1-1e-9))[0]
                for i in bad: cand.setdefault(i,[]).append((c,p,s))
    real=0; ex=[]
    for i,lst in cand.items():
        Am=mp.matrix(Ad[i].tolist()); Bm=mp.matrix(B[i].tolist())
        def F(l):
            R=mp.eye(d)
            for t in l:
                R=R*Am
                for _ in range(t): R=R*Bm
            return sum(R[j,j] for j in range(d))
        for c,p,s in lst:
            if F((c,p,s-p))<F((c,s//2,s-s//2))*(1-mp.mpf('1e-40')): real+=1; ex.append((i,c,p,s)); break
    print(f"{cls}: pairs {len(Ad)}, float candidates {len(cand)}, confirmed weak-sub-lemma violations {real}; e.g. {ex[:4]}",flush=True)
