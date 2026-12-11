import sympy as sp, numpy as np, itertools, cvxpy as cp, time
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',nonnegative=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
terms={tuple(m):float(c) for m,c in sp.Poly(D,*V).terms()}
E=np.array(list(terms.keys()))
print("terms",len(E),"degree",E.sum(1).max())
# lattice points in conv(E): candidate exponents e with 0<=e<=max, sum constraints; test membership by LP
mx=E.max(0); cands=[]
deg_a=E[:,:4].sum(1)[0]; deg_b=E[:,4:].sum(1)[0]
for e in itertools.product(*[range(m+1) for m in mx]):
    e=np.array(e)
    if e[:4].sum()!=deg_a or e[4:].sum()!=deg_b: continue
    r=linprog(np.zeros(len(E)),A_eq=np.vstack([E.T,np.ones(len(E))]),b_eq=np.concatenate([e,[1]]),bounds=(0,None),method='highs')
    if r.status==0: cands.append(e)
cands=np.array(cands); print("lattice points in Newton polytope (= SOS basis in x,y):",len(cands))
np.save("sosH_basis.npy",cands)
