# Necessary-condition LP: exist mu>=0, c,d>=0 (coeffs on monomials of Y entries) with
#   R = gap*h - mu*disc - e2*sum c_m m(Y) - e3*sum d_m m(Y) >= 0  on sampled nonneg Y
import numpy as np, itertools, sys
from scipy.optimize import linprog
rng=np.random.default_rng(2)
def samp(n):
    out=[]
    while len(out)<n:
        Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,3)
        k=rng.integers(0,4)
        for _ in range(k): Y[rng.integers(3),rng.integers(3)]=0
        out.append(Y/np.linalg.norm(Y))
    return out
def feats(Y):
    e1=np.trace(Y); e2=(e1**2-np.trace(Y@Y))/2; e3=np.linalg.det(Y)
    disc=18*e1*e2*e3-4*e1**3*e3+e1**2*e2**2-4*e2**3-27*e3**2
    gap=np.trace(Y.T@Y.T@Y)-np.trace(Y@Y@Y)
    return e1,e2,e3,disc,gap
v=lambda Y:Y.ravel()
M4=list(itertools.combinations_with_replacement(range(9),4))
M3=list(itertools.combinations_with_replacement(range(9),3))
mono=lambda y,M:np.array([np.prod(y[list(m)]) for m in M])
S=samp(int(sys.argv[1]) if len(sys.argv)>1 else 8000)
for hname,hf in [("trY^3",lambda Y,e1:e1**3),("sum^3",lambda Y,e1:Y.sum()**3),("trY*sum^2",lambda Y,e1:e1*Y.sum()**2)]:
    A=[];b=[]
    for Y in S:
        e1,e2,e3,disc,gap=feats(Y); y=v(Y)
        # constraint: mu*disc + e2*c.m4 + e3*d.m3 - t <= gap*h   ; maximize t? use t as slack: want min margin >=0
        A.append(np.concatenate([[disc],e2*mono(y,M4),e3*mono(y,M3),[1.0]])); b.append(gap*hf(Y,e1))
    A=np.array(A);b=np.array(b); n=A.shape[1]
    # maximize t s.t. A x <= b, x>=0 except t free; bound coeffs <= 1e3
    c=np.zeros(n);c[-1]=-1
    bnds=[(0,1e3)]*(n-1)+[(None,1)]
    r=linprog(c,A_ub=A,b_ub=b,bounds=bnds,method="highs")
    print(hname,r.status,"best margin t =",-r.fun if r.status==0 else None,"mu=",r.x[0] if r.status==0 else None,flush=True)
