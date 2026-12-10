import numpy as np, math, random, collections
exec(open('s0b.py').read().split('stats=collections')[0])
random.seed(5)
def word(A,B,w):
    M=np.eye(2)
    for c in w: M=M@(A if c else B)
    return M
def chris(m,N): return [((t+1)*m)//N-(t*m)//N for t in range(N)]
res=collections.Counter()
for t in range(6000):
    A,B,orient,mu=make_nc()
    P=word(A,B,[random.randint(0,1) for _ in range(random.randint(0,7))]); Q=word(A,B,[random.randint(0,1) for _ in range(random.randint(0,7))])
    AB,BA=A@B,B@A; T=lambda X,Y: np.trace(P@X@Q@Y)
    L,R=T(BA,BA)*T(AB,AB), T(AB,BA)*T(BA,AB)
    if min(T(BA,BA),T(AB,AB),T(AB,BA),T(BA,AB))<=0: res[(orient,'star','nonpositive trace')]+=1; continue
    res[(orient,'star','LHS>RHS (supermodular)' if L>R*(1+1e-12) else ('LHS<RHS (submodular)' if L<R*(1-1e-12) else 'equal'))]+=1
# Farey: rho(XY) vs rho(X)rho(Y) for Christoffel Farey neighbours
fr=collections.Counter()
for t in range(400):
    A,B,orient,mu=make_nc()
    for (a,b,c,d) in [(0,1,1,2),(1,2,1,1),(1,3,1,2),(2,5,1,2),(1,2,2,3),(3,5,2,3)]:
        X=word(A,B,chris(a,b)); Y=word(A,B,chris(c,d)); XY=X@Y
        rX,rY,rXY=[(abs(np.trace(M))+math.sqrt(max(np.trace(M)**2-4,0)))/2 for M in (X,Y,XY)]
        fr[(orient, 'supermult' if rXY>rX*rY*(1+1e-12) else ('submult' if rXY<rX*rY*(1-1e-12) else 'eq'))]+=1
for k in sorted(res): print(k,res[k])
for k in sorted(fr): print(k,fr[k])
