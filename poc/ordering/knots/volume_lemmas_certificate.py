"""Computer-assisted proof of the transfer and split lemmas for all words of length <= NMAX (default 12).

vol(T_W) = max of Gueritaud's volume functional V_W over the angle polytope P_W, and V_W is concave
(Gueritaud-Futer, Geom. Topol. 10 (2006)). For a feasible point w0 found numerically:
    lower bound  vol >= V(w0)
    upper bound  vol <= V(w0) + sum_i max( g_i*(0 - w0_i), g_i*(pi/2 - w0_i) ),  g = grad V(w0),
because P_W lies in the box [0, pi/2]^N (range condition). Bounds are evaluated in 40-digit mpmath
(Clausen function mpmath.clsin). A move W -> W' is certified when lower(W') > upper(W).
Result (NMAX=12): 1,086/1,086 transfers and 4,668/4,668 splits certified; the bounds are within
1.3e-6 of each other, and the tightest certified gap is 0.0385.
Needs numpy, scipy, mpmath. Usage: python3 -I volume_lemmas_certificate.py 12
"""
import numpy as np, math, itertools, collections, sys, mpmath
from scipy.optimize import minimize
mpmath.mp.dps=40
import os
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'volume_moves.py')).read()
src=_s[:_s.rindex("if __name__")].replace('import snappy','')
exec(src.split('@lru_cache')[0]+'\n'+'def blocks'+src.split('def blocks')[1])
# angle map: angles = A w + c, rows (x_i,y_i,z_i)
def amap(W):
    N=len(W); A=np.zeros((3*N,N)); c=np.zeros(3*N)
    for i in range(N):
        im,ip=(i-1)%N,(i+1)%N
        if W[i-1]==W[i]: rx={im:1,ip:1}; ry={i:2,im:-1,ip:-1}
        else: rx={im:1,i:1,ip:-1}; ry={i:1,ip:1,im:-1}
        for k,v in rx.items(): A[3*i,k]+=v
        for k,v in ry.items(): A[3*i+1,k]+=v
        A[3*i+2,i]=-2; c[3*i+2]=math.pi
    return A,c
ZN=[float(mpmath.zeta(2*n)/(n*(2*n+1))) for n in range(1,40)]
def cl2(t):
    t=(t+math.pi)%(2*math.pi)-math.pi
    if t==0: return 0.0
    s=t-t*math.log(abs(t)); u=(t/(2*math.pi))**2; p=t
    for n in range(39): p*=u; s+=ZN[n]*p
    return s
def Vf(w,A,c): ang=A@w+c; return sum(0.5*cl2(2*a) for a in ang)
def gV(w,A,c): ang=A@w+c; return A.T@np.array([-math.log(max(abs(2*math.sin(a)),1e-300)) for a in ang])
def start(W):
    N=len(W); H=[i for i in range(N) if W[i-1]!=W[i]]; w=np.zeros(N)
    for t,j in enumerate(H):
        k=H[(t+1)%len(H)]+(N if t==len(H)-1 else 0)
        for i in range(j,k): w[i%N]=math.pi/3+(i-j)*(k-i)/(k-j)**2
    return w
def opt(W):
    A,c=amap(W); N=len(W)
    cons={'type':'ineq','fun':lambda w:A@w+c,'jac':lambda w:A}
    r=minimize(lambda w:-Vf(w,A,c),start(W),jac=lambda w:-gV(w,A,c),constraints=[cons],method='SLSQP',options={'ftol':1e-15,'maxiter':2000})
    return r.x,A,c
def bounds(W):
    w,A,c=opt(W); ang=A@w+c
    assert min(ang)>0, (W,min(ang))
    mw=[mpmath.mpf(x) for x in w]; N=len(W)
    angm=[sum(A[r,k]*mw[k] for k in range(N) if A[r,k])+(mpmath.pi if c[r] else 0) for r in range(3*N)]
    assert min(angm)>0
    V=sum(mpmath.clsin(2,2*a)/2 for a in angm)
    lp=[-mpmath.log(abs(2*mpmath.sin(a))) for a in angm]
    g=[sum(A[r,k]*lp[r] for r in range(3*N) if A[r,k]) for k in range(N)]
    slack=sum(max(gk*(0-wk), gk*(mpmath.pi/2-wk)) for gk,wk in zip(g,mw))
    return V, V+slack
B={}
def bd(W):
    if W not in B: B[W]=bounds(W)
    return B[W]
S=collections.Counter(); worst=[]
Nmax=int(sys.argv[1])
for N in range(4,Nmax+1):
    for w in all_words(N):
        lo,up=bd(w)
        for kind,gen in (('transfer',transfers),('split',splits)):
            for _,w2 in gen(blocks(w)):
                lo2,_=bd(w2); ok=lo2>up; S[(kind,ok)]+=1
                worst.append((float(lo2-up),kind,w,w2))
    print(N,dict(S),'max slack so far %.2e'%max(float(u-l) for l,u in B.values()),flush=True)
worst.sort(); print('tightest certified gaps',worst[:3])
