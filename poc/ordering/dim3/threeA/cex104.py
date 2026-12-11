"""Find a general-PD violation of F(1,0,4) >= F(1,2,2) (same generator as sub_mid.py) and evaluate
F(1,1,3) on it, to locate which link of F(1,0,4) >= F(1,1,3) >= F(1,2,2) breaks."""
import numpy as np, mpmath as mp
mp.mp.dps=60
rng=np.random.default_rng(1); d=3
def pd(sc):
    X=rng.normal(size=(d,d))*sc; X=(X+X.T)/2; w,V=np.linalg.eigh(X); return V@np.diag(np.exp(w))@V.T
found=0
for t in range(3_000_000):
    sc=rng.uniform(1,4); A=pd(sc); B=pd(sc)
    w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
    B2=B@B; B3=B2@B; B4=B3@B
    f04=np.trace(A@B@A@A@B4); f22=np.trace(A@B@A@B2@A@B2)
    if f04<f22*(1-1e-9):
        Am=mp.matrix(A.tolist()); Bm=mp.matrix(B.tolist())
        def F(l):
            R=mp.eye(d)
            for k in l:
                R=R*Am
                for _ in range(k): R=R*Bm
            return sum(R[j,j] for j in range(d))
        a,b,c=F((1,0,4)),F((1,1,3)),F((1,2,2))
        if a<c:
            found+=1
            print("trial",t,"F104",mp.nstr(a,15),"F113",mp.nstr(b,15),"F122",mp.nstr(c,15),
                  "| link1 ok" if a>=b else "| link1 FAILS", "| link2 ok" if b>=c else "| link2 FAILS",flush=True)
            if found==1: np.save('cex104.npy',np.stack([A,B]))
            if found>=5: break
print("found",found)
