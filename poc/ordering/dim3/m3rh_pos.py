"""Class a, three single A's: Robin-Hood monotonicity F(l) >= F(l-e_i+e_j) when l_i >= l_j+2,
and the same for k=4,5 single A's (cyclic order matters there).  Ill-conditioned generator."""
import numpy as np, itertools
rng=np.random.default_rng(7)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
christ=lambda k,n: [((t+1)*n)//k-(t*n)//k for t in range(k)]
for k in (3,):
    rh=rht=0; cv=cvt=0; ex=None; pairs=0
    while pairs<(1500 if k==3 else 600):
        d=rng.integers(3,5); sc=rng.uniform(1,4); A=randpd(d,sc); B=randpd(d,sc)
        w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U; s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
        if (B<0).any(): continue
        pairs+=1
        for n in range(k,2*k+3):
            fb=F(christ(k,n),A,B)
            for l in itertools.product(range(n+1),repeat=k-1):
                if sum(l)>n: continue
                l=list(l)+[n-sum(l)]; f=F(l,A,B); cvt+=1
                if f<fb*(1-1e-9): cv+=1; ex=ex or ('christ',n,l)
                if k==3:
                    for i,j in itertools.permutations(range(3),2):
                        if l[i]>=l[j]+2 and min(l)>=1 and ((l[j]+1>=1)):
                            l2=list(l); l2[i]-=1; l2[j]+=1; rht+=1
                            if F(l2,A,B)>f*(1+1e-9): rh+=1; ex=ex or ('RH',l,l2)
    print(f"class a, k={k} single A's: Christoffel-min violations {cv}/{cvt}; RH violations {rh}/{rht}; e.g. {ex}",flush=True)
