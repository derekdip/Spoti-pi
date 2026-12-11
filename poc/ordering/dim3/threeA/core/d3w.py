import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(1)
def mp(B,k): return np.linalg.matrix_power(B,k)
def F(A,B,l): return np.trace(A@mp(B,l[0])@A@mp(B,l[1])@A@mp(B,l[2]))
worst=1e9; bad=0; N=200000
for t in range(N):
    a=np.exp(rng.normal(size=3)*rng.uniform(0,3)); A=np.diag(a)
    M=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.5,4) if t%2 else np.abs(rng.normal(size=(3,3)))
    B=M@M.T if t%3 else (lambda X:(X+X.T)/2+ 0*X)(M)
    ev=np.linalg.eigvalsh(B)
    if ev[0]<=0: B=B+(1e-9-ev[0])*np.eye(3)  # keep entries nonneg (adds to diagonal)
    Bh=sl.sqrtm(B).real; Z=Bh@A@Bh; E=B
    C=Z@E-E@Z; w=np.array([C[2,1],C[0,2],C[1,0]])
    S=(Z@E+E@Z)/2; D=F(A,B,(2,1,3))-F(A,B,(2,2,2))
    D2=w@w*np.trace(S)-w@S@w
    if t<3: print("identity check",D,D2)
    lam=np.linalg.eigvalsh(S); r=(lam[0]+lam[1])/np.abs(lam).sum()
    if r<0: bad+=1
    worst=min(worst,r)
print("fraction with lam1+lam2<0 :",bad/N,"worst normalized",worst)
