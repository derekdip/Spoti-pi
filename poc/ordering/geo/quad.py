# For crossing pairs with 0<mu<4: K=A^-1B^-1AB elliptic, P=Fix(K).
# Test: quadrilateral Q=(P,AP,ABP,BP) is a simple, convex geodesic quadrilateral (Klein model),
# positively oriented, and its angle sum equals the cone angle theta, tr K=-2cos(theta/2).
import numpy as np, random, math
random.seed(1)
def act(M,z): return (M[0,0]*z+M[0,1])/(M[1,0]*z+M[1,1])
def klein(z):
    w=(z-1j)/(z+1j); return 2*w/(1+abs(w)**2)
def hyp(z):  # upper half plane -> hyperboloid point
    x,y=z.real,z.imag; return np.array([(x*x+y*y+1)/(2*y),(x*x+y*y-1)/(2*y),x/y])
def mink(u,v): return u[0]*v[0]-u[1]*v[1]-u[2]*v[2]
def ang(V,U,W):
    v,u,w=hyp(V),hyp(U),hyp(W)
    a=math.acosh(max(1,mink(v,u))); b=math.acosh(max(1,mink(v,w))); c=mink(u,w)
    return math.acos(max(-1,min(1,(math.cosh(a)*math.cosh(b)-c)/(math.sinh(a)*math.sinh(b)))))
def cross(o,a,b): return (a-o).real*(b-o).imag-(a-o).imag*(b-o).real
bad=0; maxerr=0; N=20000; orient=set()
for t in range(N):
    lam=1+4*random.random(); p=0.05+5*random.random(); mu=0.001+3.998*random.random()
    r=math.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    A=np.array([[lam,0],[0,1/lam]]); B=np.array([[p,r],[r,q]])
    K=np.linalg.inv(A)@np.linalg.inv(B)@A@B; kap=np.trace(K)
    a,b,c,d=K.ravel()  # fixed point: c z^2+(d-a)z-b=0, upper root
    P=complex(*np.roots([c,d-a,-b])[np.argmax(np.roots([c,d-a,-b]).imag)].__complex__().__reduce__()[1]) if False else [z for z in np.roots([c,d-a,-b]) if z.imag>0][0]
    V=[P,act(A,P),act(A@B,P),act(B,P)]
    kv=[klein(v) for v in V]
    s=[cross(kv[i],kv[(i+1)%4],kv[(i+2)%4]) for i in range(4)]
    convex = all(x>0 for x in s) or all(x<0 for x in s)
    orient.add(s[0]>0)
    th=2*math.acos(-kap/2)
    S=sum(ang(V[i],V[i-1],V[(i+1)%4]) for i in range(4))
    err=abs(S-th); maxerr=max(maxerr,err)
    if not convex or err>1e-7:
        bad+=1
        if bad<6: print("convex",convex,"err",err,"mu",mu,"lam",lam,"p",p,"|kv|",max(abs(x) for x in kv))
print("pairs",N,"bad(nonconvex or anglesum!=theta)",bad,"max|anglesum-theta|",maxerr,"orientations",orient)
