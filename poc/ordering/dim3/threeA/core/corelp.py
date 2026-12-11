# d=3 LP certificate for tr(PNP^2N^2)-tr((PN)^3) >= 0, P,N DNN.  Bi-homogeneous (3,3).
# columns: monomial(P,N) * g, g in {1, 2x2 principal minors of P/N, det P, det N, cross squares (x_a y_b - x_b y_a)^2 for pairs of P-entries/N-entries,
#          (p_a n_b - p_b n_a)^2 mixed}
import sympy as sp, itertools, numpy as np, sys
from scipy.optimize import linprog
import scipy.sparse as sps
pv=sp.symbols('p11 p22 p33 p12 p13 p23'); nv=sp.symbols('n11 n22 n33 n12 n13 n23')
def mat(v): return sp.Matrix([[v[0],v[3],v[4]],[v[3],v[1],v[5]],[v[4],v[5],v[2]]])
P=mat(pv); N=mat(nv)
D=sp.expand((P*N*P*P*N*N).trace()-(P*N*P*N*P*N).trace())
allv=list(pv)+list(nv)
PD=sp.Poly(D,*allv).as_dict()
def bideg(e): return (sum(e[:6]),sum(e[6:]))
def pol(e): return sp.Poly(sp.expand(e),*allv).as_dict()
gens=[]
gens.append(({tuple([0]*12):1},(0,0)))
for M,(o) in ((P,0),(N,1)):
    for i,j in itertools.combinations(range(3),2):
        g=pol(M[i,i]*M[j,j]-M[i,j]**2); gens.append((g,(2,0) if o==0 else (0,2)))
    gens.append((pol(M.det()),(3,0) if o==0 else (0,3)))
mode=sys.argv[1] if len(sys.argv)>1 else "basic"
if mode!="basic":
    ent=lambda M:[M[0,0],M[1,1],M[2,2],M[0,1],M[0,2],M[1,2]]
    for a,b in itertools.combinations(range(6),2):
        x=ent(P); y=ent(N)
        gens.append((pol((x[a]*y[b]-x[b]*y[a])**2),(2,2)))
    # commutator entries squared
    C=P*N-N*P
    for i,j in itertools.combinations(range(3),2): gens.append((pol(C[i,j]**2),(2,2)))
def monos(dp,dn):
    for cp in itertools.combinations_with_replacement(range(6),dp):
        for cn in itertools.combinations_with_replacement(range(6),dn):
            e=[0]*12
            for t in cp: e[t]+=1
            for t in cn: e[6+t]+=1
            yield tuple(e)
keys={}
def K(t):
    if t not in keys: keys[t]=len(keys)
    return keys[t]
for t in PD: K(t)
rows=[];cols=[];vals=[];col=0
for g,(gp,gn) in gens:
    if gp>3 or gn>3: continue
    for mo in monos(3-gp,3-gn):
        for e,c in g.items():
            rows.append(K(tuple(x+y for x,y in zip(e,mo)))); cols.append(col); vals.append(float(c))
        col+=1
Aeq=sps.csr_matrix((vals,(rows,cols)),shape=(len(keys),col)); b=np.zeros(len(keys))
for t,c in PD.items(): b[keys[t]]=float(c)
r=linprog(np.zeros(col),A_eq=Aeq,b_eq=b,bounds=(0,None),method='highs')
print(mode,"cols",col,"status",r.status,r.message[:50])
