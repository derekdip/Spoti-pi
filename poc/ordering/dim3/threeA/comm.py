"""Commuting-DNN certificate, p=0.  G(R)=tr(Z R) with R commuting with E=B^(q/2), i.e. R=V diag(r) V^T (V=eigvecs).
Test min sum_j w_j r_j over r>=0, V diag(r) V^T >= 0 entrywise, sum r = 1  (LP).  w_j = (V^T Z V)_jj.
>=0 means the inequality holds for every DNN R commuting with E (all B^c, c integer)."""
import numpy as np, sys
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 8)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def mpow(B,t):
    w,V=np.linalg.eigh(B); return V@np.diag(np.clip(w,0,None)**t)@V.T
def classa(d,sc):
    while True:
        A=randpd(d,sc); B=randpd(d,sc); w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
        s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B>=0).all(): return A/np.abs(A).max(), B/np.linalg.eigvalsh(B).max()
for q in (1,2,3,4,5,6):
    bad=0; worst=np.inf; N=1500
    for t in range(N):
        d=rng.integers(3,7); A,B=classa(d,rng.uniform(.5,4))
        E=mpow(B,q/2); C=E@A-A@E; W=C@C.T; Z=(W@A+A@W)/2
        ev,V=np.linalg.eigh(E); w=np.einsum('aj,ab,bj->j',V,Z,V); w/=np.abs(w).max()
        iu=np.triu_indices(d); Aub=-np.array([V[a]*V[b] for a,b in zip(*iu)])
        res=linprog(w,A_ub=Aub,b_ub=np.zeros(len(Aub)),A_eq=np.ones((1,d)),b_eq=[1],bounds=[(0,None)]*d,method='highs')
        v=res.fun; worst=min(worst,v)
        if v< -1e-9: bad+=1
    print(f"q={q}: commuting-DNN cert fails {bad}/{N}, worst {worst:.3e}",flush=True)
