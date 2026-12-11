# per-B: D(a) == sum_k a_k * x^T Q_k x  (x = a, Q_k PSD, Q_k 1 = 0)  [+ optional Schur terms]
import numpy as np, itertools, sys, cvxpy as cp
d=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); N=int(sys.argv[3]); schur=len(sys.argv)>4
def mp(B,k): return np.linalg.matrix_power(B,k)
def tensor(B):
    T=np.zeros((d,d,d))
    for l,sg in (((2,1,3),1),((2,2,2),-1)):
        P=[mp(B,t) for t in l]; T+=sg*np.einsum('ij,jk,ki->ijk',P[0],P[1],P[2])
    # full symmetrization
    return sum(np.transpose(T,p) for p in itertools.permutations(range(3)))/6
fail=0
for t in range(N):
    M_=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,4)
    B=M_@M_.T if t%2 else M_@np.diag(rng.exponential(size=d))@M_.T
    B/=np.trace(B); T=tensor(B); T/=np.abs(T).max()
    Q=[cp.Variable((d,d),PSD=True) for k in range(d)]
    cons=[q@np.ones(d)==0 for q in Q]
    # sym tensor of sum_k a_k Q_k: S[i,j,k] = (Q_k[i,j]+Q_i[j,k]+Q_j[k,i])/3
    S=[[[None]*d for _ in range(d)] for _ in range(d)]
    lam=cp.Variable(max(1,len(list(itertools.combinations(range(d),3)))),nonneg=True)
    trip=list(itertools.combinations(range(d),3))
    def schurT(i,j,k):
        W=np.zeros((d,d,d))
        for x,y,z in ((i,j,k),(j,k,i),(k,i,j)):
            for m,cf in (((x,x,x),1),((x,x,y),-1),((x,x,z),-1),((x,y,z),1)):
                n=len(set(itertools.permutations(m)))
                for p in set(itertools.permutations(m)): W[p]+=cf/n
        return W
    SW=[schurT(*tr) for tr in trip]
    for i,j,k in itertools.product(range(d),repeat=3):
        e=(Q[k][i,j]+Q[i][j,k]+Q[j][k,i])/3
        if schur: e=e+sum(lam[m]*SW[m][i,j,k] for m in range(len(trip)))
        cons.append(e==T[i,j,k])
    pr=cp.Problem(cp.Minimize(0),cons); pr.solve(solver='CLARABEL')
    if pr.status not in ('optimal','optimal_inaccurate'):
        fail+=1
        if fail<=1: print("infeasible",pr.status,"\n",np.round(B,4))
print("d",d,"schur",schur,"infeasible",fail,"/",N)
