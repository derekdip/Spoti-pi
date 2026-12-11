import sympy as sp, numpy as np, itertools, cvxpy as cp
V=sp.symbols('a11 a12 a21 a22 b11 b12 b21 b22',nonnegative=True)
a11,a12,a21,a22,b11,b12,b21,b22=V
Z=sp.Matrix([[a11*b11,a12*b12],[a21*b21,a22*b22]])
Gp=sp.diag(a11**2+a12**2,a21**2+a22**2); Gn=sp.diag(b11**2+b21**2,b12**2+b22**2)
ZZ=Z*Z.T
D=sp.expand((ZZ*Gp*Z*Gn*Z.T).trace()-(ZZ**3).trace())
terms=sp.Poly(D,*V).terms()
pos=[(np.array(m),float(c)) for m,c in terms if c>0]; neg=[(np.array(m),float(-c)) for m,c in terms if c<0]
print("pos",len(pos),"neg",len(neg))
# pair cover: for each neg m, pairs (k,l) with e_k+e_l=2m
pairs={i:[(k,l) for k in range(len(pos)) for l in range(k+1,len(pos)) if np.array_equal(pos[k][0]+pos[l][0],2*neg[i][0])] for i in range(len(neg))}
print("pairs per negative term:",[len(pairs[i]) for i in range(len(neg))])
# SOCP: allocate s[k,(i,pair)] ; c_k x^ek + c_l x^el >= 2 sqrt(s_k s_l) x^m
alloc=[];cons=[];use=[cp.Constant(0)]*len(pos)
use=[[] for _ in pos]
for i,(m,c) in enumerate(neg):
    tot=[]
    for (k,l) in pairs[i]:
        sk,sl,t=cp.Variable(nonneg=True),cp.Variable(nonneg=True),cp.Variable(nonneg=True)
        cons.append(cp.geo_mean(cp.hstack([sk,sl]))>=t); tot.append(2*t); use[k].append(sk); use[l].append(sl)
    cons.append(cp.sum(cp.hstack(tot))>=c) if tot else cons.append(cp.Constant(0)>=c)
for k,(e,c) in enumerate(pos):
    if use[k]: cons.append(cp.sum(cp.hstack(use[k]))<=c)
pr=cp.Problem(cp.Minimize(0),cons); pr.solve(solver=cp.CLARABEL)
print("pairwise AM-GM certificate:",pr.status)
