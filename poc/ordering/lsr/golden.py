"""Explicit non-finiteness example for the LOWER spectral radius.
Pair: A=diag(2,1/2), B=[[1,1],[1,2]]  (crossing: mu=7/4).  Family {A, tB}.
alpha*(t) irrational  <=>  finiteness fails.  For alpha = golden 1/phi^2 = (3-sqrt5)/2, the unique
t* with alpha*(t*)=alpha is exp L'(alpha), computed as the common limit of the one-sided derivatives
at the Fibonacci convergents F_{k-2}/F_k (Christoffel tree path L,R,L,R,... ).
Also reports alpha*(1) for the unscaled pair, and verifies rho_low numerically by brute force."""
import mpmath as mp, itertools
mp.mp.dps=80
A=mp.matrix([[2,0],[0,mp.mpf(1)/2]]); B=mp.matrix([[1,1],[1,2]])
tr=lambda M:M[0,0]+M[1,1]; rho=lambda t:(t+mp.sqrt(t*t-4))/2
x,y,z=tr(A),tr(B),tr(A*B); mu=x*x+y*y+z*z-x*y*z; print("mu =",mu)
def derivs(X,Y,a,b,c,d):
    """at mediant p/q of Farey parents X(a/b),Y(c/d): returns (L'(p/q-),L'(p/q+))"""
    C=X*Y; q=b+d; rc=rho(tr(C))
    gX=(tr(X*C)-tr(X)/rc)/(rc-1/rc); gY=(tr(C*Y)-tr(Y)/rc)/(rc-1/rc)
    right=q*mp.log(gY)-d*mp.log(rc); left=b*mp.log(rc)-q*mp.log(gX)
    return left,right
# descend the Stern-Brocot tree towards alpha
def descend(alpha,steps):
    X,Y,a,b,c,d=B,A,0,1,1,1; out=[]
    for _ in range(steps):
        p,q=a+c,b+d; lo,hi=derivs(X,Y,a,b,c,d); out.append((p,q,lo,hi))
        if alpha<mp.mpf(p)/q: X,Y,a,b,c,d=X,X*Y,a,b,p,q
        else: X,Y,a,b,c,d=X*Y,Y,p,q,c,d
    return out
g=(3-mp.sqrt(5))/2
seq=descend(g,40)
for p,q,lo,hi in seq[-4:]:
    print(f"  {p}/{q}: plateau of log t = [{mp.nstr(lo,30)}, {mp.nstr(hi,30)}]")
logt=(seq[-1][2]+seq[-1][3])/2
print("log t* =",mp.nstr(logt,25),"  t* =",mp.nstr(mp.e**logt,25))
# unscaled pair: which plateau contains log t = 0 ?
lo0=mp.log((z-x/rho(y))/(rho(y)-1/rho(y)))-mp.log(rho(y)); hi1=mp.log(2/mp.mpf(1))
print("range of log t with interior optimum: (",mp.nstr(lo0,10),",",mp.nstr(hi1,10),")")
def locate(logt_target,steps=60):
    X,Y,a,b,c,d=B,A,0,1,1,1
    for _ in range(steps):
        p,q=a+c,b+d; lo,hi=derivs(X,Y,a,b,c,d)
        if lo<=logt_target<=hi: return p,q,lo,hi
        if logt_target<lo: X,Y,a,b,c,d=X,X*Y,a,b,p,q
        else: X,Y,a,b,c,d=X*Y,Y,p,q,c,d
print("t=1 is locked at alpha* =",locate(mp.mpf(0))[:2])
# brute-force sanity check: min over all words of length<=16 of rho(W)^(1/|W|) for t=1 and t=t*
import numpy as np
An=np.array([[2,0],[0,.5]]); Bn=np.array([[1.,1],[1,2]])
for t in [1.0,float(mp.e**logt)]:
    best=(9,None)
    for n in range(1,17):
        for w in itertools.product((0,1),repeat=n):
            M=np.eye(2)
            for c in w: M=M@(An if c else t*Bn)
            v=max(abs(np.linalg.eigvals(M)))**(1/n)
            if v<best[0]-1e-15: best=(v,''.join('A' if c else 'B' for c in w))
    print(f"t={t:.12f}: best word up to length 16: {best[1]}  rho^(1/n)={best[0]:.15f}")
