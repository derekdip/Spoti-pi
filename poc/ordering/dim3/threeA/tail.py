"""w_j = (A Gamma A)_jj in E's eigenbasis, Gamma=[E,[E,A]], E=B^u.  G(rho)=1/2 sum_j w_j eps_j^rho.
Check: (i) tail sums from the top W_k = sum_{j>=k (eps desc)} w_j >= 0;  (ii) G(rho) sign on rho in [-2,6]."""
import numpy as np
rng=np.random.default_rng(3)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
rhos=np.linspace(-2,6,33)
for cls in ('class a','general'):
    tailbad=0; Gbad=np.zeros(len(rhos),int); tot=0
    while tot<20000:
        d=rng.integers(3,6); sc=rng.uniform(.5,4); A=randpd(d,sc); B=randpd(d,sc)
        w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U; s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        isa=(B>=0).all()
        if (cls=='class a')!=isa: continue
        tot+=1; u=rng.integers(1,4); E=np.linalg.matrix_power(B,u)
        ev,V=np.linalg.eigh(E); o=np.argsort(-ev); ev=ev[o]; V=V[:,o]
        if ev.min()<=0: continue
        G=E@E@A-2*E@A@E+A@E@E; Z=A@G@A; wj=np.einsum('ij,ik,kj->j',V,Z,V)
        scale=np.abs(wj).sum()*ev.max()**0+1e-300
        if (np.cumsum(wj)< -1e-9*scale).any(): tailbad+=1
        for i,r in enumerate(rhos):
            g=(wj*ev**r).sum()
            if g< -1e-9*np.abs(wj*ev**r).sum(): Gbad[i]+=1
    print(cls,": tail-sum violations",tailbad,"/",tot)
    print("   G(rho)<0 counts:",dict(zip(np.round(rhos,2),Gbad)))
