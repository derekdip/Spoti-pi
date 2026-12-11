import numpy as np
rng=np.random.default_rng(4)
D=lambda P,N: np.trace(P@N@P@P@N@N)-np.trace(np.linalg.matrix_power(P@N,3))
for lab,rk in (("P rank2",'P'),("N rank2",'N')):
    mn=np.inf
    for t in range(100000):
        X=rng.normal(size=(3,3)); Y=rng.normal(size=(3,3))*np.exp(rng.normal(size=(3,3))*2)
        P=X@X.T; N=Y@Y.T
        if rk=='P': X[:,2]=0; P=X@X.T
        else: Y[:,2]=0; N=Y@Y.T
        mn=min(mn,D(P,N)/(np.trace(P)*np.trace(N))**3)
    print(lab,"min normalized D over general PSD:",mn)
# face check: A=diag(0,s,t), B PSD (any sign)
mn=np.inf
for t in range(100000):
    Z=rng.normal(size=(3,3))*np.exp(rng.normal(size=(3,3))*2); B=Z@Z.T
    A=np.diag([0,*np.exp(rng.normal(size=2)*4)])
    g=np.trace(A@B@B@A@B@A@B@B@B)-np.trace(np.linalg.matrix_power(A@B@B,3))
    mn=min(mn,g/(np.trace(A)*np.trace(B))**3/np.trace(B)**3)
print("face G min over general PSD B:",mn)
