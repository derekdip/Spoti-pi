"""Jensen dominance graph.  Nodes: dihedral classes of cyclic words with m X's out of N.
Edge w -> w' (meaning tr w' <= tr w) if, at some level of the Christoffel tree where both words are
expressed in the same letters (P,Q), the P-run (or Q-run) vector of w' lies in the convex hull of
the dihedral orbit of that of w.  Question: does every node reach the Christoffel word?"""
import numpy as np, itertools, sys
from scipy.optimize import linprog
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def dcanon(w): return min(canon(w),canon(tuple(reversed(w))))
def christ(m,N): return tuple(1 if ((t+1)*m)//N-(t*m)//N==1 else 0 for t in range(N))
def runs(w,letter):
    other=1-letter; j=w.index(other); w=w[j+1:]+w[:j+1]; k=[]; c=0
    for x in w:
        if x==letter: c+=1
        else: k.append(c); c=0
    return tuple(k)
def dorbit(k):
    n=len(k); o=[k[i:]+k[:i] for i in range(n)]; o+=[tuple(reversed(x)) for x in o]; return sorted(set(o))
def levels(w):
    """list of (signature, word-at-level) down the tree; signature = tuple of substitution data"""
    out=[]; sig=(); cur=w
    while True:
        m=sum(cur); N=len(cur)
        out.append((sig,cur))
        if m==0 or m==N: break
        maj=1 if m>=N-m else 0; r=runs(cur,maj); a=min(r)
        if max(r)-a>1: break
        new=tuple(1 if k==a+1 else 0 for k in r)
        sig=sig+((maj,a),); cur=new
    return out
def hull(c,orb):
    V=np.array(orb,float).T; nv=V.shape[1]
    r=linprog(np.zeros(nv),A_eq=np.vstack([V,np.ones(nv)]),b_eq=np.concatenate([np.array(c,float),[1]]),bounds=[(0,None)]*nv,method='highs')
    return r.status==0
if __name__=="__main__":
  pass
Nmax=int(sys.argv[1]) if __name__=="__main__" else 3; total=0; unreach=0; ex=[]
for N in range(4,Nmax+1):
    for m in range(1,N):
        nodes=set()
        for pos in itertools.combinations(range(N),m):
            w=[0]*N
            for p in pos: w[p]=1
            nodes.add(dcanon(tuple(w)))
        nodes=sorted(nodes); C=dcanon(christ(m,N))
        L={w:levels(w) for w in nodes}
        # index by (signature, letter) -> list of (word, runvector)
        groups={}
        for w in nodes:
            for sig,cur in L[w]:
                if sum(cur) in (0,len(cur)): continue
                for letter in (0,1):
                    groups.setdefault((sig,letter,sum(cur),len(cur)),[]).append((w,runs(cur,letter)))
        adj={w:set() for w in nodes}
        for key,lst in groups.items():
            for w,k in lst:
                orb=dorbit(k)
                for w2,k2 in lst:
                    if w2!=w and w2 not in adj[w] and hull(k2,orb): adj[w].add(w2)
        # reverse reachability to C
        rev={w:set() for w in nodes}
        for w in nodes:
            for v in adj[w]: rev[v].add(w)
        seen={C}; st=[C]
        while st:
            v=st.pop()
            for u in rev[v]:
                if u not in seen: seen.add(u); st.append(u)
        total+=len(nodes)-1; bad=[w for w in nodes if w not in seen]
        unreach+=len(bad)
        for b in bad[:2]: ex.append((m,N,''.join('A' if x else 'B' for x in b)))
    print(f"N<={N}: non-Christoffel classes {total}, NOT reaching Christoffel: {unreach}",flush=True)
print("examples:",ex[:20])
