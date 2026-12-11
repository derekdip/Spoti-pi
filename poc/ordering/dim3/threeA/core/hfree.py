import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(24)
def parts(Z):
    Y=Z@Z.T@Z; W=Z*Y; T3=np.trace(np.linalg.matrix_power(Z@Z.T,3)); return Y,W,T3
def crude(Z):
    Y,W,T3=parts(Z); return np.sum((np.sum(Z*np.sqrt(W),axis=0))**2)/T3-1
def exact(Z):  # min over h of sum_j (Z^T w)_j^2/h_j, w_i=sqrt((Wh)_i); also check the g-min formula against direct
    Y,W,T3=parts(Z)
    def F(l):
        h=np.exp(l); w=np.sqrt(W@h); return np.sum((Z.T@w)**2/h)/T3-1
    return min(minimize(F,rng.normal(size=2),method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-15}).fun for _ in range(4))
cr=[];ex=[]
for t in range(20000):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.3,3)
    if t%4==0: Z[rng.integers(2),rng.integers(2)]=0
    cr.append(crude(Z))
    if t<1500: ex.append(exact(Z))
cr=np.array(cr);ex=np.array(ex)
print("crude h-free bound: min",cr.min()," frac<0",(cr<-1e-12).mean())
print("exact min over h (should match Lemma H): min",ex.min()," frac<0",(ex<-1e-9).mean())
