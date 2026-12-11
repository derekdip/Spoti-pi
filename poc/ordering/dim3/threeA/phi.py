"""Phi(rho) = <[E, Y E^rho Y], [E, Y]>_HS = 2 tr(Y E^rho Y^2 E^2) - 2 tr(Y E^rho Y E Y E).
(1) sanity: identity F(c,p,q)-F(c,h,h) = Phi(rho)/2 with Y=B^{p/2}AB^{p/2}, E=B^u.
(2) sign of Phi at rho in [0,2] for general PD (Y,E) and for class a (A diag, B>=0; Y,E built as above)."""
import numpy as np
from scipy.linalg import fractional_matrix_power as fmp
rng=np.random.default_rng(2)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def mpow(B,t):
    w,V=np.linalg.eigh(B); return V@np.diag(w**t)@V.T
def Phi(Y,E,rho):
    Er=mpow(E,rho); return 2*np.trace(Y@Er@Y@Y@E@E)-2*np.trace(Y@Er@Y@E@Y@E)
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@mpow(B,t)
    return np.trace(P)
# (1) identity check
A=np.diag(np.exp(rng.normal(size=3))); B=randpd(3,1.)
for (p,r,t) in [(1,1,2),(2,1,0),(0,1,3),(1,0,2)]:
    c=p+r; q=p+r+t; h=(p+q)/2; u=(r+t)/2
    Y=mpow(B,p/2)@A@mpow(B,p/2); E=mpow(B,u)
    print("identity",(p,r,t), F((c,p,q),A,B)-F((c,h,h),A,B), Phi(Y,E,r/u)/2 if u>0 else 0)
rhos=[0,.25,.5,.75,1,1.25,1.5,1.75,2]
for cls in ('general','class a'):
    bad={r:0 for r in rhos}; tot=0
    while tot<4000:
        d=rng.integers(3,6); sc=rng.uniform(.5,3); A=randpd(d,sc); B=randpd(d,sc)
        w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U; s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if cls=='class a' and (B<0).any(): continue
        tot+=1; u=rng.integers(1,4)
        Y=A; E=mpow(B,u)   # p=0 core case (Y=A diagonal, E=B^u entrywise >=0 for integer u)
        for r_ in rhos:
            v=Phi(Y,E,r_); sc_=abs(2*np.trace(Y@mpow(E,r_)@Y@Y@E@E))
            if v< -1e-10*sc_: bad[r_]+=1
    print(cls,"Phi<0 counts by rho (p=0 core, E=B^u):",bad)
