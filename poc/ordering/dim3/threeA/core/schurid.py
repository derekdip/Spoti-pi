# verify gap(Y)=tr(Y^T^2 Y)-tr(Y^3) = (a+b)x^2+(a+c)y^2+(b+c)z^2+xyz for real Schur form, and = 4 tr(S K K^T)
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(0); err=0; n=0
for t in range(20000):
    X=np.abs(rng.normal(size=(3,3))); Z=np.abs(rng.normal(size=(3,3))); Y=(X@X.T)@(Z@Z.T)   # real spectrum
    T,Q=sl.schur(Y,output='real')
    if abs(T[1,0])>1e-9 or abs(T[2,1])>1e-9: continue
    a,b,c=np.diag(T); x,y,z=T[0,1],T[0,2],T[1,2]
    g=np.trace(Y.T@Y.T@Y)-np.trace(Y@Y@Y); S=(Y+Y.T)/2; K=(Y-Y.T)/2
    f=(a+b)*x*x+(a+c)*y*y+(b+c)*z*z+x*y*z; h=4*np.trace(S@K@K.T)
    err=max(err,abs(g-f)/abs(np.trace(Y@Y@Y)),abs(g-h)/abs(np.trace(Y@Y@Y))); n+=1
print("checked",n,"max rel err",err)
