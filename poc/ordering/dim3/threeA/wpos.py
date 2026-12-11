"""Is W = B^p C B^p C^T B^p (C=[B^e,A]) entrywise >= 0 in class a?  If yes, F(c,p,q)-F(c,h,h) = <W, A B^(c-p)> >= 0
for every c >= p, since A B^(c-p) >= 0 entrywise.  Also test the weaker <W, A B^m> >= 0 for m=1..4 directly."""
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def classa(d,sc):
    while True:
        A=randpd(d,sc); B=randpd(d,sc); w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
        s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B>=0).all(): return A/A.max(), B/np.linalg.eigvalsh(B).max()
for (p,q) in [(1,3),(1,5),(2,4),(2,6),(1,2),(1,4),(3,5)]:
    neg=0; N=3000; worst=0
    for _ in range(N):
        A,B=classa(rng.integers(3,6),rng.uniform(.5,4)); lam,V=np.linalg.eigh(B); lam=np.clip(lam,0,None)
        P=lambda t: V@np.diag(lam**t)@V.T
        C=P((q-p)/2)@A-A@P((q-p)/2); W=P(p)@C@P(p)@C.T@P(p)
        m=W.min()/np.abs(W).max(); worst=min(worst,m)
        if m< -1e-10: neg+=1
    print(f"(p,q)=({p},{q}): W has a negative entry in {neg}/{N}; worst relative {worst:.3e}",flush=True)
