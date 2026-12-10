"""Exact plateau lengths of the devil's staircase t -> alpha*(t) for rho_low(A, tB), crossing pair.
Claim (derived via the Christoffel tree + Pi=(C-1/rho)/(rho-1/rho)):
   kink of L at p/q  =  q * log( (z^2 - mu) / (z^2 - 4) ),   z = tr C_{p/q}.
   L'(0+) = log((tr AB - trA/rho_B)/(rho_B-1/rho_B)) - log rho_B ,   L'(1-) = log(lambda/p).
   Total locking:  sum_{p/q in (0,1)} kink(p/q) = L'(1-) - L'(0+).
Checks: (1) closed form vs the Perron-vector formula of kinks.py; (2) partial sums over q<=Q and the
remainder bound from the Farey-interval recursion R(I)=kink(mediant)+R(I_L)+R(I_R)."""
import mpmath as mp
mp.mp.dps=120
def run(l,p,r,Q):
    l,p,r=mp.mpf(l),mp.mpf(p),mp.mpf(r); qq=(1+r*r)/p
    A=mp.matrix([[l,0],[0,1/l]]); B=mp.matrix([[p,r],[r,qq]])
    tr=lambda M: M[0,0]+M[1,1]
    x,y,z=tr(A),tr(B),tr(A*B); mu=x*x+y*y+z*z-x*y*z
    rho=lambda t:(t+mp.sqrt(t*t-4))/2
    rB=rho(y); d0=mp.log((z-x/rB)/(rB-1/rB))-mp.log(rB); d1=mp.log(l/p)
    tot=0; maxerr=0; stack=[((0,1),B,(1,1),A)]; rem=0
    while stack:
        (a,b),X,(c,d),Y=stack.pop(); P,q=a+c,b+d
        C=X*Y
        if q>Q:
            # remainder R(I) for the interval [a/b,c/d] (exact closed form)
            tx,ty,tz=tr(X),tr(Y),tz0 if False else tr(C)
            rx,ry=rho(tx),rho(ty)
            R=d*mp.log(rx*ry*(ry-1/ry)/(tz*ry-tx))+b*mp.log(rx*ry*(rx-1/rx)/(tz*rx-ty))
            rem+=R; continue
        zc=tr(C); k=q*mp.log((zc*zc-mu)/(zc*zc-4))
        # Perron formula for comparison
        rc=rho(zc); gX=(tr(X*C)-tr(X)/rc)/(rc-1/rc); gY=(tr(C*Y)-tr(Y)/rc)/(rc-1/rc)
        maxerr=max(maxerr,abs(k-q*mp.log(gX*gY/rc)))
        tot+=k
        stack.append(((a,b),X,(P,q),C)); stack.append(((P,q),C,(c,d),Y))
    return mu,d0,d1,tot,rem,maxerr
for (l,p,r) in [(1.8,1.2,0.7),(1.3,0.5,2.0),(3.0,2.0,0.2),(1.5,1.0,0.1),(1.05,0.3,0.05),(2.0,1.0,5.0)]:
    for Q in (20,40):
        mu,d0,d1,tot,rem,err=run(l,p,r,Q)
        print(f"({l},{p},{r}) mu={float(mu):8.3f} Q={Q}: range={mp.nstr(d1-d0,12)} sum kinks={mp.nstr(tot,12)} "
              f"remainder={mp.nstr(rem,5)} range-(kinks+rem)={mp.nstr(d1-d0-tot-rem,5)} closed-form err={mp.nstr(err,3)}")
