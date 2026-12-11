"""Mixed certificate search (class a) in letters A and b=B^(1/2); a trace identity among dihedral word classes:
  target = sum c_w tr(w)            c>=0, w with all b-runs even (word in A,B: trace >= 0 in class a)
         + sum mu_J (tr w1 + tr w2 - 2 tr w)   A-run Jensen midpoints (b-runs even only)
         + sum_Y tr(K^T Y K) Gram, Y = b^k A b^k (PSD), Q_Y PSD over words K.
Feasible => proof for all A positive diagonal, B DNN."""
import itertools, numpy as np, cvxpy as cp, sys
def canon(w):
    rs=[w[i:]+w[:i] for i in range(len(w))]; rs+=[r[::-1] for r in rs]; return min(rs)
def words(nA,nb):
    return [''.join('b' if i in pos else 'A' for i in range(nA+nb)) for pos in itertools.combinations(range(nA+nb),nb)]
def F(l): return 'A'+'bb'*l[0]+'A'+'bb'*l[1]+'A'+'bb'*l[2]
def evenruns(w):
    c=canon(w); i=c.index('A') if 'A' in c else 0; r=c[i:]+c[:i]
    return all(len(x)%2==0 for x in r.split('A'))
def runvec(w):   # A-run vector over B-slots (w has even b-runs); returns tuple
    i=w.index('A'); r=w[i:]+w[:i]; out=[]; parts=r.split('A')
    # rebuild as sequence of letters A,B
    seq=r.replace('bb','B'); vec=[]; cnt=0
    for ch in seq:
        if ch=='A': cnt+=1
        else: vec.append(cnt); cnt=0
    vec[0]+=cnt; return tuple(vec)
def vec2word(v): return ''.join('A'*k+'bb' for k in v)
def solve(big,small,extraY=True,verbose=True):
    n=sum(big); nb=2*n
    cls=sorted({canon(w) for w in words(3,nb)}); idx={w:i for i,w in enumerate(cls)}; m=len(cls)
    tgt=np.zeros(m); tgt[idx[canon(F(big))]]+=1; tgt[idx[canon(F(small))]]-=1
    good=[w for w in cls if evenruns(w)]
    c=cp.Variable(len(good),nonneg=True); Mc=np.zeros((m,len(good)))
    for k,w in enumerate(good): Mc[idx[w],k]=1
    expr=Mc@c
    # Jensen rows
    R=[r for r in itertools.product(range(4),repeat=n) if sum(r)==3]; rows=[]
    for r in R:
        for r1 in R:
            r2=tuple(2*a-b for a,b in zip(r,r1))
            if min(r2)>=0 and r1<r2:
                v=np.zeros(m); v[idx[canon(vec2word(r1))]]+=1; v[idx[canon(vec2word(r2))]]+=1; v[idx[canon(vec2word(r))]]-=2
                if np.abs(v).sum()>0: rows.append(v)
    rows=np.unique(np.array(rows),axis=0); mu=cp.Variable(len(rows),nonneg=True); expr=expr+rows.T@mu
    # Gram rows
    for k in range(0,nb//2+1):
        Y='b'*k+'A'+'b'*k; Ks=words(1,nb//2-k)
        if not Ks: continue
        Q=cp.Variable((len(Ks),len(Ks)),PSD=True); M=np.zeros((m,len(Ks),len(Ks)))
        for i,u in enumerate(Ks):
            for j,v in enumerate(Ks): M[idx[canon(u[::-1]+Y+v)],i,j]+=1
        expr=expr+cp.hstack([cp.sum(cp.multiply(M[t],Q)) for t in range(m)])
    pr=cp.Problem(cp.Minimize(0),[expr==tgt]); pr.solve(solver='CLARABEL')
    if verbose: print(f"F{big} >= F{small}: {pr.status}  (classes {m})",flush=True)
    return pr.status
if __name__=='__main__':
    for big,small in [((1,0,2),(1,1,1)),((1,1,3),(1,2,2)),((1,0,4),(1,1,3)),((1,0,4),(1,2,2)),((2,1,3),(2,2,2)),((1,2,3),(2,2,2)),((1,0,5),(1,1,4))]:
        solve(big,small)
