"""Dual of the commutant-DNN LP: find Lambda>=0 (entrywise, symmetric) with w_j - v_j^T Lambda v_j >= 0.
Inspect: (a) can Lambda be chosen with zero diagonal? (b) is M = Z - Lambda then PSD for the LP-optimal Lambda?
(c) candidate explicit splits."""
import numpy as np
from scipy.optimize import linprog
exec(open('comm3.py').read().split('cases=')[0].replace("int(sys.argv[1]) if len(sys.argv)>1 else 21","5"))
def cand_test(A,B,q):
    lam,V=np.linalg.eigh(B); P=lambda t: V@np.diag(np.clip(lam,0,None)**t)@V.T
    E=P(q/2); Z=A@(E@E@A-2*E@A@E+A@E@E)@A
    pin=lambda M: np.einsum('aj,ab,bj->j',V,M,V)
    w=pin(Z)
    X=A@E@A@E@A; Y=A@E@E@A@A; Y=(Y+Y.T)/2
    off=lambda M: M-np.diag(np.diag(M))
    c1=pin(Z-off(2*Y))            # Lambda = offdiag(AE^2A^2 + A^2E^2A)
    c2=pin(Z)                     # Lambda = 0
    # Lambda = offdiag part of Z where positive
    Zp=np.clip(off(Z),0,None); c3=pin(Z-Zp)
    return w.min()/np.abs(w).max(), c1.min()/np.abs(c1).max(), c3.min()/np.abs(c3).max()
res=[]
for _ in range(3000):
    d=rng.integers(3,7); A,B=classa(d,rng.uniform(.5,4)); q=int(rng.integers(1,5))
    res.append(cand_test(A,B,q))
res=np.array(res)
print("frac negative pinch: Lambda=0:",(res[:,0]<-1e-9).mean()," Lambda=offdiag(2Y):",(res[:,1]<-1e-9).mean(),
      " Lambda=positive offdiag of Z:",(res[:,2]<-1e-9).mean())
