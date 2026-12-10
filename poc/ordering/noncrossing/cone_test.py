import numpy as np, random, math
random.seed(2)
def ang(v): return math.atan2(v[1],v[0])%math.pi
def in_arc(t,a,b):   # arc from a ccw to b (mod pi)
    return (t-a)%math.pi <= (b-a)%math.pi+1e-12
def maps_into(M,a,b):
    for t in (a,b):
        v=M@np.array([math.cos(t),math.sin(t)]); 
        if not in_arc(ang(v),a,b): return False
    return True
res={'min':[0,0],'max':[0,0],'both':[0,0]}
for t in range(30000):
    L,K,w=10**random.uniform(-1.5,0.6),10**random.uniform(-1.5,0.6),10**random.uniform(-1.5,1.2)
    l,k=1+L,1+K
    A=np.array([[l,0],[1,1/l]]); B=np.array([[k,w],[0,1/k]])
    attB=0.0; repA=math.pi/2
    attA=ang(np.array([l-1/l,1.0])); repB=ang(np.array([w,1/k-k]))
    # order check: attB(0) < attA < repA(pi/2) < repB ; Kmin=[attB,attA], Kmax=[repB->attB->...->repA]? max arc containing attractors, excluding repellers: (repB, repA) going ccw through 0
    a=np.random.default_rng(t)
    def rnd():
        while True:
            x,y,z=[10**random.uniform(-2,1.5) for _ in range(3)]
            sgn=[random.choice([1,-1]) for _ in range(3)]
            M=np.array([[x,sgn[0]*y],[sgn[1]*z,0.0]]); M[1,1]=(1+M[0,1]*M[1,0])/M[0,0]
            return M
    P,Q=rnd(),rnd()
    okmin=maps_into(P,attB,attA) and maps_into(Q,attB,attA)
    okmax=maps_into(P,repB,repA) and maps_into(Q,repB,repA)
    AB,BA=A@B,B@A; T=lambda X,Y: np.trace(P@X@Q@Y)
    vals=[T(BA,BA),T(AB,AB),T(AB,BA),T(BA,AB)]
    fail = vals[0]*vals[1] < vals[2]*vals[3]*(1-1e-10)
    for key,ok in (('min',okmin),('max',okmax),('both',okmin and okmax)):
        if ok: res[key][0]+=1; res[key][1]+=fail
print({k:f"{v[1]} fails / {v[0]} samples" for k,v in res.items()})
