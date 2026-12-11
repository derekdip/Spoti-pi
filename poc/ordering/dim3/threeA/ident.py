"""(1) Identity: F(c,p,q)-F(c,h,h) = <W,J>, W=B^p C B^p C^T B^p, C=[B^e,A], e=(q-p)/2, J=sym(A B^(c-p)).
(2) Corollaries for GENERAL PD pairs (hard matrix-log generator, 60-digit recheck of candidates):
    c=p:  F(c,c,q) >= F(c,h,h);   q=c:  F(c,p,c) >= F(c,h,h)."""
import numpy as np, mpmath as mp
mp.mp.dps=60
rng=np.random.default_rng(4)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def mpow(B,t):
    w,V=np.linalg.eigh(B); return V@np.diag(np.abs(w)**t)@V.T
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@mpow(B,t)
    return np.trace(P)
A=randpd(4,1); B=randpd(4,1)
for (c,p,q) in [(3,1,4),(2,0,5),(4,2,6),(5,1,2),(2,1,6)]:
    h=(p+q)/2; e=(q-p)/2; C=mpow(B,e)@A-A@mpow(B,e)
    W=mpow(B,p)@C@mpow(B,p)@C.T@mpow(B,p); J=(A@mpow(B,c-p)+mpow(B,c-p)@A)/2
    print("identity",(c,p,q),F((c,p,q),A,B)-F((c,h,h),A,B),np.sum(W*J))
def Fmp(l,A,B):
    Am=mp.matrix(A.tolist()); Bm=mp.matrix(B.tolist()); R=mp.eye(len(A))
    for t in l:
        R=R*Am
        for _ in range(t): R=R*Bm
    return sum(R[i,i] for i in range(len(A)))
cases=[]
for c in range(1,6):
    for q in range(c,c+7):
        if (c+q)%2==0: cases.append(('c=p',(c,c,q),(c,(c+q)//2,(c+q)//2)))
    for p in range(0,c):
        if (p+c)%2==0: cases.append(('q=c',(c,p,c),(c,(p+c)//2,(p+c)//2)))
cand=0; conf=0
for t in range(20000):
    d=rng.integers(3,5); sc=rng.uniform(1,4); A=randpd(d,sc); B=randpd(d,sc)
    for kind,l1,l2 in cases:
        f1=F(l1,A,B); f2=F(l2,A,B)
        if f1<f2*(1-1e-9):
            cand+=1
            if Fmp(l1,A,B)<Fmp(l2,A,B)*(1-mp.mpf('1e-40')): conf+=1; print("CONFIRMED violation",kind,l1,l2)
print("general PD: float candidates",cand,"confirmed",conf,"over 20000 pairs x",len(cases),"cases")
