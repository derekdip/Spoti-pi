import itertools, numpy as np, functools
exec(open('gq_paths.py').read().split("def V(w)")[0])
P={}
def getP(n):
    if n not in P: P[n]=prep(n)
    return P[n]
def runs(W,a):  # runs of letter a between consecutive other letters, starting after each 'other'
    N=len(W); b=1-a; idx=[i for i in range(N) if W[i]==b]; out=[]
    for s,i in enumerate(idx):
        j=idx[(s+1)%len(idx)]; out.append((j-i-1)%N if len(idx)>1 else N-1)
    return tuple(out)
def safe(k,k2):   # k2 weakly below k for all r,q
    n=len(k); kk=np.array(k); k2=np.array(k2)
    if n==1: return True
    return all(cx_leq(Mat@k2,Mat@kk,q**J) for r,(Mat,J) in getP(n).items() for q in qs)
def canon(W): return min(tuple(W[i:]+W[:i]) for i in range(len(W)))
def is_chr(W):
    k=runs(W,0); n=len(k); C=mech(sum(k),n)
    return min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n))
seen=set(); words=agree=dis=0; noneA=noneB=noneBoth=0; exd=[]; exn=[]
for N in range(4,14):
    for W in itertools.product((0,1),repeat=N):
        if 0 not in W or 1 not in W: continue
        W=canon(W)
        if W in seen: continue
        seen.add(W)
        if is_chr(W): continue
        words+=1; kA=runs(W,0); gB=runs(W,1); anyA=anyB=anyboth=False
        for p in range(N):
            if W[p]==W[(p+1)%N]: continue
            W2=list(W); W2[p],W2[(p+1)%N]=W2[(p+1)%N],W2[p]; W2=tuple(W2)
            sA=safe(kA,runs(W2,0)); sB=safe(gB,runs(W2,1))
            if sA==sB: agree+=1
            else: dis+=1; len(exd)<6 and exd.append((W,p,sA,sB))
            anyA|=sA; anyB|=sB; anyboth|=sA and sB
        noneA+= not anyA; noneB+= not anyB; noneBoth+= not anyboth
        if not anyboth and len(exn)<6: exn.append(W)
print("non-Christoffel words",words)
print("adjacent swaps: safe-in-kA == safe-in-gB:",agree,"disagree:",dis,exd)
print("words with no safe swap: kA",noneA,"gB",noneB,"both-simultaneously",noneBoth,exn)
