"""Heavy test of the commutant-DNN certificate, general p:
Z = sym(K K^T A), K = B^p C B^(p/2), C = [B^e, A], e=(q-p)/2.  Need tr(Z R) >= 0 for every R = f(B) that is
entrywise >= 0 (and PSD).  LP over eigenvalues r of R.  Matrix-log generator (ill-conditioned) + class-a filter."""
import numpy as np, sys
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 21)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def classa(d,sc):
    while True:
        A=randpd(d,sc); B=randpd(d,sc); w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
        s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B>=0).all(): return A/A.max(), B/np.linalg.eigvalsh(B).max()
cases=[(0,1),(0,2),(0,3),(0,4),(0,6),(1,2),(1,3),(1,5),(2,5)]
N=int(sys.argv[2]) if len(sys.argv)>2 else 3000
for (p,q) in cases:
    bad=0; worst=np.inf
    for _ in range(N):
        d=rng.integers(3,8); A,B=classa(d,rng.uniform(.5,5)); lam,V=np.linalg.eigh(B); lam=np.clip(lam,1e-300,None)
        P=lambda t: V@np.diag(lam**t)@V.T
        C=P((q-p)/2)@A-A@P((q-p)/2); K=P(p)@C@P(p/2); W=K@K.T; Z=(W@A+A@W)/2
        w=np.einsum('aj,ab,bj->j',V,Z,V); m=np.abs(w).max()
        if m==0: continue
        iu=np.triu_indices(d); Aub=-np.array([V[a]*V[b] for a,b in zip(*iu)])
        r=linprog(w/m,A_ub=Aub,b_ub=np.zeros(len(Aub)),A_eq=np.ones((1,d)),b_eq=[1],bounds=[(0,None)]*d,method='highs')
        if r.status!=0: continue
        worst=min(worst,r.fun)
        if r.fun< -1e-8: bad+=1
    print(f"(p,q)=({p},{q}): fails {bad}/{N}, worst {worst:.2e}",flush=True)
