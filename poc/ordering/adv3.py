import numpy as np, itertools
from scipy.optimize import minimize
from scipy.linalg import expm
from fractions import Fraction
import sympy as sp
exec(open('gen_nxn.py').read().split("for d in")[0])
rng=np.random.default_rng(12)
d=3; k=6; iu=np.triu_indices(d)
def unpack(x):
    out=[]
    for part in (x[:k],x[k:]):
        S=np.zeros((d,d)); S[iu]=np.clip(part,-2.5,2.5); S=S+S.T-np.diag(np.diag(S)); out.append(expm(S))
    return out
best=(0,None)
for (m,n) in [(3,3),(4,3),(4,4),(5,4)]:
    c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n))
    for w in necklaces(m,n):
        if w==c: continue
        f=lambda x:(lambda A,B:(tr(w,A,B)-tr(c,A,B))/tr(c,A,B))(*unpack(x))
        for s in range(8):
            r=minimize(f,rng.normal(size=2*k),method='Nelder-Mead',options={'maxiter':5000})
            if r.fun<best[0]: best=(r.fun,(m,n,w,c,r.x))
print("best relative gap", best[0], best[1][:4] if best[1] else None)
if best[1]:
    m,n,w,c,x=best[1]; A,B=unpack(x)
    # rationalize to symmetric PD rational matrices and check exactly
    Aq=sp.Matrix(d,d,lambda i,j: sp.Rational(round(A[min(i,j),max(i,j)]*1000),1000))
    Bq=sp.Matrix(d,d,lambda i,j: sp.Rational(round(B[min(i,j),max(i,j)]*1000),1000))
    pd=all(ev>0 for ev in [Aq[:1,:1].det(),Aq[:2,:2].det(),Aq.det(),Bq[:1,:1].det(),Bq[:2,:2].det(),Bq.det()])
    def T(word):
        M=sp.eye(d)
        for ch in word: M=M*(Aq if ch=='a' else Bq)
        return M.trace()
    print("rational A=",Aq.tolist()); print("rational B=",Bq.tolist()); print("both PD (Sylvester):",pd)
    print("exact tr W =",float(T(w)),"  exact tr Christoffel =",float(T(c)),"  W beats Christoffel:",T(w)<T(c))
