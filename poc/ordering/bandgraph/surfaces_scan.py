"""Closed curves on several triangulated surfaces, from their left/right turn sequences.
Usage: python3 -I surfaces_scan.py NMAX "surface1,surface2"  (default: all surfaces, NMAX=12)
Each triangle is a ccw triple of arc names; a turn A (left) exits through the next side, B (right) the previous one."""
import itertools, collections, math, sys
# ---- surfaces as triangulations: list of triangles, each a ccw triple of arc names; arcs in BOUND are boundary
SURF={
 'punctured torus':   ([('a','b','c'),('a','b','c')], set()),
 'thrice-punctured sphere': ([('a','b','c'),('a','c','b')], set()),
 'four-punctured sphere': ([('12','23','13'),('13','34','14'),('14','24','12'),('23','24','34')], set()),
 'annulus (1+1 marked pts)': ([('o','a1','a2'),('a2','i','a1')], {'o','i'}),
}
def fix_tet():
    # tetrahedron faces oriented consistently: (1,2,3),(1,3,4),(1,4,2),(2,4,3); side list = edges in ccw order
    faces=[(1,2,3),(1,3,4),(1,4,2),(2,4,3)]
    return [tuple(''.join(map(str,sorted((f[i],f[(i+1)%3])))) for i in range(3)) for f in faces]
SURF['four-punctured sphere']=(fix_tet(), set())
def walker(tris,bound):
    occ=collections.defaultdict(list)
    for t,tri in enumerate(tris):
        for k,a in enumerate(tri): occ[a].append((t,k))
    def other(a,t,k):
        o=[x for x in occ[a] if x!=(t,k)]; return o[0]
    starts=[]
    for a,lst in occ.items():
        if a in bound: continue
        for (t,k) in lst: starts.append((a,t,k))   # crossing arc a, entering triangle t through side k
    def run(word,start):
        a,t,k=start; labels=[a]
        for i,c in enumerate(word):
            k2=(k+1)%3 if c=='A' else (k-1)%3
            a2=tris[t][k2]
            if a2 in bound: return None
            t2,kk=other(a2,t,k2); a,t,k=a2,t2,kk
            labels.append(a)
        if (a,t,k)!=start: return None
        return labels[:-1]
    return starts, run
def F(word,labels,var):
    N=len(word); nv=len(var); tot=collections.Counter()
    for s0 in (0,1):
        e0=[0]*nv; e0[var[labels[0]]]+=s0
        cur={s0:collections.Counter({tuple(e0):1})}
        for i in range(N):
            nxt=collections.defaultdict(collections.Counter)
            for s,poly in cur.items():
                for t in (0,1):
                    c=word[i]
                    if c=='A' and s==0 and t==1: continue
                    if c=='B' and s==1 and t==0: continue
                    if i==N-1:
                        if t==s0: nxt[t].update(poly)
                    else:
                        j=var[labels[i+1]]
                        for k,v in poly.items():
                            k2=list(k); k2[j]+=t; nxt[t][tuple(k2)]+=v
            cur=nxt
        tot.update(cur.get(s0,{}))
    return {k:v for k,v in tot.items() if v}
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def balanced(m,n):
    g=math.gcd(m,n); m0,n0=m//g,n//g
    w=''.join('A' if math.floor(k*m0/(m0+n0))>math.floor((k-1)*m0/(m0+n0)) else 'B' for k in range(1,m0+n0+1))
    return canon(w*g)
def ge(P,Q):
    return all(P.get(k,0)>=v for k,v in Q.items())
def study(name,NMAX):
    tris,bound=SURF[name]; starts,run=walker(tris,bound)
    arcs=sorted({a for tri in tris for a in tri if a not in bound}); var={a:i for i,a in enumerate(arcs)}
    curves=collections.defaultdict(dict)  # class key -> {polykey: (word,poly)}
    nwords=collections.Counter()
    for N in range(2,NMAX+1):
        seen=set()
        for w in itertools.product('AB',repeat=N):
            w=''.join(w); c=canon(w)
            if c in seen: continue
            seen.add(c)
            for st in starts:
                lab=run(c,st)
                if lab is None: continue
                P=F(c,lab,var)
                cnt=tuple(collections.Counter(lab)[a] for a in arcs)
                key=(c.count('A'),c.count('B'),cnt)
                curves[key][tuple(sorted(P.items()))]=(c,P); nwords[N]+=1
    stats=collections.Counter(); ex=[]
    for key,d in curves.items():
        m,n,cnt=key; C=balanced(m,n) if m and n else None
        items=list(d.values())
        words_in=set(w for w,_ in items)
        if len(words_in)<2: stats['class has <2 distinct words']+=1; continue
        Cs=[P for w,P in items if w==C]
        if not Cs:
            # is there a word dominating all?
            byw=collections.defaultdict(list)
            for w,P in items: byw[w].append(P)
            tops=[w for w in byw if all(any(ge(P,Q) for P in byw[w]) for w2,Q in items if w2!=w)]
            stats['no balanced word in class; unique top exists' if tops else 'no balanced word in class; no top']+=1
            if tops: ex.append(('top-not-balanced',key,tops[0],C))
            continue
        ok=all(any(ge(PC,Q) for PC in Cs) for w,Q in items if w!=C)
        stats['balanced dominates class' if ok else 'balanced FAILS']+=1
        if not ok:
            bad=[w for w,Q in items if w!=C and not any(ge(PC,Q) for PC in Cs)]
            ex.insert(0,('fail',key,C,'gcd',math.gcd(m,n),'not dominated:',sorted(set(bad)), 'totals C',sum(Cs[0].values()),[sum(Q.values()) for w,Q in items if w in bad][:2]))
    print(f'== {name}: closed (word,start) pairs by length {dict(nwords)}')
    for k,v in sorted(stats.items()): print('   ',k,v)
    for e in ex[:6]: print('   e.g.',e)
if __name__=='__main__':
    names=sys.argv[2].split(',') if len(sys.argv)>2 else list(SURF)
    for name in names: study(name,int(sys.argv[1]) if len(sys.argv)>1 else 12)
