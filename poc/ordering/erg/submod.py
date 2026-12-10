# (1) strict submultiplicativity rho(XY)<rho(X)rho(Y) for Farey-neighbour Christoffel words (check)
# (2) lattice submodularity of F(h)=log tr W(h) on height functions (paths with 0/1 steps, h(0)=0,h(N)=m)
import numpy as np, math, random
random.seed(4)
def pair(lam,p,mu):
    r=math.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    return np.diag([lam,1/lam]), np.array([[p,r],[r,q]])
def trw(A,B,w):
    M=np.eye(2)
    for c in w: M=M@(A if c else B)
    return M[0,0]+M[1,1]
def h_of(w): return np.concatenate([[0],np.cumsum(w)])
def w_of(h): return list(np.diff(h))
viol=0; tot=0; worst=0; viol_tr=0
for t in range(3000):
    lam=1+2*random.random(); p=0.3+2*random.random(); mu=random.uniform(-3,3.95)
    A,B=pair(lam,p,mu)
    N=random.randint(4,14); m=random.randint(1,N-1)
    def rw():
        pos=sorted(random.sample(range(N),m)); return [1 if i in pos else 0 for i in range(N)]
    w1,w2=rw(),rw(); h1,h2=h_of(w1),h_of(w2)
    lo,hi=np.minimum(h1,h2),np.maximum(h1,h2)
    F=lambda w: math.log(trw(A,B,w))
    d=F(w_of(lo))+F(w_of(hi))-F(w1)-F(w2); tot+=1
    if d>1e-9: viol+=1; worst=max(worst,d)
    d2=trw(A,B,w_of(lo))+trw(A,B,w_of(hi))-trw(A,B,w1)-trw(A,B,w2)
    if d2>1e-9*trw(A,B,w1): viol_tr+=1
print("log-tr submodularity: violations %d/%d worst %.3g"%(viol,tot,worst))
print("tr submodularity: violations %d/%d"%(viol_tr,tot))
