"""Exact certificates for local count-preserving moves on the once-punctured torus (arc-labelled F-polynomials).

Head  A B^L A B^M A B^R A  (rest P arbitrary), labels: +1 after A, -1 after B (mod 3).
F_new - F_old = tr(E P),  E = H_new - H_old.  If every entry of E (or of l*E*f, with f, l the rest's
first/last letter steps) lies in N[y0,y1,y2], the move raises F coefficientwise for every such rest.

Gap lengths are affine in parameters x >= 0 with step 3, so each entry is a polynomial in pi^x
(pi = y0*y1*y2) of bounded degree.  Certificates, per entry:
  (a) q-Newton interpolation in the bases {pi^(e_k x) [x choose k]_pi}, all coefficients in N[y];
  (b) fallback: pure exponential fit  sum_j c_j pi^(j.x)  with all c_j in N[y] (sympy).
Both are checked on a grid larger than the degree bound, which pins the function down exactly.

Moves (B-gaps between consecutive A's; L, M, R consecutive):
  PINCH  (L,M,R) -> (L-1, M+2, R-1)   when M = 0 mod 3 and L, R >= M+2.
         Proved for all lengths except L = R = M+2 with M >= 3, which is proved when both outer
         neighbouring gaps are nonempty (rest starts and ends with B); otherwise E has negative entries.
  SPREAD (L,M,R) -> (L+1, M-2, R+1)   when M = 2 mod 3 and L, R <= M-2.  (run with argument 'spread';
         slow: about 5 minutes per family with sympy, 18 families.)
Usage: python3 -I local_moves_certificate.py [pinch|spread]
"""
import itertools, sys
def padd(a,b,s=1):
    r=dict(a)
    for k,v in b.items():
        r[k]=r.get(k,0)+s*v
        if r[k]==0: del r[k]
    return r
def pmul(a,b):
    r={}
    for k1,v1 in a.items():
        for k2,v2 in b.items():
            k=(k1[0]+k2[0],k1[1]+k2[1],k1[2]+k2[2]); r[k]=r.get(k,0)+v1*v2
    return {k:v for k,v in r.items() if v}
ONE={(0,0,0):1}; ZERO={}
PI={(1,1,1):1}
def Y(l): e=[0,0,0]; e[l]=1; return {tuple(e):1}
def mmul(A,B): return [[padd(pmul(A[i][0],B[0][j]),pmul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def msub(A,B): return [[padd(A[i][j],B[i][j],-1) for j in range(2)] for i in range(2)]
STEP={}
for l in range(3):
    # diag(1,y_l) * K
    STEP[(l,'A')]=[[ONE,ZERO],[Y(l),Y(l)]]
    STEP[(l,'B')]=[[ONE,ONE],[ZERO,Y(l)]]
memo={}
def hm(word,l0):
    key=(word,l0)
    if key in memo: return memo[key]
    # build incrementally from prefix cache
    if len(word)==0: res=([[ONE,ZERO],[ZERO,ONE]],l0%3)
    else:
        M,l=hm(word[:-1],l0); c=word[-1]
        res=(mmul(M,STEP[(l,c)]),(l+(1 if c=='A' else -1))%3)
    memo[key]=res; return res
def nn(p): return all(v>0 for v in p.values())
def br(n):
    r={}; 
    for t in range(n): r[(t,t,t)]=1
    return r
def pipow(n): return {(n,n,n):1}
def form(c,g0,g1,n):
    if c=='U': return padd(g0,pmul(br(n),padd(g1,g0,-1)))
    return padd(pmul(pipow(n),g0),pmul(br(n),padd(g1,pmul(PI,g0),-1)))
def split(c,g0,g1): return (g0,padd(g1,g0,-1)) if c=='U' else (g0,padd(g1,pmul(PI,g0),-1))
def head(gaps): return ''.join('A'+'B'*g for g in gaps)+'A'
from functools import lru_cache
@lru_cache(None)
def qbin(n,k):
    if k<0 or k>n: return ()
    if k==0 or k==n: return tuple(sorted({(0,0,0):1}.items()))
    a=dict(qbin(n-1,k-1)); b=dict(qbin(n-1,k))
    return tuple(sorted(padd(a,pmul(pipow(k),b)).items()))   # [n,k]=[n-1,k-1]+q^k[n-1,k]
def basis(kind,d,n,k):
    b=dict(qbin(n,k)) if k<=n else {}
    if kind=='U': return b
    return pmul(pipow((d-k)*n),b)
def interp(vals,kind,d):
    """vals[n] for n=0..d -> coefficients c_k with f(n)=sum_k c_k*basis(n,k) (unitriangular)."""
    c=[]
    for n in range(d+1):
        r=vals[n]
        for k in range(n): r=padd(r,pmul(c[k],basis(kind,d,n,k)),-1)
        # basis(n,n)= pi^{(d-n)n} for 'P'
        lead=basis(kind,d,n,n)
        if lead!={(0,0,0):1}:
            # divide r by monomial lead
            (e,_),=lead.items(); q={}
            for kk,v in r.items():
                kk2=tuple(a-b for a,b in zip(kk,e))
                if min(kk2)<0: return None
                q[kk2]=v
            r=q
        c.append(r)
    return c
def basis_e(e,n,k):
    b=dict(qbin(n,k)) if k<=n else {}
    return pmul(pipow(e[k]*n),b)
def interp_e(vals,e,d):
    c=[]
    for n in range(d+1):
        r=vals[n]
        for k in range(n): r=padd(r,pmul(c[k],basis_e(e,n,k)),-1)
        ex=e[n]*n; q={}
        for kk,v in r.items():
            kk2=tuple(a-ex for a in kk)
            if min(kk2)<0: return None
            q[kk2]=v
        c.append(q)
    return c
def evecs(d): return list(itertools.product(*[range(d-k+1) for k in range(d+1)]))
def certify_e(gapfun,newfun,degs,sandwich=None,verbose=False):
    nv=len(degs); grid=list(itertools.product(*[range(d+2) for d in degs]))
    tot=0; fails=[]; used=[]
    opts=[evecs(d) for d in degs]
    for l0 in range(3):
        Es={}
        for x in grid:
            old=gapfun(x); new=newfun(*old)
            Ho,lo=hm(head(old),l0); Hn,ln=hm(head(new),l0); assert lo==ln
            E=msub(Hn,Ho)
            if sandwich: E=sandwich(E,l0,lo)
            Es[x]=E
        for i,k in itertools.product(range(2),repeat=2):
            v={x:Es[x][i][k] for x in grid}; tot+=1; ok=False
            if not any(v.values()): continue
            for es in itertools.product(*opts):
                def rec(d,prefix):
                    if d==nv: return [v[tuple(prefix)]]
                    subs=[rec(d+1,prefix+[n]) for n in range(degs[d]+1)]
                    if any(s is None for s in subs): return None
                    per=[]
                    for j in range(len(subs[0])):
                        cs=interp_e([s[j] for s in subs],es[d],degs[d])
                        if cs is None: return None
                        per.append(cs)
                    return [per[j][kk] for kk in range(degs[d]+1) for j in range(len(per))]
                co=rec(0,[])
                if co is None or not all(nn(c) or not c for c in co): continue
                def val(x):
                    total={}; idx=0
                    for ks in itertools.product(*[range(dd+1) for dd in degs]):
                        term=co[idx]; idx+=1
                        for dv,kk in enumerate(ks): term=pmul(term,basis_e(es[dv],x[dv],kk))
                        total=padd(total,term)
                    return total
                if any(padd(val(x),v[x],-1) for x in grid): continue
                ok=True; used.append(es); break
            if not ok: fails.append((l0,i,k))
    return tot,tot-len(fails),fails
import sympy as sp, time
Y=sp.symbols('y0 y1 y2'); Pp=Y[0]*Y[1]*Y[2]; T_=sp.symbols('t')
def tosp(p): return sum(v*Y[0]**k[0]*Y[1]**k[1]*Y[2]**k[2] for k,v in p.items()) if p else sp.Integer(0)
def interp1(vals):
    """values at x=0..d -> coefficients c_j of t^j, t=pi^x, via Newton divided differences in nodes pi^x"""
    d=len(vals)-1; nodes=[Pp**x for x in range(d+1)]
    poly=sp.interpolate(list(zip(nodes,vals)),T_)
    poly=sp.Poly(sp.together(poly).as_numer_denom()[0],T_) , sp.together(poly).as_numer_denom()[1]
    num,den=poly
    cs=[sp.cancel(num.coeff_monomial(T_**j)/den) for j in range(d+1)]
    return cs
def expcert(gapfun,newfun,degs,sandwich=None,entries=None):
    nv=len(degs); grid=list(itertools.product(*[range(d+1) for d in degs]))
    check=list(itertools.product(*[range(d+2) for d in degs]))
    out=[]
    for l0 in range(3):
        Es={}
        for x in check:
            old=gapfun(x); new=newfun(*old); Ho,lo=hm(head(old),l0); E=msub(hm(head(new),l0)[0],Ho)
            if sandwich: E=sandwich(E,l0,lo)
            Es[x]=E
        for i,k in itertools.product(range(2),repeat=2):
            if entries and (l0,i,k) not in entries: continue
            v={x:sp.expand(tosp(Es[x][i][k])) for x in check}
            # tensor interpolation: coefficient array c[j0,j1,..]
            def rec(d,prefix):
                if d==nv: return {():v[tuple(prefix)]}
                subs=[rec(d+1,prefix+[n]) for n in range(degs[d]+1)]
                res={}
                for key in subs[0]:
                    cs=interp1([s[key] for s in subs])
                    for j,cj in enumerate(cs): res[(j,)+key]=cj
                return res
            co=rec(0,[])
            polyok=all(sp.denom(sp.together(c))==1 for c in co.values())
            pos=polyok and all(sp.expand(c)==0 or all(z>0 for z in sp.Poly(sp.expand(c),*Y).coeffs()) for c in co.values())
            # verify on extended grid
            ver=all(sp.expand(sum(c*Pp**sum(j*xx for j,xx in zip(key,x)) for key,c in co.items())-v[x])==0 for x in check)
            out.append(((l0,i,k),pos and ver))
    return out
def expfit_1d(vals):   # values f(x0+0..), pure exponential coefficients (sympy), used as fallback
    return interp1(vals)
def pinch_all():
    newp=lambda L,M,R:(L-1,M+2,R-1)
    fam=[]
    for s,t in itertools.product(range(3),repeat=2):
        if (s,t) in ((0,0),(0,1),(1,0)): continue
        fam.append((f's={s},t={t}', (lambda x,s=s,t=t:(3*x[0]+2+3*x[1]+s,3*x[0],3*x[0]+2+3*x[2]+t)), (3,1,1), None))
    fam+= [('s=t=0, lambda>=1', lambda x:(3*x[0]+5+3*x[1],3*x[0],3*x[0]+2+3*x[2]), (3,1,1), None),
           ('s=t=0, lambda=0, rho>=1', lambda x:(3*x[0]+2,3*x[0],3*x[0]+5+3*x[1]), (3,1), None),
           ('(2,0,2)', lambda x:(2,0,2), (0,), None),
           ('s=0,t=1, lambda>=1', lambda x:(3*x[0]+5+3*x[1],3*x[0],3*x[0]+3+3*x[2]), (3,1,1), None),
           ('s=1,t=0, rho>=1', lambda x:(3*x[0]+3+3*x[1],3*x[0],3*x[0]+5+3*x[2]), (3,1,1), None),
           ('L=M+2,R=M+6+3rho', lambda x:(3*x[0]+2,3*x[0],3*x[0]+6+3*x[1]), (3,1), None),
           ('L=M+6+3la,R=M+2', lambda x:(3*x[0]+6+3*x[1],3*x[0],3*x[0]+2), (3,1), None),
           ('L=M+2,R=M+3', lambda x:(3*x[0]+2,3*x[0],3*x[0]+3), (3,), None),
           ('L=M+3,R=M+2', lambda x:(3*x[0]+3,3*x[0],3*x[0]+2), (3,), None),
           ('boundary L=R=M+2, M>=3, outer gaps nonempty', lambda x:(3*x[0]+5,3*x[0]+3,3*x[0]+5), (3,),
              lambda E,l0,le: mmul(mmul(STEP[((l0+1)%3,'B')],E),STEP[(le,'B')]))]
    allok=True
    for name,g,d,sw in fam:
        tot,c,f=certify_e(g,newp,d,sandwich=sw)
        if f:   # fallback (b) on the remaining entries
            r=expcert(g,newp,d,sandwich=sw,entries=set(f))
            c+=sum(1 for _,b in r if b)
        print(f'  PINCH {name}: {c}/{tot}',flush=True); allok&=(c==tot)
    print('PINCH certified in all families:',allok)
def spread_all():
    newsp=lambda L,M,R:(L+1,M-2,R+1); allok=True
    for c2,c4 in itertools.product(range(3),repeat=2):
        for case in ('L>=R','R>=L'):
            def g(x,c2=c2,c4=c4,case=case):
                small=3*x[0]+c2; big=small+3*x[1]+c4
                M=big+2; M+=(2-M)%3; M+=3*x[2]
                return (big,M,small) if case=='L>=R' else (small,M,big)
            r=expcert(g,newsp,(3,2,1)); ok=sum(1 for _,b in r if b)
            print(f'  SPREAD {c2},{c4},{case}: {ok}/{len(r)}',flush=True); allok&=(ok==len(r))
    print('SPREAD certified in all families:',allok)
if __name__=='__main__':
    (spread_all if len(sys.argv)>1 and sys.argv[1]=='spread' else pinch_all)()
