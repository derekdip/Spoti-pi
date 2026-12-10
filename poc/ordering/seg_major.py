import itertools, collections
exec(open('segform.py').read().split("s=sp.symbols")[0].replace("import itertools, numpy as np, sympy as sp","import itertools"))
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def mech(m,n): return tuple(((i+1)*m)//n-(i*m)//n for i in range(n))
def multisets(k,L):
    n=len(k); out=collections.defaultdict(list)
    for M in itertools.combinations(range(n),L):
        segs=[]
        for idx in range(L):
            start=(M[idx-1]+1)%n; end=M[idx]; segs.append([(start+t)%n for t in range(((end-start)%n)+1)])
        # choose suffix length per segment
        for lens in itertools.product(*[range(1,len(sg)+1) for sg in segs]):
            R=[i for sg,l in zip(segs,lens) for i in sg[len(sg)-l:]]
            out[len(R)].append(sum(k[i] for i in R))
    return out
def majorized(u,v):
    u=sorted(u,reverse=True); v=sorted(v,reverse=True); a=b=0
    for x,y in zip(u,v):
        a+=x; b+=y
        if a>b: return False
    return a==b and len(u)==len(v)
tot=bad=0; ex=[]
for n in range(3,9):
    for m in range(1,11):
        if n+m>13: continue
        C=mech(m,n); MC={L:multisets(C,L) for L in range(1,n)}
        for k in comps(m,n):
            for L in range(1,n):
                Mk=multisets(k,L)
                for r in Mk:
                    tot+=1
                    if not majorized(MC[L][r],Mk[r]): bad+=1; len(ex)<5 and ex.append((k,L,r))
print("per-(L,r) majorization checks",tot,"failures",bad); print(ex)
