# For theta=2*pi*p/q (lowest terms, 1<=p<q): min over j of |tr(K^j AB)|/tr(AB), computed with actual matrices.
import numpy as np, math
from math import gcd
lam,pp=1.7,0.9
worst={}
for q in range(2,13):
  for p in range(1,q):
    if gcd(p,q)!=1: continue
    th=2*math.pi*p/q; mu=2-2*math.cos(th/2)
    r=math.sqrt(4-mu)/(lam-1/lam); qq=(1+r*r)/pp
    A=np.diag([lam,1/lam]); B=np.array([[pp,r],[r,qq]]); K=np.linalg.inv(A)@np.linalg.inv(B)@A@B
    M=np.eye(2); best=9; bj=None
    for j in range(0,2*q+1):
        v=abs(np.trace(M@A@B))/np.trace(A@B)
        if v<best-1e-12: best,bj=v,j
        M=M@K
    ok=(best>=1-1e-9)
    if ok!=(p==1): print("MISMATCH",p,q,best)
    worst[(p,q)]=(round(best,4),bj)
print("checked all p/q, q<=12: min ratio>=1 exactly when p==1" )
print({k:v for k,v in worst.items() if k[1] in (5,7)})
