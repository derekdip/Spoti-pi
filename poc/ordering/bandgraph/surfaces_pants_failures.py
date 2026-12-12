"""Thrice-punctured sphere: arc-labelled ordering fails in some gcd>1 classes while the q-version holds."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'surfaces_targeted.py')).read().split('NMIN,NMAX')[0])
def qs(P):
    c=collections.Counter()
    for k,v in P.items(): c[sum(k)]+=v
    return c
name='thrice-punctured sphere'
tris,bound=SURF[name]; starts,run=walker(tris,bound); arcs=['a','b','c']; var={a:i for i,a in enumerate(arcs)}
for (m,n) in [(4,8),(4,10),(6,12),(6,6),(4,4),(3,9),(6,9),(8,10),(6,14),(9,9)]:
    C=balanced(m,n); Cl={}
    for st in starts:
        lab=run(C,st)
        if lab is not None: Cl.setdefault(tuple(collections.Counter(lab)[a] for a in arcs),[]).append(F(C,lab,var))
    if not Cl: print((m,n),'C does not close'); continue
    r=collections.Counter()
    for w in necklaces(m,n):
        if w==C: continue
        for st in starts:
            lab=run(w,st)
            if lab is None: continue
            cnt=tuple(collections.Counter(lab)[a] for a in arcs)
            if cnt not in Cl: continue
            Q=F(w,lab,var); ok=any(ge(P,Q) for P in Cl[cnt])
            qok=all(qs(Cl[cnt][0])[d]>=v for d,v in qs(Q).items())
            r[(ok,qok)]+=1
    print((m,n),'gcd',math.gcd(m,n),'C arc counts',list(Cl),{f'3var {"ok" if a else "FAIL"} / q {"ok" if b else "FAIL"}':v for (a,b),v in r.items()},flush=True)
