"""Spectral-radius version: do ill-conditioned PD pairs give counterexamples to 'Christoffel minimizes tr' for PD matrices?
Search random ill-conditioned PD pairs (d=3), all cyclic words with N<=10."""
import numpy as np, itertools
rng=np.random.default_rng(11)
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
words={}
for N in range(2,11):
    for m in range(1,N):
        S=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            S.add(canon(tuple(w)))
        words[(m,N)]=sorted(S)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def rh(w,A,B):
    return max(abs(np.linalg.eigvals(Mw(w,A,B))))
def Mw(w,A,B):
    M=np.eye(len(A))
    for c in w: M=M@(A if c else B)
    return M
found=0; neg=0
for t in range(4000):
    sc=rng.uniform(1,4); A=randpd(3,sc); B=randpd(3,sc)
    for (m,N),ws in words.items():
        trs=np.array([rh(w,A,B) for w in ws]); tc=rh(canon(christ(m,N)),A,B)
        if trs.min()<=0: neg+=1
        j=trs.argmin()
        if trs[j]<tc*(1-1e-9):
            found+=1
            if found<=5: print("COUNTEREXAMPLE d=3 m,N=",m,N,"word",ws[j],"tr",trs[j],"christoffel tr",tc,"\nA=",np.round(A,4).tolist(),"\nB=",np.round(B,4).tolist())
print("pairs 4000; (m,N) classes with min<=0 (n/a for rho):",neg,"; classes where Christoffel not min:",found)
