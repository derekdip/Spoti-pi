"""Richer mixed certificate, letters S=A^(1/2) (positive diagonal) and b=B^(1/2).
Rows: nonneg words (even b-runs); S-run Jensen midpoints (even b-runs; log-convexity holds for real A-exponents);
Gram tr(K^T Y K) with Y in {b^k (k even), palindromes with 2 or 4 S's}; Q PSD.  Feasible => proof (class a)."""
import itertools, numpy as np, cvxpy as cp, sys
def canon(w):
    rs=[w[i:]+w[:i] for i in range(len(w))]; rs+=[r[::-1] for r in rs]; return min(rs)
def words(nS,nb):
    return [''.join('b' if i in pos else 'S' for i in range(nS+nb)) for pos in itertools.combinations(range(nS+nb),nb)]
def F(l): return 'SS'+'bb'*l[0]+'SS'+'bb'*l[1]+'SS'+'bb'*l[2]
def evenb(c):
    if 'S' not in c: return len(c)%2==0
    i=c.index('S'); r=c[i:]+c[:i]; return all(len(x)%2==0 for x in r.split('S'))
def vec2word(v): return ''.join('S'*k+'bb' for k in v)
def palins(nS,nb):   # palindromic words (as strings) with nS S's, nb b's
    out=set()
    for w in words(nS,nb):
        if w==w[::-1]: out.add(w)
    return sorted(out)
def solve(big,small,maxblock=200,verbose=True):
    n=sum(big); nb=2*n; nS=6
    cls=sorted({canon(w) for w in words(nS,nb)}); idx={w:i for i,w in enumerate(cls)}; m=len(cls)
    tgt=np.zeros(m); tgt[idx[canon(F(big))]]+=1; tgt[idx[canon(F(small))]]-=1
    good=[w for w in cls if evenb(w)]
    Mc=np.zeros((m,len(good)))
    for k,w in enumerate(good): Mc[idx[w],k]=1
    c=cp.Variable(len(good),nonneg=True); expr=Mc@c
    R=[r for r in itertools.product(range(7),repeat=n) if sum(r)==nS]; Rs=set(R); rows=set()
    for r in R:
        for r1 in R:
            if r1>=r: continue
            r2=tuple(2*a-b for a,b in zip(r,r1))
            if min(r2)>=0 and r2 in Rs:
                key=(idx[canon(vec2word(r))],idx[canon(vec2word(r1))],idx[canon(vec2word(r2))])
                if not(key[0]==key[1]==key[2]): rows.add(key)
    J=np.zeros((m,len(rows)))
    for t,(a,b1,b2) in enumerate(rows): J[a,t]-=2; J[b1,t]+=1; J[b2,t]+=1
    mu=cp.Variable(len(rows),nonneg=True); expr=expr+J@mu
    nblk=0
    for yS in (0,2,4):
        for yb in range(0,nb+1):
            if (nb-yb)%2: continue
            Ys=['b'*yb] if yS==0 else palins(yS,yb)
            for Y in Ys:
                Ks=words((nS-yS)//2,(nb-yb)//2)
                if len(Ks)>maxblock or not Ks: continue
                Q=cp.Variable((len(Ks),len(Ks)),PSD=True); M=np.zeros((m,len(Ks),len(Ks)))
                for i,u in enumerate(Ks):
                    for j,v in enumerate(Ks): M[idx[canon(u[::-1]+Y+v)],i,j]+=1
                import scipy.sparse as sp
                Mf=sp.csr_matrix(M.reshape(m,-1)); expr=expr+Mf@cp.vec(Q,order='C')
                nblk+=1
    slack=cp.Variable(m); pr=cp.Problem(cp.Minimize(cp.norm1(slack)),[expr+slack==tgt])
    try: pr.solve(solver='CLARABEL')
    except Exception: pr.solve(solver='SCS',max_iters=200000,eps=1e-9)
    print('   residual L1 =',pr.value)
    if verbose: print(f"F{big} >= F{small}: {pr.status}  (classes {m}, Jensen rows {len(rows)}, Gram blocks {nblk})",flush=True)
    return pr.status
if __name__=='__main__':
    for big,small in [((1,1,3),(1,2,2)),((2,1,3),(2,2,2)),((1,2,3),(2,2,2))]:
        solve(big,small)
