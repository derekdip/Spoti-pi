"""Adversarial class-a test (A positive diagonal, B entrywise-positive PD) for words that
A-run Jensen (level 0) + RP cannot certify.  Also class a' = B entrywise positive, PD, arbitrary
Gram G (signed) with B>=0 entrywise enforced via penalty-free param B=G G^T, G>=0."""
import numpy as np, sys
from scipy.optimize import minimize
christ=lambda m,N: ''.join('A' if ((t+1)*m)//N-(t*m)//N==1 else 'B' for t in range(N))
Ws=['BBBBBABAA','BBBBABABA','BBBABBBAA','BBBABBABA','BBBBABBABA']
def tr(w,A,B):
    M=np.eye(len(A))
    for ch in w: M=M@(A if ch=='A' else B)
    return np.trace(M)
def f(z,d,w):
    A=np.diag(np.exp(z[:d])); G=np.exp(z[d:d+d*d].reshape(d,d)); B=G@G.T
    c=christ(w.count('A'),len(w)); return np.log(tr(w,A,B))-np.log(tr(c,A,B))
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
for d in (3,4,5,6):
    for w in Ws:
        best=9
        for r in range(60):
            z0=rng.normal(0,rng.choice([1,3,6]),d+d*d)
            res=minimize(f,z0,args=(d,w),method='L-BFGS-B',options={'maxiter':3000}); best=min(best,res.fun)
        print(d,w,christ(w.count('A'),len(w)),f"min log ratio {best:.3e}",flush=True)
