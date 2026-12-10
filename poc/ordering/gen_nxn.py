# Generalization: for d x d SPD A,B, is the Christoffel word the trace minimizer (and clustered the maximizer)?
import itertools, numpy as np
rng=np.random.default_rng(8)
def christ(m,n):
    N=m+n; return ''.join('b' if ((k+1)*n)//N-(k*n)//N else 'a' for k in range(N))
def necklaces(m,n):
    seen=set()
    for pos in itertools.combinations(range(m+n),n):
        w=['a']*(m+n)
        for p in pos: w[p]='b'
        w=''.join(w); r=min(w[i:]+w[:i] for i in range(len(w)))
        if r not in seen: seen.add(r); yield r
def spd(d,scale):
    Q,_=np.linalg.qr(rng.normal(size=(d,d))); ev=np.exp(rng.normal(scale=scale,size=d)); return Q@np.diag(ev)@Q.T
def tr(w,A,B):
    M=np.eye(len(A))
    for ch in w: M=M@(A if ch=='a' else B)
    return np.trace(M)
for d in (2,3,4):
    tot=minfail=maxfail=0; ex=[]
    for trial in range(300):
        A=spd(d,rng.uniform(.2,1.5)); B=spd(d,rng.uniform(.2,1.5))
        for m,n in [(3,2),(4,3),(5,3),(4,4),(5,4),(6,4),(7,3)]:
            ws=list(necklaces(m,n)); c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n))
            T={w:tr(w,A,B) for w in ws}; tot+=1
            if min(T.values())<T[c]*(1-1e-10): minfail+=1; len(ex)<3 and ex.append((d,m,n,min(T,key=T.get),T[c],min(T.values())))
            cl='a'*m+'b'*n
            if max(T.values())>T[cl]*(1+1e-10): maxfail+=1
    print(f"d={d}: cases {tot}; Christoffel not min: {minfail}; clustered not max: {maxfail}", ex)
