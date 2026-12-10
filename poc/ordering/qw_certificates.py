# Is Q_W = (trW - trC)/(4-mu) a nonnegative integer combination of traces of positive words (plus constants)?
import sympy as sp, itertools, numpy as np
from scipy.optimize import linprog
x,y,z=sp.symbols('x y z')
exec(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'fricke_factor.py')).read().split("mu4=")[0])   # reuse trp,to_xyz,christ,necklaces
mu4=x**2+y**2+z**2-x*y*z-4
cache={}
def T(w):
    if w=='': return sp.Integer(2)
    r=min(w[i:]+w[:i] for i in range(len(w)))
    if r not in cache: cache[r]=to_xyz(trp(r))
    return cache[r]
def basis(maxlen):
    out=['']
    for L in range(1,maxlen+1):
        for n in range(L+1):
            out+= [w for w in necklaces(L-n,n)]
    return sorted(set(out),key=len)
results=[]
for m,n in [(3,3),(4,3),(5,3),(4,4),(5,4),(6,3),(5,5),(7,3),(6,4)]:
    c=christ(m,n); tc=T(c); BS=basis(m+n-2)
    BS=[(u,v) for u in BS for v in BS if u<=v and len(u)+len(v)<=m+n-2 and (u==''or v!='' or True)]
    BS=[(u,v) for (u,v) in BS if not (u=='' and v=='') ] + [('','')]
    polys=[sp.Poly(sp.expand(T(u)*T(v)/(2 if u=='' else 1)/(2 if v=='' else 1)*(1 if (u and v) else 1)),x,y,z) for (u,v) in BS]
    for w in necklaces(m,n):
        d=sp.expand(T(w)-tc)
        if d==0: continue
        q,r=sp.div(sp.Poly(d,x,y,z),sp.Poly(-mu4,x,y,z)); assert r.is_zero
        # LP: Q = sum c_b T(b), c_b>=0
        monos=sorted(set(m_ for p in polys+[q] for m_ in p.monoms()))
        Aeq=np.array([[float(p.coeff_monomial(mo)) for p in polys] for mo in monos])
        beq=np.array([float(q.coeff_monomial(mo)) for mo in monos])
        res=linprog(np.ones(len(BS)),A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*len(BS),method='highs')
        if res.status==0:
            terms=[f"{c:g}*[{b[0] or '1'}][{b[1] or '1'}]" for c,b in zip(res.x,BS) if c>1e-9]
            results.append((m,n,w,True)); print(m,n,w,"Q =", " + ".join(terms))
        else:
            results.append((m,n,w,False)); print(m,n,w,"NO nonneg combination; Q =",q.as_expr())
print("summary: words",len(results),"with nonneg trace-combination:",sum(r[3] for r in results))
