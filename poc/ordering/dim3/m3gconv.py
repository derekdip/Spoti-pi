"""Class a, g(t)=tr(A B^t A B^{s-t} A B^c): convexity in real t, for fixed c>=1 vs c=0 (and c in (0,1))."""
import numpy as np
rng=np.random.default_rng(9)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
res={}
pairs=0
while pairs<2000:
    d=rng.integers(3,5); sc=rng.uniform(1,4); A=randpd(d,sc); B=randpd(d,sc)
    w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U; s_=np.sign(B[0]); s_[s_==0]=1; B=B*np.outer(s_,s_)
    if (B<0).any(): continue
    pairs+=1; bw,BU=np.linalg.eigh(B); x=np.log(bw); M=BU.T@A@BU
    Bp=lambda t: np.diag(np.exp(t*x))
    for c in (0,0.5,1,2,3):
        s=rng.uniform(2,10); P=M@Bp(c)@M
        gs=[np.trace(P@Bp(t)@M@Bp(s-t)) for t in np.linspace(0,s,41)]
        g=np.array(gs); dd=g[2:]+g[:-2]-2*g[1:-1]
        key=c; res.setdefault(key,[0,0]); res[key][1]+=1
        if (dd< -1e-9*g.max()).any(): res[key][0]+=1
print("class a: g non-convex on [0,s] (fraction of pairs) by fixed c:",{k:f"{v[0]}/{v[1]}" for k,v in res.items()})
