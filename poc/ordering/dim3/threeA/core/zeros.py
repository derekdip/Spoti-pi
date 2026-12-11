import sympy as sp, numpy as np
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',positive=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
pt={v:1 for v in V}
g=[sp.diff(D,v).subs(pt) for v in V]; print("grad at 1:",g)
H=np.array([[float(sp.diff(D,u,v).subs(pt)) for v in V] for u in V])
w,U=np.linalg.eigh(H); print("Hessian eigs:",np.round(w,4))
for k in np.where(abs(w)<1e-9)[0]: print("null:",np.round(U[:,k],3))
