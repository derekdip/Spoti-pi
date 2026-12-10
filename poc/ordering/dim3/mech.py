"""Which ingredient of the 2x2 proofs survives in d>=3 positive classes?
 (1) swap lemma: run-encoding k (A-run before each B), move one A from run i to run i+1 when
     D_s = sum_{t<s}(k_{i-t}-k_{i+1+t}) >= 1 for all 1<=s<=n-1  -> does tr drop?
 (2) translate-submodularity: h height fn of W, h'(j)=h(j+k)-c crossing h -> F(h^h')+F(hvh') <= 2F(h)?
 (3) local minima of tr under single adjacent swaps AB<->BA other than Christoffel?
Classes: 'a' A pos diag, B PD positive;  'p' A,B PD entrywise positive;  'g' general PD (control)."""
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1])); NP=int(sys.argv[2]); Nmax=int(sys.argv[3])
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def gen(kind,d):
    while True:
        S=rng.normal(size=(d,d))*rng.uniform(0.5,3.5); S=(S+S.T)/2; w,V=np.linalg.eigh(S); B=V@np.diag(np.exp(w))@V.T
        if kind=='g' or (B>0).all(): return B
def trw(w,A,B):
    M=np.eye(len(A))
    for c in w: M=M@(A if c else B)
    return np.trace(M)
def runs(w):  # w cyclic tuple with at least one B(0); return k list: A-run before each B, starting after a B
    N=len(w); j=w.index(0); w=w[j+1:]+w[:j+1]; k=[]; c=0
    for x in w:
        if x: c+=1
        else: k.append(c); c=0
    return k
def fromruns(k): return tuple(x for ki in k for x in [1]*ki+[0])
res={}
for kind in ['a','p','g']:
    s1=[0,0]; s2=[0,0]; s3=[0,0]
    for t in range(NP):
        d=int(rng.integers(3,6)); B=gen(kind,d); A=np.diag(np.exp(rng.normal(size=d)*rng.uniform(.5,3))) if kind=='a' else gen(kind,d)
        for N in range(4,Nmax+1):
            for m in range(1,N-1):
                seen=set()
                for pos in itertools.combinations(range(N),m):
                    w=[0]*N
                    for p in pos: w[p]=1
                    w=canon(tuple(w))
                    if w in seen: continue
                    seen.add(w); T=trw(w,A,B)
                    # (1)
                    k=runs(w); n=len(k)
                    if n>=2:
                        for i in range(n):
                            if k[i]==0: continue
                            Ds=[sum(k[(i-tt)%n]-k[(i+1+tt)%n] for tt in range(s)) for s in range(1,n)]
                            if min(Ds)>=1:
                                k2=k[:]; k2[i]-=1; k2[(i+1)%n]+=1; T2=trw(fromruns(k2),A,B); s1[1]+=1
                                if T2>T*(1+1e-10): s1[0]+=1
                    # (3)
                    if w!=canon(christ(m,N)):
                        better=False
                        for j in range(N):
                            if w[j]!=w[(j+1)%N]:
                                w2=list(w); w2[j],w2[(j+1)%N]=w2[(j+1)%N],w2[j]
                                if trw(tuple(w2),A,B)<T*(1-1e-12): better=True; break
                        s3[1]+=1; s3[0]+= not better
                    # (2) translates
                    h=np.concatenate([[0],np.cumsum(w)])[:-1]
                    for kk in range(1,N):
                        win=np.array([sum(w[(i+q)%N] for q in range(kk)) for i in range(N)])
                        for c in set(win):
                            hp=h+win-c
                            if (hp>h).any() and (hp<h).any():
                                lo=np.minimum(h,hp); hi=np.maximum(h,hp)
                                st=lambda g: tuple(int(x) for x in np.diff(np.concatenate([g,[g[0]+m]])))
                                F=np.log(trw(st(lo),A,B))+np.log(trw(st(hi),A,B)); s2[1]+=1
                                if F>2*np.log(T)+1e-10: s2[0]+=1
    print(f"class {kind}: swap-lemma violations {s1[0]}/{s1[1]};  translate-submod violations {s2[0]}/{s2[1]};  non-Christoffel local minima {s3[0]}/{s3[1]}")
