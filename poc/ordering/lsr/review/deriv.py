import mpmath as mp, random
from math import gcd
mp.mp.dps=50
exec(open('indep.py').read().split('# example pair')[0])
random.seed(1)
def randpair():
    while True:
        l=mp.e**random.uniform(0.05,1.5); p=mp.e**random.uniform(-2,2); r=mp.e**random.uniform(-2,1.5)
        A=mp.matrix([[l,0],[0,1/l]]); B=mp.matrix([[p,r],[r,(1+r*r)/p]])
        # random conjugation
        G=mp.matrix([[random.uniform(-2,2) for _ in range(2)] for _ in range(2)])
        if abs(mp.det(G))<0.3: continue
        Gi=G**-1
        return l,p,G*A*Gi,G*B*Gi
worst=0
for trial in range(15):
    l,p,A,B=randpair()
    x,y,z=tr(A),tr(B),tr(A*B); mu=x*x+y*y+z*z-x*y*z
    rB=rho(y)
    d0=mp.log((z-x/rB)/(rB**2-1)); d1=mp.log(l/p)
    N=400
    c0=(Lf(1,N,A,B)-Lf(0,1,A,B))*N; c1=(Lf(1,1,A,B)-Lf(N-1,N,A,B))*N
    # kinks at a few p/q via chords
    errs=[]
    for (pp,q) in [(1,2),(1,3),(2,3),(2,5),(3,7)]:
        zz=tr(prod(christ(pp,q),A,B)); K=q*mp.log((zz*zz-mu)/(zz*zz-4))
        # right/left chords with neighbors at large M
        M=300*q
        # find m with m/M just above/below pp/q, gcd 1
        m=(pp*M)//q+1
        while gcd(m,M)!=1: m+=1
        mr=m; m=(pp*M)//q-1
        while gcd(m,M)!=1: m-=1
        ml=m; Lc=Lf(pp,q,A,B)
        R=(Lf(mr,M,A,B)-Lc)/(mp.mpf(mr)/M-mp.mpf(pp)/q); Lft=(Lc-Lf(ml,M,A,B))/(mp.mpf(pp)/q-mp.mpf(ml)/M)
        errs.append(float((R-Lft)/K-1))
    print(f"mu={float(mu):8.3f} L'(0+) err={float(c0-d0):.2e}  L'(1-) err={float(c1-d1):.2e} rel kink err={['%.1e'%e for e in errs]}")
