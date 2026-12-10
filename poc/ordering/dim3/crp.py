"""Dominance graph with Jensen edges (all levels, both letters) + half-reflection edges:
if reflecting V about an axis gives sym_1(V) = V (up to dihedral), then tr V <= tr sym_2(V).
Q: does every word reach Christoffel?  Also: half-RP edges alone (valid for ALL PD pairs!)."""
import numpy as np, itertools, sys, io, contextlib, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    sys.argv_save=sys.argv; sys.argv=['x','3']; from jgraph import canon,dcanon,christ,runs,dorbit,levels,hull; sys.argv=sys.argv_save
S=lambda w:''.join('A' if x else 'B' for x in w)
def sym_pairs(V):
    N=len(V); out=[]
    for c in range(N):
        sig=lambda i:(c-i)%N
        fixed=[i for i in range(N) if sig(i)==i]
        s1=[i for i in range(N) if i not in fixed and ((2*i-c)%(2*N))< N]
        s2=[i for i in range(N) if i not in fixed and i not in s1]
        W1=list(V); W2=list(V)
        for i in s2: W1[i]=V[sig(i)]
        for i in s1: W2[i]=V[sig(i)]
        out.append((dcanon(tuple(W1)),dcanon(tuple(W2))))
    return out
Nmax=int(sys.argv[1]); USEJ=sys.argv[2]=='J' if len(sys.argv)>2 else True
tot=0; bad=0; ex=[]
for N in range(4,Nmax+1):
    for m in range(1,N):
        nodes=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            nodes.add(dcanon(tuple(w)))
        nodes=sorted(nodes); C=dcanon(christ(m,N)); adj={w:set() for w in nodes}
        if USEJ:
            groups={}
            for w in nodes:
                for sig,cur in levels(w):
                    if sum(cur) in (0,len(cur)): continue
                    for letter in (0,1): groups.setdefault((sig,letter,sum(cur),len(cur)),[]).append((w,runs(cur,letter)))
            for key,lst in groups.items():
                for w,k in lst:
                    orb=dorbit(k)
                    for w2,k2 in lst:
                        if w2!=w and hull(k2,orb): adj[w].add(w2)
        for V in nodes:
            for W1,W2 in sym_pairs(V):
                if W1==V and W2!=V: adj[W2].add(V)
                if W2==V and W1!=V: adj[W1].add(V)
        rev={w:set() for w in nodes}
        for w in nodes:
            for v in adj[w]: rev[v].add(w)
        SP={V:sym_pairs(V) for V in nodes}
        seen={C}; st=[C]
        while st:
            while st:
                v=st.pop()
                for u in rev[v]:
                    if u not in seen: seen.add(u); st.append(u)
                # C-anchored RP: certified V reflecting to (C,W) certifies W
                for W1,W2 in SP[v]:
                    for a,b in ((W1,W2),(W2,W1)):
                        if a==C and b not in seen: seen.add(b); st.append(b)
        miss=[w for w in nodes if w not in seen]; tot+=len(nodes)-1; bad+=len(miss)
        ex+= [(m,N,S(w)) for w in miss[:2]]
    print(f"{'J+CRP' if USEJ else 'CRP only'} N<={N}: classes {tot}, not reaching C: {bad}",flush=True)
print(ex[:12])
