import numpy as np, itertools
rng=np.random.default_rng(13)
E=np.eye(3); Pj=[np.outer(E[x],E[x]) for x in range(3)]
def coefs(B):
    B2=B@B;B3=B2@B; c=np.zeros((3,3,3))
    for i,j,k in itertools.product(range(3),repeat=3):
        c[i,j,k]=np.trace(Pj[i]@B2@Pj[j]@B@Pj[k]@B3)-np.trace(Pj[i]@B2@Pj[j]@B2@Pj[k]@B2)
    return c
def Gc(c,a): return np.einsum('ijk,i,j,k',c,a,a,a)
def hess(c): # Hessian of cubic at 1: H_ij = sum over perms
    S=c+c.transpose(0,2,1)+c.transpose(1,0,2)+c.transpose(1,2,0)+c.transpose(2,0,1)+c.transpose(2,1,0)
    return S.sum(axis=2)   # d2/da_i da_j of sum c a a a at a=1 = sum_k S_ijk
def face_min(c,i):  # min over a on face a_i=0, a>=0, |a|=1, of G (scaled)
    o=[x for x in range(3) if x!=i]; m=np.inf
    for th in np.linspace(0,np.pi/2,401):
        a=np.zeros(3); a[o[0]]=np.cos(th); a[o[1]]=np.sin(th); m=min(m,Gc(c,a))
    return m
st={}
for t in range(30000):
    X=rng.normal(size=(3,3))*rng.uniform(0.1,1,(3,3)); B=X@X.T; B/=np.trace(B)
    sg=np.sign(B[0,1]*B[1,2]*B[2,0]); c=coefs(B)
    H=hess(c); hmin=np.linalg.eigvalsh(H)[0]; hz=np.abs(H@np.ones(3)).max()
    fm=min(face_min(c,i) for i in range(3))
    # direct orthant check
    gm=min(Gc(c,np.exp(rng.normal(size=3)*2)) for _ in range(30))
    key=int(sg); s=st.setdefault(key,dict(n=0,Hneg=0,Fneg=0,Gneg=0,maxH1=0))
    s['n']+=1; s['Hneg']+=hmin<-1e-10; s['Fneg']+=fm<-1e-10; s['Gneg']+=gm<-1e-10; s['maxH1']=max(s['maxH1'],hz)
print(st)
