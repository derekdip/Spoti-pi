"""Large-scale sub-lemma test (d=3, batched): seq p -> F(c,p,s-p), discrete convexity, c in 1..3, s<=7.
general PD vs class a (rejection to B>=0 in A's eigenbasis). Matrix-log generator, scale up to 4."""
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
K=int(sys.argv[2]); d=int(sys.argv[3]) if len(sys.argv)>3 else 3
def batch_pd(K,sc):
    S=rng.normal(size=(K,d,d))*sc[:,None,None]; S=(S+np.swapaxes(S,1,2))/2
    w,V=np.linalg.eigh(S); return V@(np.exp(w)[...,None]*np.swapaxes(V,1,2))
def powers(B,n):
    P=[np.broadcast_to(np.eye(d),B.shape).copy()]
    for _ in range(n): P.append(P[-1]@B)
    return P
for cls in ('general','class a'):
    sc=rng.uniform(1,4,K); A=batch_pd(K,sc); B=batch_pd(K,sc)
    w,U=np.linalg.eigh(A); A=np.zeros_like(A); A[:,range(d),range(d)]=w
    B=np.swapaxes(U,1,2)@B@U; s=np.sign(B[:,0,:]); s[s==0]=1; B=B*s[:,:,None]*s[:,None,:]
    if cls=='class a':
        keep=(B>=0).all(axis=(1,2)); A=A[keep]; B=B[keep]
    else:
        keep=(B<0).any(axis=(1,2)); A=A[keep]; B=B[keep]
    Pw=powers(B,14); viol=np.zeros(len(A),bool); cnt=0
    for c in range(1,7):
        for sm in range(2,13):
            seq=np.array([np.trace(A@Pw[c]@A@Pw[p]@A@Pw[sm-p],axis1=1,axis2=2) for p in range(sm+1)])
            d2=seq[2:]+seq[:-2]-2*seq[1:-1]
            bad=(d2< -1e-9*np.abs(seq).max(0)).any(0); viol|=bad
    print(f"{cls}: pairs {len(A)}, pairs with a sub-lemma violation {viol.sum()}",flush=True)
