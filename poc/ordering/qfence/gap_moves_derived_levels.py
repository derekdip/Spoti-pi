import sympy as sp, itertools, math
from functools import lru_cache
q=sp.symbols('q')
R=sp.Matrix([[q,1],[0,1]]); L=sp.Matrix([[q,0],[q,1]])
def canon(g):
    g=tuple(g); rots=[g[i:]+g[:i] for i in range(len(g))]
    rev=g[::-1]; rots+=[rev[i:]+rev[:i] for i in range(len(g))]
    return min(rots)
def pos(p): return all(c>=0 for c in p.all_coeffs())
# Christoffel-tree pairs (X,Y) as matrices, root (R,L) i.e. (B,A); children (X,XY),(XY,Y)
pairs=[('R','L',R,L)]
frontier=[('R','L',R,L)]
for depth in range(2):
    nf=[]
    for (nx,ny,X,Y) in frontier:
        nf+= [(nx,nx+ny,X,X*Y),(nx+ny,ny,X*Y,Y)]
    pairs+=nf; frontier=nf
res=[]
for (nx,ny,X,Y) in pairs[1:]:
    for minority,major in ((X,Y),(Y,X)):
        @lru_cache(None)
        def tg(g):
            M=sp.eye(2)
            for k in g: M=M*minority*major**k
            return sp.Poly(sp.expand(M.trace()),q)
        for mm in (2,3,4):
            bad=0; tot=0
            for g in set(canon(g) for g in itertools.product(range(6),repeat=mm) if 2<=sum(g)<=6):
                for i in range(mm):
                    for j in ((i+1)%mm,(i-1)%mm):
                        a,b=g[i],g[j]
                        if a>=b+2:
                            h=list(g); h[i]-=1; h[j]+=1
                            d=tg(canon(h))-tg(g); tot+=1
                            if not pos(d) or d.is_zero: bad+=1
            res.append((nx,ny,'minority=' + ('X' if minority is X else 'Y'),mm,tot,bad))
for r in res: print(r)
