# Is L(alpha)=chi(S_alpha) strictly convex? Exact via primitive Christoffel words in mpmath.
import mpmath as mp, math, random
from math import gcd
mp.mp.dps=40
def pair(lam,p,mu):
    lam,p,mu=mp.mpf(lam),mp.mpf(p),mp.mpf(mu); r=mp.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    return mp.matrix([[lam,0],[0,1/lam]]), mp.matrix([[p,r],[r,q]])
def L(A,B,m,N):
    d=gcd(m,N); m//=d; N//=d; M=mp.eye(2)
    for t in range(N): M=M*(A if ((t+1)*m)//N-(t*m)//N else B)
    tr=M[0,0]+M[1,1]; rho=(tr+mp.sqrt(tr*tr-4))/2
    return mp.log(rho)/N
random.seed(1)
for trial in range(5):
    lam=1+3*random.random(); p=0.2+3*random.random(); mu=random.uniform(-3,3.9)
    A,B=pair(lam,p,mu)
    N=240; vals=[L(A,B,m,N) for m in range(1,N)]
    sec=[vals[i-1]-2*vals[i]+vals[i+1] for i in range(1,len(vals)-1)]
    mn=min(sec); i=sec.index(mn)
    # also secant test across a rational: L at 1/2 vs mix of 1/2±1/N
    print("mu=%.2f  min second diff %.3e at alpha=%d/%d ; median %.3e"%(mu,mn,i+2,N,sorted(sec)[len(sec)//2]))
