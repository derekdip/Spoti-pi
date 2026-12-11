"""Trace-SOS search, class a (A=S^2, S positive diagonal; B PSD and entrywise >= 0).
Want  T = tr(w1) - tr(w2)  =  sum_w c_w tr(w)  +  sum_Y sum_{u,v} Q^Y_uv tr(u^T Y v),
c >= 0 (every word in S,B has trace >= 0 in class a), Q^Y PSD, Y in a list of PSD 'middles'.
The identity is between cyclic/dihedral classes of words in the free monoid on {S,B}."""
import itertools, numpy as np, cvxpy as cp, sys
def canon(w):
    rs=[w[i:]+w[:i] for i in range(len(w))]; rs+= [r[::-1] for r in rs]; return min(rs)
def words(nS,nB):
    out=[]
    for pos in itertools.combinations(range(nS+nB),nB):
        out.append(''.join('B' if i in pos else 'S' for i in range(nS+nB)))
    return out
def run(w1,w2,middles,verbose=True):
    nS=w1.count('S'); nB=w1.count('B')
    cls=sorted({canon(w) for w in words(nS,nB)}); idx={w:i for i,w in enumerate(cls)}
    expr=np.zeros(len(cls)); expr[idx[canon(w1)]]+=1; expr[idx[canon(w2)]]-=1
    cons=[]; tot=0; Qs=[]
    c=cp.Variable(len(cls),nonneg=True); tot=c
    for Y in middles:
        yS=Y.count('S'); yB=Y.count('B')
        if (nS-yS)%2 or (nB-yB)%2 or nS<yS or nB<yB: continue
        K=words((nS-yS)//2,(nB-yB)//2)
        Q=cp.Variable((len(K),len(K)),PSD=True); Qs.append((Y,K,Q))
        M=np.zeros((len(cls),len(K),len(K)))
        for a,u in enumerate(K):
            for b,v in enumerate(K): M[idx[canon(u[::-1]+Y+v)],a,b]+=1
        tot=tot+cp.hstack([cp.sum(cp.multiply(M[k],Q)) for k in range(len(cls))])
    pr=cp.Problem(cp.Minimize(0),[tot==expr]); pr.solve(solver='CLARABEL')
    if verbose: print(w1,'-',w2,'middles',middles,':',pr.status)
    return pr.status,c,Qs,cls
if __name__=='__main__':
    mids=['','B','SBS','BBB','SBBBS','BBBBB','SBSSBS','BSSB'[:0]]
    # sanity: known case F(1,0,2) >= F(1,1,1): tr(A^2 B^2 A B) >= tr(ABABAB)
    run('SSSSBBSSB','SSBSSBSSB',mids)
    # smallest open case F(1,0,4) >= F(1,2,2)
    run('SSSSBBBBSSB','SSBSSBBSSBB',mids)
    run('SSSSBBBSSB','SSBSSBBSSB',mids)  # F(1,0,3) >= F(1,1,2)
