import numpy as np
from mpmath import mp as M, matrix, mpf
M.dps=60
from scipy.linalg import expm, sqrtm
def sym(x,d):
    S=np.zeros((d,d)); S[np.triu_indices(d)]=x; return S+S.T-np.diag(np.diag(S))
x=np.load("hj_d3.npy"); P=expm(sym(x[:6],3)); Q=expm(sym(x[6:],3)); Qih=np.real(sqrtm(np.linalg.inv(Q)))
A0=Qih@P@Qih; al,U=np.linalg.eigh(A0); B0=U.T@Q@U
def F(a,B,l):
    A=matrix(3,3)
    for i in range(3): A[i,i]=a[i]
    return (A*B**l[0]*A*B**l[1]*A*B**l[2]).apply(lambda z:z) if False else sum(((A*B**l[0]*A*B**l[1]*A*B**l[2])[i,i] for i in range(3)))
a=[mpf(float(t)) for t in al]
for (i,j) in [(0,1),(1,2),(0,2)]:
  print("scaling entry",(i,j))
  for s in [1,0.5,0.1,0.0,-0.1,-0.5,-1]:
    B=matrix(B0.tolist()); B[i,j]*=s; B[j,i]*=s
    ev=M.eigsy(B)[0]; r=F(a,B,(2,1,3))/F(a,B,(2,2,2))-1
    print(f"  s={s:5} minEig={float(min(ev)):.3e} tri={float(B[0,1]*B[1,2]*B[2,0]):.3e} ratio={float(r):.4e}")
