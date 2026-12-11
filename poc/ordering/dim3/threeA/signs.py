"""Descartes route: G(rho)=1/2 sum_j w_j eps_j^rho has at most (#sign changes of w, eps sorted) real zeros.
Count sign changes of w (eps descending) in class a vs general; record patterns."""
import numpy as np, collections
rng=np.random.default_rng(5)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
for cls in ('class a','general'):
    cnt=collections.Counter(); pat=collections.Counter(); tot=0
    while tot<20000:
        d=rng.integers(3,6); sc=rng.uniform(.5,4); A=randpd(d,sc); B=randpd(d,sc)
        w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U; s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (cls=='class a')!=(B>=0).all(): continue
        u=rng.integers(1,4); E=np.linalg.matrix_power(B,u)
        ev,V=np.linalg.eigh(E); o=np.argsort(-ev); ev=ev[o]; V=V[:,o]
        if ev.min()<=0 or np.min(-np.diff(ev))<1e-12*ev.max(): continue
        tot+=1
        Gm=E@E@A-2*E@A@E+A@E@E; Z=A@Gm@A; wj=np.einsum('ij,ik,kj->j',V,Z,V)
        tol=1e-10*np.abs(wj).max(); sg=[int(np.sign(x)) for x in wj if abs(x)>tol]
        ch=sum(1 for a,b in zip(sg,sg[1:]) if a!=b); cnt[ch]+=1
        pat[''.join('+' if x>0 else '-' for x in sg)]+=1
    print(cls,"sign changes:",dict(sorted(cnt.items())))
    print("  top patterns:",pat.most_common(8))
