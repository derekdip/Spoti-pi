# d=3 SOS certificate for F(l0)-F(l1) >= 0 when A=diag(a)>0, B PSD with offdiag >= 0.
# D = sum_lin c*(nonneg mono or mono*(a_i-a_j)^2 a_k [times minor]) + sum_blocks g * v^T Q v,  Q PSD.
import sympy as sp, itertools, numpy as np, sys, cvxpy as cp
from collections import defaultdict
import scipy.sparse as sps
a=sp.symbols('a1:4'); d1,d2,d3,x,y,z=sp.symbols('d1 d2 d3 x y z'); gens=list(a)+[d1,d2,d3,x,y,z]
B=sp.Matrix([[d1,x,y],[x,d2,z],[y,z,d3]]); A=sp.diag(*a)
def F(l):
    M=sp.eye(3)
    for t in l: M=M*A*B**t
    return sp.expand(M.trace())
l0,l1=eval(sys.argv[1]),eval(sys.argv[2]); nB=sum(l0)
def todict(e):
    return {m:float(c) for m,c in sp.Poly(sp.expand(e),*gens).terms()}
def mul(p,q):
    r=defaultdict(float)
    for m1,c1 in p.items():
        for m2,c2 in q.items(): r[tuple(i+j for i,j in zip(m1,m2))]+=c1*c2
    return r
D=todict(F(l0)-F(l1))
def mono(ea,eb):
    e=[0]*9
    for i in ea: e[i]+=1
    for j in eb: e[3+j]+=1
    return {tuple(e):1.0}
Bmon=lambda k: list(itertools.combinations_with_replacement(range(6),k))
minors=[todict(d1*d2-x**2),todict(d1*d3-y**2),todict(d2*d3-z**2),todict(B.det())]
mdeg=[2,2,2,3]
# --- linear columns
lin=[]
sq=[todict((a[i]-a[j])**2*a[k]) for i in range(3) for j in range(i+1,3) for k in range(3)]
for g,gd in [({(0,)*9:1.0},0)]+list(zip(minors,mdeg)):
    for ea in itertools.combinations_with_replacement(range(3),3):
        for eb in Bmon(nB-gd): lin.append(mul(g,mono(ea,eb)))
    for q in sq:
        for eb in Bmon(nB-gd): lin.append(mul(g,mul(q,mono((),eb))))
# --- SDP blocks: multiplier a_k * h, h in {B-monomials of even-complement degree, minors}, v = a_i * Bmon(k)
blocks=[]
HD=eval(sys.argv[3]) if len(sys.argv)>3 else (0,2)
for kk in range(3):
    for hd in [h for h in range(0,nB+1) if h in HD]:
        if (nB-hd)%2: continue
        vk=(nB-hd)//2
        hs=[(mono((),eb),) for eb in Bmon(hd)]
        hs+= [(minors[i],) for i in range(4) if mdeg[i]==hd]
        for (h,) in hs:
            g=mul(mono((kk,),()),h)
            v=[mono((i,),eb) for i in range(3) for eb in Bmon(vk)]
            if len(v)>200: continue
            blocks.append((g,v))
print("linear cols",len(lin),"blocks",len(blocks),"max block",max(len(v) for g,v in blocks),flush=True)
keys={}
def K(m):
    if m not in keys: keys[m]=len(keys)
    return keys[m]
for m in D: K(m)
rows=[];cols=[];vals=[]
for j,p in enumerate(lin):
    for m,c in p.items(): rows.append(K(m)); cols.append(j); vals.append(c)
c=cp.Variable(len(lin),nonneg=True)
exprs=[]; Qs=[]
blockmats=[]
for g,v in blocks:
    n=len(v); r2=[];c2=[];v2=[]
    for i in range(n):
        for j in range(n):
            p=mul(g,mul(v[i],v[j]))
            for m,cf in p.items(): r2.append(K(m)); c2.append(i*n+j); v2.append(cf)
    blockmats.append((n,r2,c2,v2))
M=len(keys)
Lin=sps.csr_matrix((vals,(rows,cols)),shape=(M,len(lin)))
expr=Lin@c
for (n,r2,c2,v2) in blockmats:
    Q=cp.Variable((n,n),PSD=True); Qs.append(Q)
    Mat=sps.csr_matrix((v2,(r2,c2)),shape=(M,n*n)); expr=expr+Mat@cp.vec(Q,order='C')
tgt=np.zeros(M)
for m,cf in D.items(): tgt[keys[m]]=cf
s=cp.Variable(M); pr=cp.Problem(cp.Minimize(cp.norm1(s)),[expr+s==tgt])
pr.solve(solver='SCS',max_iters=60000,eps_abs=1e-8,eps_rel=1e-8,verbose=False)
print(l0,">=",l1,"status",pr.status,"residual",pr.value, "scale",np.abs(tgt).sum())
