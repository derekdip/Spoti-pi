"""Three single A's, ill-conditioned matrix-log generator (as in negtr.py).
general PD vs class a (A diag after basis change, B entrywise >0 in A's eigenbasis: rejection-sampled).
Compare all integer B-run vectors l (sum n<=12) with the Christoffel (balanced) vector."""
import numpy as np, itertools
rng=np.random.default_rng(5)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
christ=lambda k,n: [((t+1)*n)//k-(t*n)//k for t in range(k)]
for cls in ('general','class a'):
    viol=tot=pairs=0; ex=None
    while pairs<3000:
        d=rng.integers(3,5); sc=rng.uniform(1,4); A=randpd(d,sc); B=randpd(d,sc)
        if cls=='class a':
            w,U=np.linalg.eigh(A); A=np.diag(w); B=U.T@B@U
            s=np.sign(B[0]); s[s==0]=1; B=B*np.outer(s,s)
            if (B<0).any(): continue
        pairs+=1
        for n in range(3,13):
            fb=F(christ(3,n),A,B)
            for a in range(n+1):
                for b in range(n+1-a):
                    l=[a,b,n-a-b]; tot+=1
                    if F(l,A,B)<fb*(1-1e-9)-1e-300: viol+=1; ex=ex or (n,l)
    print(f"{cls}: pairs {pairs}, violations {viol}/{tot}, e.g. {ex}",flush=True)
