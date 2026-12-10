import itertools, collections
exec(open('gq_word.py').read().split("C=collections.Counter()")[0])
def subsets_by(n):
    d=collections.defaultdict(list)
    for mask in range(1,2**n-1): d[(bin(mask).count('1'),arcs(mask,n))].append([i for i in range(n) if mask>>i&1])
    return d
def Bcount(W,s,L): N=len(W); return sum(W[(s+t)%N] for t in range(L))  # W: 1=B
# 1) identity check (word letters: 0=A, 1=B; runs(W,0)=A-runs after each B)
bad=tot=0
for N in range(3,11):
    for W in itertools.product((0,1),repeat=N):
        if 1 not in W or 0 not in W: continue
        k=runs(W,0); n=len(k); d=subsets_by(n) if n>1 else {}
        for r in range(1,n):
            for T in range(0,sum(k)+2):
                lhs=sum(max(sum(k[i] for i in S)-T,0) for S in d.get((r,1),[]))
                rhs=sum(max(r-Bcount(W,s,r+T),0) for s in range(N))
                tot+=1; bad+= lhs!=rhs
print("j=1 identity checks",tot,"mismatches",bad)
# 2) per-j monotonicity under window majorization (uniform weights within j)
pairs=fails=collections.Counter(); fails=collections.Counter(); pairs=collections.Counter(); ex={}
for N in range(5,12):
    for a in range(2,N//2+1):
        cls={}
        for pos in itertools.combinations(range(N),a):
            W=canon(tuple(1 if i in pos else 0 for i in range(N)))
            if W not in cls: cls[W]=[wins(W,l) for l in range(1,N)]
        for W in cls:
            for W2 in cls:
                if W==W2 or not all(majorized(cls[W2][l],cls[W][l]) for l in range(N-1)): continue
                k,k2=runs(W,0),runs(W2,0); n=len(k); d=subsets_by(n)
                for (r,j),Ss in d.items():
                    if j<2: continue
                    A=sorted(sum(k[i] for i in S) for S in Ss); B=sorted(sum(k2[i] for i in S) for S in Ss)
                    pairs[j]+=1
                    if not majorized(B,A): fails[j]+=1; ex.setdefault(j,(W2,W,r))
print("per-j (uniform) monotonicity on WM pairs: fails",dict(fails),"of",dict(pairs),ex)
