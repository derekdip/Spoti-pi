"""Weak transfer inequality W(c,p,s): F(c,p,s-p) >= F(c,s//2,s-s//2), 0<=p<=c<=s-p, c>=1,
F(a,b,c)=tr(A B^a A B^b A B^c), A positive diagonal.  Which hypotheses on B?
 pd+   : B PD, entrywise >=0 (class a)
 ind+  : B entrywise >0, indefinite
 pd+/sqrt: also B^{1/2} entrywise >= 0 (stronger)
Report violation counts per (c,p,s) for small instances."""
import numpy as np, itertools
rng=np.random.default_rng(0)
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
inst=[(c,p,s) for s in range(2,9) for c in range(1,s+1) for p in range(0,s//2) if p<=c<=s-p]
def gen(kind,d):
    while True:
        a=np.exp(rng.normal(0,rng.uniform(.5,3),d)); A=np.diag(a)
        if kind=='ind+':
            G=np.exp(rng.normal(0,rng.uniform(.5,3),(d,d))); B=(G+G.T)/2
            if np.linalg.eigvalsh(B).min()<0: return A,B
        else:
            G=np.abs(rng.normal(size=(d,d)))*np.exp(rng.normal(0,rng.uniform(.5,3),(d,1)))
            if kind=='pd+sqrt': B=G@G  # not symmetric; fix below
            B=G@G.T if kind=='pd+' else None
            if kind=='pd+sqrt':
                S=G+G.T; S=S+ (abs(np.linalg.eigvalsh(S).min())+1e-3)*np.eye(d); B=S@S
            return A,B
for kind in ('pd+','pd+sqrt','ind+'):
    bad={}
    for t in range(3000):
        A,B=gen(kind,rng.integers(3,5))
        for (c,p,s) in inst:
            if F((c,p,s-p),A,B)<F((c,s//2,s-s//2),A,B)*(1-1e-10): bad[(c,p,s)]=bad.get((c,p,s),0)+1
    print(kind, "violations:", dict(sorted(bad.items())) or "none", flush=True)
