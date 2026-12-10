"""Both-positive class: A,B both PD with positive entries (no diagonal assumption). Stress test in d=3,4 (ill-conditioned):  A = positive diagonal (random order), B symmetric with
 (a) PD + entrywise positive;   (b) TP2 (all 2x2 minors > 0 in the given order), not nec. PD;
 (c) PD + positive + TP2.  Is the Christoffel word the trace minimizer (N<=11)?"""
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
words={}
for N in range(2,12):
    for m in range(1,N):
        S=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            S.add(canon(tuple(w)))
        words[(m,N)]=sorted(S)
def tp2(B):
    d=len(B)
    return all(B[i,k]*B[j,l]-B[i,l]*B[j,k]>0 for i in range(d) for j in range(i+1,d) for k in range(d) for l in range(k+1,d))
def gen(kind,d):
    while True:
        sc=rng.uniform(0.5,4)
        if kind=='a' or kind=='c':
            S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); B=V@np.diag(np.exp(w))@V.T
            if not (B>0).all(): continue
            if kind=='c' and not tp2(B): continue
            return B
        else:  # TP2 symmetric: B_ij = exp(-c (x_i-x_j)^2 ) * u_i u_j  type kernels perturbed
            x=np.sort(rng.normal(size=d))*sc; u=np.exp(rng.normal(size=d)); c=rng.uniform(0.1,2)
            B=np.exp(-c*np.subtract.outer(x,x)**2)*np.outer(u,u)
            B=B*np.exp(rng.normal(size=(d,d))*0.05); B=(B+B.T)/2
            if tp2(B): return B
stats={}
for kind in 'p':
    bad=0; tot=0; pd_fail=0; ex=None
    for t in range(int(sys.argv[2])):
        d=int(rng.integers(3,5)); B=gen('a',d); A=gen('a',d)
        isPD=np.linalg.eigvalsh(B).min()>0
        for (m,N),ws in words.items():
            def tr(w):
                X=np.eye(d)
                for c in w: X=X@(A if c else B)
                return np.trace(X)
            trs=[tr(w) for w in ws]; tc=tr(canon(christ(m,N))); tot+=1
            if min(trs)<tc*(1-1e-9):
                bad+=1; pd_fail+= isPD
                if ex is None: ex=(d,m,N,ws[int(np.argmin(trs))],float(tc/min(trs)-1),'PD' if isPD else 'notPD')
    print(f"class {kind}: violations {bad}/{tot} (of which B PD: {pd_fail}); first: {ex}")
