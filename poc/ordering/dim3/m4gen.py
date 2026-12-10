"""General PD: k single A's separated by B-runs l (sum n): F(l)=tr(prod_t M D^{l_t}) in B's eigenbasis.
k=3: convexity along transfer directions e_i-e_j.  k=4,5: does the balanced (Christoffel) vector
minimise over all integer l (including zeros)?  Adversarial ill-conditioned M."""
import numpy as np, itertools
rng=np.random.default_rng(2)
def F(l,M,x):
    P=np.eye(len(M))
    for t in l: P=P@M@np.diag(np.exp(t*x))
    return np.trace(P)
# k=3 transfer convexity
bad=0
for t in range(3000):
    d=rng.integers(3,8); G=rng.normal(size=(d,d))*np.exp(rng.normal(0,1.5,(1,d))); M=G@G.T; x=rng.normal(0,2,d)
    l=rng.normal(0,3,3); v=np.array([1.,-1,0]); h=1e-3
    f0,fp,fm=F(l,M,x),F(l+h*v,M,x),F(l-h*v,M,x)
    if fp+fm-2*f0< -1e-8*f0: bad+=1
print("k=3 transfer-direction convexity violations",bad,"/3000")
christ=lambda k,n: [ ((t+1)*n)//k-(t*n)//k for t in range(k)]
for k in (4,5):
    viol=0;tot=0;ex=None
    for t in range(1500):
        d=rng.integers(3,7); G=rng.normal(size=(d,d))*np.exp(rng.normal(0,2,(1,d))); M=G@G.T; M/=np.trace(M); x=rng.normal(0,rng.choice([1,3]),d)
        n=rng.integers(k,3*k+1); fb=F(christ(k,n),M,x)
        for l in itertools.product(range(n+1),repeat=k-1):
            if sum(l)>n: continue
            l=list(l)+[n-sum(l)]; tot+=1
            if F(l,M,x)<fb*(1-1e-9): viol+=1; ex=ex or (n,l,christ(k,n))
    print(f"k={k} A's, general PD: violations {viol}/{tot}, e.g. {ex}")
