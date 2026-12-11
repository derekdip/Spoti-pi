import sympy as sp, numpy as np, cvxpy as cp, sys
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',nonnegative=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
terms=sp.Poly(D,*V).terms()
pos=[(np.array(m,float),float(c)) for m,c in terms if c>0]; neg=[(np.array(m,float),float(-c)) for m,c in terms if c<0]
P=np.array([e for e,_ in pos]); cpos=np.array([c for _,c in pos])
cons=[]; Cs=[]
for (m,c) in neg:
    Ci=cp.Variable(len(pos),nonneg=True); nu=cp.Variable(len(pos),nonneg=True); Cs.append(Ci)
    cons+=[ (P-m).T@nu==0, cp.sum(cp.rel_entr(nu,Ci))-cp.sum(nu) <= -c ]
cons.append(sum(Cs)<=cpos)
pr=cp.Problem(cp.Minimize(0),cons); pr.solve(solver=cp.CLARABEL)
print("SAGE certificate:",pr.status)
if pr.status=="optimal":
    used=sum(C.value for C in Cs); print("max fraction of a positive coefficient used:",(used/cpos).max())
    np.save("sage_alloc.npy",np.array([C.value for C in Cs]))
