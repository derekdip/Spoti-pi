# d=3 SDP: D = sum_{a,b} p_a n_b * v^T Q_ab v  (v = bilinear monomials p_c n_d) + LP columns (monomial * minors)  ; L1 residual
import sympy as sp, itertools, numpy as np, cvxpy as cp, scipy.sparse as sps
pv=sp.symbols('p11 p22 p33 p12 p13 p23'); nv=sp.symbols('n11 n22 n33 n12 n13 n23')
def mat(v): return sp.Matrix([[v[0],v[3],v[4]],[v[3],v[1],v[5]],[v[4],v[5],v[2]]])
P=mat(pv); N=mat(nv); allv=list(pv)+list(nv)
D=sp.expand((P*N*P*P*N*N).trace()-(P*N*P*N*P*N).trace()); PD=sp.Poly(D,*allv).as_dict()
def pol(e): return sp.Poly(sp.expand(e),*allv).as_dict()
def ex(ip=(),inn=()):
    e=[0]*12
    for t in ip: e[t]+=1
    for t in inn: e[6+t]+=1
    return tuple(e)
keys={}
def K(t):
    if t not in keys: keys[t]=len(keys)
    return keys[t]
for t in PD: K(t)
vb=[ex((c,),(d,)) for c in range(6) for d in range(6)]
nb=len(vb)
blocks=[]
for a in range(6):
    for b in range(6):
        m=ex((a,),(b,)); ent=[]
        for i in range(nb):
            for j in range(nb):
                ent.append((K(tuple(x+y+z for x,y,z in zip(m,vb[i],vb[j]))),i*nb+j,1.0))
        blocks.append(ent)
# LP: monomials * {1, minors, dets}
gens=[({ex():1},(0,0))]
for M,o in ((P,0),(N,1)):
    for i,j in itertools.combinations(range(3),2): gens.append((pol(M[i,i]*M[j,j]-M[i,j]**2),(2,0) if o==0 else (0,2)))
    gens.append((pol(M.det()),(3,0) if o==0 else (0,3)))
rows=[];cols=[];vals=[];col=0
for g,(gp,gn) in gens:
    for cp_ in itertools.combinations_with_replacement(range(6),3-gp):
        for cn in itertools.combinations_with_replacement(range(6),3-gn):
            mo=ex(cp_,cn)
            for e,c in g.items(): rows.append(K(tuple(x+y for x,y in zip(e,mo)))); cols.append(col); vals.append(float(c))
            col+=1
M_=len(keys)
lam=cp.Variable(col,nonneg=True); expr=sps.csr_matrix((vals,(rows,cols)),shape=(M_,col))@lam
for ent in blocks:
    Q=cp.Variable((nb,nb),PSD=True); r,c,v=zip(*ent)
    expr=expr+sps.csr_matrix((v,(r,c)),shape=(M_,nb*nb))@cp.vec(Q,order='C')
tgt=np.zeros(M_)
for t,c in PD.items(): tgt[keys[t]]=float(c)
s=cp.Variable(M_); pr=cp.Problem(cp.Minimize(cp.norm1(s)),[expr+s==tgt]); pr.solve(solver='SCS',max_iters=20000,eps_abs=1e-9,eps_rel=1e-9)
print("keys",M_,"status",pr.status,"residual",pr.value,"scale",np.abs(tgt).sum())
