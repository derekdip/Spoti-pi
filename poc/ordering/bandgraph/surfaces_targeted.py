"""Targeted check: words with the balanced word's turn counts and arc counts, N in [NMIN, NMAX].
Usage: python3 -I surfaces_targeted.py 15 18 "punctured torus,thrice-punctured sphere,four-punctured sphere" """
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'surfaces_scan.py')).read().split('if __name__')[0])
import sys
def necklaces(m,n):
    out=set()
    for pos in itertools.combinations(range(m+n),m):
        w=['B']*(m+n)
        for p in pos: w[p]='A'
        out.add(canon(''.join(w)))
    return out
NMIN,NMAX=int(sys.argv[1]),int(sys.argv[2]); names=sys.argv[3].split(',')
for name in names:
    tris,bound=SURF[name]; starts,run=walker(tris,bound)
    arcs=sorted({a for tri in tris for a in tri if a not in bound}); var={a:i for i,a in enumerate(arcs)}
    tot=collections.Counter(); fails=[]
    for N in range(NMIN,NMAX+1):
        for m in range(2,N-1):
            n=N-m
            C=balanced(m,n)
            Cl={}
            for st in starts:
                lab=run(C,st)
                if lab is not None:
                    cnt=tuple(collections.Counter(lab)[a] for a in arcs)
                    Cl.setdefault(cnt,[]).append(F(C,lab,var))
            if not Cl: continue
            g=math.gcd(m,n)
            for w in necklaces(m,n):
                if w==C: continue
                for st in starts:
                    lab=run(w,st)
                    if lab is None: continue
                    cnt=tuple(collections.Counter(lab)[a] for a in arcs)
                    if cnt not in Cl: continue
                    Q=F(w,lab,var)
                    ok=any(ge(P,Q) for P in Cl[cnt])
                    tot[('coprime' if g==1 else 'gcd>1', ok)]+=1
                    if not ok: fails.append(((m,n),g,w))
    print('==',name, {f'{k[0]}, {"dominated" if k[1] else "NOT dominated"}':v for k,v in sorted(tot.items())}, flush=True)
    for f in sorted(set(fails))[:8]: print('    fail',f)
