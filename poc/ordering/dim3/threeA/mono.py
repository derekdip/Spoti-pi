"""Step-to-boundary route: is p -> F(c,p,s-p) nonincreasing for 0 <= p <= c (integer steps), class a?
If so, F(c,p,q) >= F(c,c,p+q-c) >= F(c,h,h) (the second is the proved c=p endpoint), giving the even-s
interior cases.  Also tests general PD for contrast.  Matrix-log generator; 60-digit recheck of candidates."""
import numpy as np, mpmath as mp, sys
mp.mp.dps=50
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 31)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def pair(cls,d,sc):
    while True:
        A=randpd(d,sc); B=randpd(d,sc); w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
        s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if cls=='gen' or (B>=0).all(): return A/A.max(), B/np.linalg.eigvalsh(B).max()
def F(l,A,Bp): return np.trace(A@Bp[l[0]]@A@Bp[l[1]]@A@Bp[l[2]])
def Fmp(l,A,B):
    Am=mp.matrix(A.tolist()); Bm=mp.matrix(B.tolist()); R=mp.eye(len(A))
    for t in l:
        R=R*Am
        for _ in range(t): R=R*Bm
    return sum(R[i,i] for i in range(len(A)))
steps=[(c,p,s) for c in range(1,6) for s in range(2,13) for p in range(0,c) if p+1<=c and s-p-1>=c]
N=int(sys.argv[2]) if len(sys.argv)>2 else 4000
for cls in ('a','gen'):
    cand=0; conf={}
    for _ in range(N):
        A,B=pair(cls,rng.integers(3,6),rng.uniform(.5,4)); Bp=[np.linalg.matrix_power(B,k) for k in range(13)]
        for (c,p,s) in steps:
            f0=F((c,p,s-p),A,Bp); f1=F((c,p+1,s-p-1),A,Bp)
            if f0<f1*(1-1e-9):
                cand+=1
                if cand<=60 and Fmp((c,p,s-p),A,B)<Fmp((c,p+1,s-p-1),A,B): conf[(c,p,s)]=conf.get((c,p,s),0)+1
    print("class",cls,": float candidates",cand,"; confirmed (first 60 checked):",conf,flush=True)
