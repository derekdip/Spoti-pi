# Lemma test: for every subset S of Z_n and every cyclic composition k of m into n nonneg parts,
# v_S(christoffel) is majorized by v_S(k), where v_S(k)_t = sum_{i in S} k_{(i+t) mod n}.
import itertools, numpy as np
def mech(m,n): return [((i+1)*m)//n-(i*m)//n for i in range(n)]
def majorized(u,v):  # u ≺ v ?
    u=sorted(u,reverse=True); v=sorted(v,reverse=True)
    return all(sum(u[:i])<=sum(v[:i]) for i in range(1,len(u)+1)) and sum(u)==sum(v)
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield out
tot=bad=0; ex=[]
for n in range(2,9):
    for m in range(1,13):
        if m+n>16: continue
        K=mech(m,n)
        for S in range(1,2**n-1):
            Sset=[i for i in range(n) if S>>i&1]
            vK=[sum(K[(i+t)%n] for i in Sset) for t in range(n)]
            for k in comps(m,n):
                v=[sum(k[(i+t)%n] for i in Sset) for t in range(n)]
                tot+=1
                if not majorized(vK,v):
                    bad+=1
                    if len(ex)<5: ex.append((n,m,Sset,k,vK,v))
print("checks",tot,"failures",bad); [print(e) for e in ex]
