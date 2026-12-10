"""Class a: is g(l)=tr(prod_t A^{k_t} B^{l_t}) midpoint log-convex in the B-run vector l (k fixed)?
Test g((l+l')/2)^2 <= g(l) g(l') with l,l' integer, l+l' even, n=3,4."""
import numpy as np, itertools
rng=np.random.default_rng(0)
def g(k,l,A,B):
    M=np.eye(len(A))
    for kt,lt in zip(k,l): M=M@np.linalg.matrix_power(A,kt)@np.linalg.matrix_power(B,lt)
    return np.trace(M)
for kind in ('a','p'):
  for d in (3,4):
    bad=tot=0;worst=0
    for t in range(1500):
        if kind=='a':
            A=np.diag(np.exp(rng.normal(0,2,d))); G=np.exp(rng.normal(0,2,(d,d))); B=G@G.T
        else:
            G=np.exp(rng.normal(0,2,(d,d)));H=np.exp(rng.normal(0,2,(d,d)));A=G@G.T;B=H@H.T
        A/=np.trace(A);B/=np.trace(B)
        n=rng.integers(3,5); k=rng.integers(1,3,n)
        l=rng.integers(0,5,n); l2=rng.integers(0,5,n); l2[0]+=(l.sum()+l2.sum())%2  # parity fix
        if ((l+l2)%2).any(): 
            l2=l2+((l+l2)%2)
        mid=(l+l2)//2
        lhs=2*np.log(g(k,mid,A,B)); rhs=np.log(g(k,l,A,B))+np.log(g(k,l2,A,B))
        tot+=1
        if lhs>rhs+1e-9*abs(rhs)+1e-12: bad+=1; worst=max(worst,lhs-rhs)
    print(kind,d,f"B-run midpoint log-convexity violations {bad}/{tot}, worst {worst:.3g}")
