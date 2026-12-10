"""F(a,b,c)=tr(M D^a M D^b M D^c), M,D PD (D diagonal), real exponents.
(i) convexity of F (and log F) along directions in the plane a+b+c=n; (ii) min over the integer
simplex at balanced point for d up to 8 and n up to 30 (random, adversarial-ish ill-conditioning)."""
import numpy as np, itertools
rng=np.random.default_rng(0)
def F(l,M,x):
    T=np.einsum('ij,jk,ki->ijk',M,M,M)
    a,b,c=l
    return np.einsum('ijk,j,k,i->',T,np.exp(a*x),np.exp(b*x),np.exp(c*x))
badc=badl=tot=0; badmin=0; totmin=0
for t in range(4000):
    d=rng.integers(3,9); G=rng.normal(size=(d,d))*np.exp(rng.normal(0,1,(1,d))); M=G@G.T; M/=np.trace(M)
    x=rng.normal(0,rng.choice([0.3,1,3]),d)
    n=rng.uniform(1,12); p=rng.dirichlet([1,1,1])*n
    v=rng.normal(size=3); v-=v.mean(); v/=np.linalg.norm(v); h=1e-3*max(1,n)/10
    f0,fp,fm=F(p,M,x),F(p+h*v,M,x),F(p-h*v,M,x); tot+=1
    if fp+fm-2*f0 < -1e-9*abs(f0): badc+=1
    if np.log(fp)+np.log(fm)-2*np.log(f0) < -1e-9: badl+=1
    if t<1500:
        nn=rng.integers(3,31); bal=sorted([nn//3+(i<nn%3) for i in range(3)])
        fb=F(bal,M,x)
        for l in [l for l in itertools.product(range(nn+1),repeat=2)]:
            l=(l[0],l[1],nn-l[0]-l[1])
            if l[2]<0: continue
            totmin+=1
            if F(l,M,x)<fb*(1-1e-10): badmin+=1
print(f"convexity of F violated {badc}/{tot}; log-convexity violated {badl}/{tot}; integer-min violations {badmin}/{totmin}")
