"""Lower spectral radius of {A, tB} for a crossing pair (A,B).
rho_low(A,tB) = exp min_alpha [L(alpha) + (1-alpha) log t]   (Thm main + scaling),
so the optimal frequency alpha*(t) is the alpha with  -log t in dL(alpha)... (sign below).
Finiteness holds iff alpha*(t) rational.  dL at p/q is an interval [D-,D+] computed exactly from
the Christoffel tree:  for C=XY (Farey parents X: a/b, Y: c/d),
   derivative along C^k Y  = (q log g_Y - d log rho_C)/(c q - p d),
   derivative along X C^k  = (q log g_X - b log rho_C)/(a q - p b),
with g_Z = v^T Z u / v^T u (u,v right/left Perron vectors of C).
We sum the kink lengths over p/q with q<=Qmax and compare with the total range
L'(1-) - L'(0+): if they agree, t -> alpha*(t) is a complete devil's staircase (mode locking
of full measure) and the failure set of finiteness is Lebesgue-null but uncountable."""
import mpmath as mp, sys
mp.mp.dps=200
def run(l,p,r,Qmax):
    l,p,r=mp.mpf(l),mp.mpf(p),mp.mpf(r)
    A=mp.matrix([[l,0],[0,1/l]]); B=mp.matrix([[p,r],[r,(1+r*r)/p]])
    def perron(C):
        a,b,c,d=C[0,0],C[0,1],C[1,0],C[1,1]
        tr=a+d; rho=(tr+mp.sqrt(tr*tr-4))/2
        u=mp.matrix([b,rho-a]); v=mp.matrix([c,rho-a])  # right: (C-rho)u=0 ; left: v^T(C-rho)=0
        return rho,u,v
    def g(Z,u,v): return (v.T*Z*u)[0]/(v.T*u)[0]
    kinks=[]; total=0
    # boundary slopes
    rhoB,u,v=perron(B); d0=mp.log(g(A,u,v))-mp.log(rhoB)      # L'(0+)
    d1=mp.log(l)-mp.log(p)                                      # L'(1-)
    stack=[((0,1),B,(1,1),A)]
    while stack:
        (a,b),X,(c,d),Y=stack.pop()
        P_,q=a+c,b+d
        if q>Qmax: continue
        C=X*Y; rho,u,v=perron(C)
        DY=(q*mp.log(g(Y,u,v))-d*mp.log(rho))/(c*q-P_*d)
        DX=(q*mp.log(g(X,u,v))-b*mp.log(rho))/(a*q-P_*b)
        kinks.append((P_,q,DX,DY))
        stack.append(((a,b),X,(P_,q),C)); stack.append(((P_,q),C,(c,d),Y))
    tot=sum(abs(k[3]-k[2]) for k in kinks)
    mu=None
    return d0,d1,kinks,tot
for (l,p,r) in [(1.8,1.2,0.7),(1.3,0.5,2.0),(3.0,2.0,0.2),(1.5,1.0,0.1)]:
    d0,d1,k,tot=run(l,p,r,int(sys.argv[1]) if len(sys.argv)>1 else 40)
    A=[[l,0],[0,1/l]]; q=(1+r*r)/p
    x=l+1/l; y=p+q; z=l*p+q/l; mu=x*x+y*y+z*z-x*y*z
    neg=sum(1 for kk in k if kk[3]-kk[2]<0)
    print(f"(l,p,r)=({l},{p},{r}) mu={mu:.3f}: L'(0+)={float(d0):.6f} L'(1-)={float(d1):.6f} range={float(d1-d0):.6f}")
    print(f"   #rationals={len(k)}  sum of kinks={float(tot):.6f}  fraction={float(tot/(d1-d0)):.6f}  DY<DX count={neg}")
    for kk in sorted(k,key=lambda z: z[1])[:4]:
        print("     p/q=%d/%d  DX=%.6f DY=%.6f kink=%.3e"%(kk[0],kk[1],float(kk[2]),float(kk[3]),float(abs(kk[3]-kk[2]))))
