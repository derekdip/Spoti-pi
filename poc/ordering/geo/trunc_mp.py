import mpmath as mp, random
mp.mp.dps=60
J=mp.diag([1,-1,-1])
def ip(u,v): return (u.T*J*v)[0]
def so21(M):
    def vec(X): return mp.matrix([(X[0,0]+X[1,1])/2,(X[0,0]-X[1,1])/2,X[0,1]])
    def mat(v): return mp.matrix([[v[0]+v[1],v[2]],[v[2],v[0]-v[1]]])
    cols=[vec(M*mat(e)*M.T) for e in ([1,0,0],[0,1,0],[0,0,1])]
    S=mp.matrix(3,3)
    for j in range(3):
        for i in range(3): S[i,j]=cols[j][i]
    return S
def cross(a,b): return mp.matrix([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def pole(M):  # kernel of S - S^{-1}: antisymmetric (w.r.t. J) part; pole = vector v with Wm v=0
    S=so21(M); W=S-J*S.T*J
    # kernel of 3x3 rank-2 matrix: cross product of two rows (J-adjusted: W v=0 => v ⟂ rows)
    v=cross(W[0,:].T,W[1,:].T)
    if mp.norm(v)<mp.mpf(10)**-40: v=cross(W[0,:].T,W[2,:].T)
    return v/mp.sqrt(abs(ip(v,v)))
def kl(v): return (v[1]/v[0],v[2]/v[0])
def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def test(lam,p,mu):
    lam,p,mu=mp.mpf(lam),mp.mpf(p),mp.mpf(mu)
    r=mp.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    A=mp.matrix([[lam,0],[0,1/lam]]); B=mp.matrix([[p,r],[r,q]]); K=A**-1*B**-1*A*B
    P=pole(K); SA,SB=so21(A),so21(B); Vs=[P,SA*P,SA*SB*P,SB*P]
    O=cross(J*pole(A),J*pole(B)); O=O/mp.sqrt(ip(O,O)); O=O*mp.sign(O[0])
    Vs=[v*mp.sign(ip(O,v)) for v in Vs]; pts=[]
    for i in range(4):
        a,b=Vs[i],Vs[(i+1)%4]; side=cross(J*a,J*b)
        for c in (a,b):
            x=cross(J*side,J*c)
            if ip(x,x)<=0: return "outside"
            pts.append(x*mp.sign(x[0]))
    k=[kl(x) for x in pts]; s=[cr(k[i],k[(i+1)%8],k[(i+2)%8]) for i in range(8)]
    if not (all(v>0 for v in s) or all(v<0 for v in s)): return "nonconvex"
    so=[cr(k[i],k[(i+1)%8],kl(O)) for i in range(8)]
    if not all(mp.sign(v)==mp.sign(s[0]) for v in so): return "O-out"
    return "ok"
import sys
cases=[(1.00071,2.0076,-14.8),(1.00716,0.219,-0.0047),(1.00141,0.9267,-17.9),(1.0144,0.5073,-1.85),(1.00171,4.8518,-0.0107),(1.0022,1.3449,-0.989),(1.0006,2.1432,-0.00127),(1.01145,3.7147,-31.1),(1.0001,1,-1e-6),(1.00001,3,-50)]
print([test(*c) for c in cases])
random.seed(9); res={}
for t in range(400):
    c=(1+10**random.uniform(-5,0.7),10**random.uniform(-2,1),-10**random.uniform(-6,2))
    v=test(*c); res[v]=res.get(v,0)+1
print(res)
