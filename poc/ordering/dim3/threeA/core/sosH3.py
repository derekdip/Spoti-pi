import sympy as sp, numpy as np, cvxpy as cp, time, collections
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',nonnegative=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
target={tuple(2*np.array(m)):float(c) for m,c in sp.Poly(D,*V).terms()}
B=np.load("sosH_basis.npy")
cls=collections.defaultdict(list)
for e in B: cls[tuple(e%2)].append(e)
print("classes",len(cls),"max block",max(len(v) for v in cls.values()))
coef=collections.defaultdict(list); blocks=[]
for c,mons in cls.items():
    n=len(mons); Q=cp.Variable((n,n),symmetric=True); blocks.append(Q)
    for i in range(n):
        for j in range(i,n):
            s=tuple(mons[i]+mons[j]); coef[s].append(Q[i,j]*(1 if i==j else 2))
cons=[Q>>0 for Q in blocks]
allkeys=set(coef)|set(target)
missing=[k for k in target if k not in coef]; print("target monomials not representable:",len(missing))
keys=[k for k in allkeys if k in coef]; r=cp.Variable(len(keys))
cons+=[cp.sum(cp.hstack(coef[k]))-target.get(k,0.0)==r[i] for i,k in enumerate(keys)]
print('scale (sum|coef|)',sum(abs(v) for v in target.values()))
t=time.time(); pr=cp.Problem(cp.Minimize(cp.norm1(r)),cons); pr.solve(solver=cp.CLARABEL)
print("SOS L1 residual:",pr.value,pr.status,"time %.1f"%(time.time()-t))
