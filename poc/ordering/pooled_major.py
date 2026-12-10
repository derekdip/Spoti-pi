# For subsets S of Z_n with exactly j cyclic arcs and |S|=s: multiset {K_S(k)} where K_S(k)=sum_{i in S} k_i.
# Test: multiset for Christoffel k is majorized by multiset for every other composition k.
import itertools, collections
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def mech(m,n): return tuple(((i+1)*m)//n-(i*m)//n for i in range(n))
def arcs(S,n):
    return sum(1 for i in range(n) if (i in S) and ((i-1)%n not in S))
def majorized(u,v):
    u=sorted(u,reverse=True); v=sorted(v,reverse=True); a=b=0
    for x,y in zip(u,v):
        a+=x; b+=y
        if a>b: return False
    return a==b
tot=bad=0; badclasses=collections.Counter(); ex=[]
for n in range(3,10):
    classes=collections.defaultdict(list)
    for mask in range(1,2**n-1):
        S={i for i in range(n) if mask>>i&1}; classes[(arcs(S,n),len(S))].append(S)
    for m in range(1,13):
        if n+m>17: continue
        C=mech(m,n)
        vC={key:[sum(C[i] for i in S) for S in Ss] for key,Ss in classes.items()}
        for k in comps(m,n):
            for key,Ss in classes.items():
                tot+=1
                v=[sum(k[i] for i in S) for S in Ss]
                if not majorized(vC[key],v):
                    bad+=1; badclasses[key[0]]+=1
                    if len(ex)<5: ex.append((n,m,k,key))
print("checks",tot,"failures",bad,"by number of arcs j:",dict(badclasses)); print(ex)
