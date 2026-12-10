"""Adversarial minimisation of log(tr W / tr C) for the 4 LP-uncertified N=13 words.
class a: A=diag(e^a), B=G G^T + eps I with G=e^g entrywise positive.
class p: A, B both = G G^T with G entrywise positive (both PD and entrywise positive)."""
import numpy as np, sys
from scipy.optimize import minimize
W=['BBBABAABBAABA','BBABABABBABAA','BBABAABABABAA','BBABAAABABBAA']
C={6:'BBABABABABABA',7:'BABABABABABAA'}
def tr(w,A,B):
    M=np.eye(A.shape[0])
    for ch in w: M=M@(A if ch=='A' else B)
    return np.trace(M)
def mats(z,d,kind):
    if kind=='a':
        A=np.diag(np.exp(z[:d])); G=np.exp(z[d:].reshape(d,d)); B=G@G.T
    else:
        G=np.exp(z[:d*d].reshape(d,d)); H=np.exp(z[d*d:].reshape(d,d)); A=G@G.T; B=H@H.T
    return A/np.trace(A)*d, B/np.trace(B)*d
def f(z,d,kind,w):
    A,B=mats(z,d,kind); c=C[w.count('A')]
    return np.log(tr(w,A,B))-np.log(tr(c,A,B))
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
for kind in 'ap':
  for d in (3,4,5):
    nz=d+d*d if kind=='a' else 2*d*d
    for w in W:
        best=(9,None)
        for r in range(40):
            z0=rng.normal(0,rng.choice([0.5,1.5,3]),nz)
            res=minimize(f,z0,args=(d,kind,w),method='Nelder-Mead' if nz<12 else 'L-BFGS-B',options={'maxiter':4000})
            if res.fun<best[0]: best=(res.fun,res.x)
        print(kind,d,w,f"min log ratio {best[0]:.3e}",flush=True)
