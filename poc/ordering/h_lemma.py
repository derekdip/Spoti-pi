import itertools, collections
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def mech(m,n): return tuple(((i+1)*m)//n-(i*m)//n for i in range(n))
def majorized(u,v):
    u=sorted(u,reverse=True); v=sorted(v,reverse=True); a=b=0
    for x,y in zip(u,v):
        a+=x; b+=y
        if a>b: return False
    return a==b and len(u)==len(v)
def arcs(mask,n):
    return sum(1 for i in range(n) if (mask>>i&1) and not (mask>>((i-1)%n)&1))
tot=bad=0; ex=[]; badJ=collections.Counter()
for n in range(3,12):
    subsets=collections.defaultdict(list)   # (r, j) -> list of masks
    for mask in range(1,2**n-1):
        subsets[(bin(mask).count('1'),arcs(mask,n))].append(mask)
    idx={key:[[i for i in range(n) if mk>>i&1] for mk in v] for key,v in subsets.items()}
    for m in range(1,14):
        if n+m>17: continue
        C=mech(m,n)
        def H(k,r,J): return [sum(k[i] for i in S) for j in range(1,J+1) for S in idx.get((r,j),[])]
        HC={(r,J):H(C,r,J) for r in range(1,n) for J in range(1,n//2+1)}
        for k in comps(m,n):
            for (r,J),vc in HC.items():
                if not vc: continue
                tot+=1
                if not majorized(vc,H(k,r,J)):
                    bad+=1; badJ[J]+=1; len(ex)<5 and ex.append((k,r,J))
print("H-lemma checks",tot,"failures",bad,dict(badJ)); print(ex)
