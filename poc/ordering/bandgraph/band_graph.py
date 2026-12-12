import itertools, collections, sys
sys.setrecursionlimit(10000)
# ---------- q-trace via fast polys ----------
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fastpoly.py')).read())
def trq(w): 
    t=tr(mat(w)); 
    while t and t[-1]==0: t.pop()
    return t
# ---------- band graph from cyclic word ----------
class UF:
    def __init__(s): s.p={}
    def f(s,x):
        s.p.setdefault(x,x)
        while s.p[x]!=x: s.p[x]=s.p[s.p[x]]; x=s.p[x]
        return x
    def u(s,a,b): s.p[s.f(a)]=s.f(b)
def band(word, transpose_override=None):
    """tile i <-> element i of circular fence; letter word[i] = relation between tiles i and i+1.
       turn at tile i iff word[i-1]==word[i] (straight <-> sign change)."""
    N=len(word)
    d=['E']  # d[i]: direction from tile i to i+1, i=0..N-1
    for i in range(1,N):
        turn = word[i-1]==word[i]
        d.append(('N' if d[-1]=='E' else 'E') if turn else d[-1])
    uf=UF()
    V=lambda i,c:(i,c)
    for i in range(N):  # tile i to i+1 (tile N is copy of tile 0)
        if d[i]=='E': uf.u(V(i+1,'SW'),V(i,'SE')); uf.u(V(i+1,'NW'),V(i,'NE'))
        else:         uf.u(V(i+1,'SW'),V(i,'NW')); uf.u(V(i+1,'SE'),V(i,'NE'))
    # entering side of tile 0 must make tile 0 turn iff word[N-1]==word[0]
    want_turn = word[N-1]==word[0]
    # entering side of copy tile N: 'W' if d[N-1]=='E' else 'S'; exiting side of tile 0: 'E' if d[0]=='E' else 'N'
    ent = 'W' if d[N-1]=='E' else 'S'
    # straight identification keeps ent; transposed (SE<->NW) swaps W<->S
    ext = 'E' if d[0]=='E' else 'N'
    def is_turn(entside): return not ((entside=='W' and ext=='E') or (entside=='S' and ext=='N'))
    transpose = is_turn(ent)!=want_turn
    if transpose_override is not None: transpose=transpose_override
    m={'SW':'SW','NE':'NE','SE':'NW' if transpose else 'SE','NW':'SE' if transpose else 'NW'}
    for c in ('SW','SE','NW','NE'): uf.u(V(N,c),V(0,m[c]))
    tiles=[]; edges=set()
    for i in range(N):
        sw,se,nw,ne=[uf.f(V(i,c)) for c in ('SW','SE','NW','NE')]
        S=frozenset((sw,se)); Nn=frozenset((nw,ne)); W=frozenset((sw,nw)); E=frozenset((se,ne))
        tiles.append((S,Nn,W,E)); edges|={S,Nn,W,E}
    return tiles, edges, transpose
def matchings(edges):
    verts=sorted({v for e in edges for v in e}); adj=collections.defaultdict(list)
    for e in edges:
        for v in e: adj[v].append(e)
    out=[]
    def rec(used,M):
        free=[v for v in verts if v not in used]
        if not free: out.append(frozenset(M)); return
        v=free[0]
        for e in adj[v]:
            a,b=tuple(e) if len(e)==2 else (v,v)
            if len(e)==2 and a not in used and b not in used:
                rec(used|e, M+[e])
    rec(frozenset(),[])
    return out
def heights(tiles,Ms,parity):
    Mset=set(Ms); idx={M:k for k,M in enumerate(Ms)}
    up=collections.defaultdict(list); indeg=collections.Counter()
    for M in Ms:
        for i,(S,Nn,W,E) in enumerate(tiles):
            if S in M and Nn in M and len({S,Nn,W,E})==4:
                M2=(M-{S,Nn})|{W,E}
                if M2 in Mset:
                    if (i+parity)%2==0: up[M].append(M2); indeg[M2]+=1
                    else: up[M2].append(M); indeg[M]+=1
    # rank via BFS from sources; check consistency
    rank={}; ok=True
    for s in Ms:
        if indeg[s]==0 and s not in rank:
            rank[s]=0; dq=[s]
            while dq:
                x=dq.pop()
                for y in up[x]:
                    if y in rank:
                        if rank[y]!=rank[x]+1: ok=False
                    else: rank[y]=rank[x]+1; dq.append(y)
    comps=sum(1 for s in Ms if indeg[s]==0)
    poly=collections.Counter(rank[M] for M in Ms if M in rank)
    P=[poly[k] for k in range(max(poly)+1)] if poly else []
    return P, ok, comps
def cyc_canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
if __name__=='__main__':
    seen=set(); stats=collections.Counter()
    for N in range(2,11):
        for w in itertools.product('AB',repeat=N):
            w=''.join(w); c=cyc_canon(w)
            if c in seen or 'A' not in w or 'B' not in w: continue
            seen.add(c)
            tiles,edges,tp=band(c); Ms=matchings(edges)
            t=trq(c); t1=sum(t)
            res=[]
            for par in (0,1):
                P,ok,comps=heights(tiles,Ms,par)
                res.append((P,ok,comps))
            match=[par for par in (0,1) if res[par][0]==t[1:]+[0]*0 or res[par][0]==t]
            # t has q^... starting coefficient? tr_q has zero constant? keep raw compare after stripping leading zeros
            tz=t[:]; 
            while tz and tz[0]==0: tz.pop(0)
            match=[par for par in (0,1) if res[par][0]==tz]
            key=('count_eq' if len(Ms)==t1 else f'count_diff{len(Ms)-t1}', 'poly_match' if match else 'poly_NO', 'N_even' if N%2==0 else 'N_odd')
            stats[key]+=1
            if not match and stats[key]<=3: print(c, 'tr_q',t,'#M',len(Ms),res)
    for k,v in sorted(stats.items()): print(k,v)
