"""DNN-dual certificate test.  F(c,p,q)-F(c,h,h) = tr(Z R), Z = sym(W A), W = K K^T, K = B^p C B^(p/2),
C = [B^e, A], e=(q-p)/2, R = B^(c-p).  For integer c-p, R is doubly nonnegative (PSD and >=0) in class a.
If Z lies in PSD + NONNEG (the dual of the DNN cone), the inequality follows for EVERY integer c >= p.
Test: min tr(Z R) over DNN R with tr R = 1 (SDP)."""
import numpy as np, cvxpy as cp, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 7)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def mpow(B,t):
    w,V=np.linalg.eigh(B); return V@np.diag(np.clip(w,0,None)**t)@V.T
def classa(d,sc):
    while True:
        A=randpd(d,sc); B=randpd(d,sc); w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
        s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B>=0).all(): return A/np.abs(A).max(), B/np.linalg.eigvalsh(B).max()
def mindnn(Z):
    d=len(Z); R=cp.Variable((d,d),PSD=True)
    pr=cp.Problem(cp.Minimize(cp.trace(Z@R)),[R>=0,cp.trace(R)==1]); pr.solve(solver='CLARABEL')
    return pr.value
cases=[(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(1,5),(2,4),(2,5),(0,6),(3,6)]
for (p,q) in cases:
    bad=0; worst=np.inf; n=0
    for t in range(150):
        d=rng.integers(3,6); A,B=classa(d,rng.uniform(.5,3)); e=(q-p)/2
        C=mpow(B,e)@A-A@mpow(B,e); K=mpow(B,p)@C@mpow(B,p/2); W=K@K.T
        Z=(W@A+A@W)/2; Z/=np.abs(Z).max()+1e-300
        v=mindnn(Z); n+=1; worst=min(worst,v)
        if v< -1e-7: bad+=1
    print(f"(p,q)=({p},{q}): Z not in PSD+NN in {bad}/{n}, worst min {worst:.3e}",flush=True)
