"""Class a, three single A's: F(l)=tr(A B^l1 A B^l2 A B^l3).  Is F Schur-convex in l
(F(l) >= F(l') when l majorizes l', same sum)?  Random + adversarial (L-BFGS on worst pairs)."""
import numpy as np, itertools
from scipy.optimize import minimize
def F(l,A,B):
    M=np.eye(len(A))
    for x in l: M=M@A@np.linalg.matrix_power(B,x)
    return np.trace(M)
def maj(l,lp):
    a=sorted(l,reverse=True); b=sorted(lp,reverse=True)
    return sum(a)==sum(b) and all(sum(a[:i])>=sum(b[:i]) for i in range(1,3)) and sorted(l)!=sorted(lp)
pairs=[]
for n in range(2,10):
    vs=[l for l in itertools.product(range(n+1),repeat=3) if sum(l)==n]
    for l in vs:
        for lp in vs:
            bal=tuple(sorted(lp))==tuple(sorted([n//3+(i<n%3) for i in range(3)]))
            if bal and maj(l,lp) and lp==tuple(sorted(lp,reverse=True)): pairs.append((l,lp))
# cover all cyclic orders of l (order matters cyclically up to reflection; with 3 parts all orders are dihedral images) 
print("majorization pairs",len(pairs))
rng=np.random.default_rng(0)
def mats(z,d):
    A=np.diag(np.exp(z[:d])); G=z[d:].reshape(d,d); B=G@G.T+1e-9*np.eye(d); return A/np.trace(A),B/np.trace(B)
worst=[]
for d in (3,4,5):
    for (l,lp) in pairs:
        f=lambda z: np.log(F(l,*mats(z,d)))-np.log(F(lp,*mats(z,d)))
        best=9
        for r in range(6):
            z0=rng.normal(0,rng.choice([1,3]),d+d*d)
            try: res=minimize(f,z0,method='L-BFGS-B',options={'maxiter':800}); best=min(best,res.fun)
            except Exception: pass
        worst.append((best,d,l,lp))
worst.sort(); print("most negative:",worst[:8])
