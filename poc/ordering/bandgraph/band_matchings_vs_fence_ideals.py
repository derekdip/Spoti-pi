"""Good perfect matchings of band graphs = order ideals of circular fences (tile sets), N=3..10 by default (N=3..12 was also run: 776 words, all match).
Even N (bipartite band, a closed curve on the punctured torus when m = n mod 6): exactly 2 extra
flip-isolated matchings (the non-good ones). Odd N (twisted band): none."""
import os
__file__x=os.path.join(os.path.dirname(os.path.abspath(__file__)),'band_graph.py'); _g={'__file__':__file__x}; exec(open(__file__x).read().split('if __name__')[0], _g); globals().update(_g)
import collections, itertools
def flip_sets(tiles,Ms,parity):
    """return dict matching -> frozenset of flipped tiles from bottom, per component; also isolated list"""
    Mset=set(Ms); up=collections.defaultdict(list); indeg=collections.Counter(); deg=collections.Counter()
    for M in Ms:
        for i,(S,Nn,W,E) in enumerate(tiles):
            if S in M and Nn in M and len({S,Nn,W,E})==4:
                M2=(M-{S,Nn})|{W,E}
                if M2 in Mset:
                    deg[M]+=1; deg[M2]+=1
                    if (i+parity)%2==0: up[M].append((M2,i)); indeg[M2]+=1
                    else: up[M2].append((M,i)); indeg[M]+=1
    iso=[M for M in Ms if deg[M]==0]
    sets={}
    for s in Ms:
        if indeg[s]==0 and deg[s]>0:
            sets[s]=frozenset(); dq=[s]
            while dq:
                x=dq.pop()
                for y,i in up[x]:
                    if y not in sets: sets[y]=sets[x]|{i}; dq.append(y)
    return sets, iso
def fence_ideals(word):
    N=len(word); out=[]
    for bits in itertools.product((0,1),repeat=N):
        ok=True
        for i in range(N):
            a,b=bits[i],bits[(i+1)%N]
            # A: x_i < x_{i+1}: x_{i+1} in => x_i in  ; B: x_i > x_{i+1}: x_i in => x_{i+1} in
            if word[i]=='A' and b==1 and a==0: ok=False;break
            if word[i]=='B' and a==1 and b==0: ok=False;break
        if ok: out.append(frozenset(i for i in range(N) if bits[i]))
    return out
seen=set(); st=collections.Counter()
for N in range(3,11):
    for w in itertools.product('AB',repeat=N):
        c=cyc_canon(''.join(w))
        if c in seen or 'A' not in c or 'B' not in c: continue
        seen.add(c)
        tiles,edges,tp=band(c); Ms=matchings(edges)
        I=fence_ideals(c)
        good=False
        for par in (0,1):
            sets,iso=flip_sets(tiles,Ms,par)
            fam=sorted(map(sorted,sets.values()))
            # compare tile-sets of good matchings with fence ideals up to the symmetry i -> complement? test direct and complement
            Is=sorted(map(sorted,I)); Ic=sorted(sorted(set(range(N))-x) for x in I)
            if (fam==Is or fam==Ic) and len(iso)==(2 if N%2==0 else 0): good=True; how=('direct' if fam==Is else 'complement')
        st[(N%2, good)]+=1
        if not good and st[(N%2,good)]<=2: print('mismatch',c)
print({('N even' if k[0]==0 else 'N odd', 'tile-sets = fence ideals' if k[1] else 'NO'):v for k,v in st.items()})
