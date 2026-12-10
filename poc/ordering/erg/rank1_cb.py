"""Rank-one limit of the local inequality (Prop. star), exact identity by Cauchy--Binet.
For P = u v^T:
  tr(P AB Q BA) tr(P BA Q AB) - tr(P BA Q BA) tr(P AB Q AB)
     = det(Q) * det[BA u, AB u] * det[(AB)^T v, (BA)^T v]
In the normal form (lambda>1) both 2x2 determinants equal
  -r(lambda^2-1)/(lambda^2 p) * F,  F(u)=lambda^2p^2u1^2+(lambda^2+1)p r u1u2+(1+r^2)u2^2,
(sympy, below), and F>0 on the closed positive quadrant minus 0. So for u,v>=0 nonzero the
rank-one gain is (4-mu) det(Q) F(u)F(v)/(lambda p)^2 > 0, for EVERY crossing pair (mu<4).
(For 0<mu<4 the form is definite on all of R^2; for mu<=0 it is not, but it keeps its sign
on the positive quadrant, which is all that is needed.)
Check: random crossing pairs, random words Q, random u,v in the positive quadrant."""
import numpy as np, itertools
rng=np.random.default_rng(1)
def pair():
    while True:
        l=np.exp(rng.uniform(0.05,2)); p=np.exp(rng.uniform(-1.5,1.5)); r=np.exp(rng.uniform(-2,1.5))
        A=np.diag([l,1/l]); B=np.array([[p,r],[r,(1+r*r)/p]])
        x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
        if mu<4: return A,B,mu
det=np.linalg.det; minpos=np.inf; worst=0; minform=np.inf
for t in range(20000):
    A,B,mu=pair(); AB,BA=A@B,B@A
    Q=np.eye(2)
    for c in rng.integers(0,2,rng.integers(0,8)): Q=Q@(A if c else B)
    u=np.abs(rng.normal(size=2)); v=np.abs(rng.normal(size=2)); P=np.outer(u,v)
    T=lambda X,Y: np.trace(P@X@Q@Y)
    lhs=T(AB,BA)*T(BA,AB)-T(BA,BA)*T(AB,AB)
    fu=det(np.column_stack([BA@u,AB@u])); fv=det(np.column_stack([AB.T@v,BA.T@v]))
    rhs=det(Q)*fu*fv
    scale=abs(T(AB,BA)*T(BA,AB))+abs(T(BA,BA)*T(AB,AB))
    worst=max(worst,abs(lhs-rhs)/scale); minpos=min(minpos,lhs/scale)
    l,p,r=A[0,0],B[0,0],B[0,1]
    F=lambda w: l*l*p*p*w[0]**2+(l*l+1)*p*r*w[0]*w[1]+(1+r*r)*w[1]**2
    k=-r*(l*l-1)/(l*l*p)
    minform=max(abs(fu-k*F(u))/abs(k*F(u)),abs(fv-k*F(v))/abs(k*F(v)),0 if minform==np.inf else minform)
print("max rel error of identity (vs term scale):",worst)
print("max rel error of the closed form for the determinants:",minform)
print("min normalized gain (expect >0):",minpos)

import sympy as sp
L,p_,r_,u1,u2=sp.symbols('lambda p r u1 u2',positive=True)
A_=sp.diag(L,1/L); B_=sp.Matrix([[p_,r_],[r_,(1+r_**2)/p_]]); w=sp.Matrix([u1,u2])
print("sympy det[BA u, AB u] =",sp.factor(sp.Matrix.hstack(B_*A_*w,A_*B_*w).det()))
print("sympy det[(AB)^T v,(BA)^T v] =",sp.factor(sp.Matrix.hstack((A_*B_).T*w,(B_*A_).T*w).det()))
