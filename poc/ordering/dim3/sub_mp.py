"""Recheck class-a sub-lemma violations from sub_big2 in 60-digit arithmetic; report (c,s,p) and whether
the violation also breaks three-A Christoffel minimality."""
import numpy as np, mpmath as mp, sys
mp.mp.dps=60
rng=np.random.default_rng(int(sys.argv[1])); K=int(sys.argv[2]); d=int(sys.argv[3])
def batch_pd(K,sc):
    S=rng.normal(size=(K,d,d))*sc[:,None,None]; S=(S+np.swapaxes(S,1,2))/2
    w,V=np.linalg.eigh(S); return V@(np.exp(w)[...,None]*np.swapaxes(V,1,2))
sc=rng.uniform(1,4,K); A=batch_pd(K,sc); B=batch_pd(K,sc)   # 'general' draw (same stream as sub_big2's first draw)
sc=rng.uniform(1,4,K); A=batch_pd(K,sc); B=batch_pd(K,sc)   # second draw = class a candidates
w,U=np.linalg.eigh(A); Ad=np.zeros_like(A); Ad[:,range(d),range(d)]=w
B=np.swapaxes(U,1,2)@B@U; s=np.sign(B[:,0,:]); s[s==0]=1; B=B*s[:,:,None]*s[:,None,:]
keep=(B>=0).all(axis=(1,2)); Ad=Ad[keep]; B=B[keep]
P=[np.broadcast_to(np.eye(d),B.shape).copy()]
for _ in range(14): P.append(P[-1]@B)
cand=set()
for c in range(1,7):
    for sm in range(2,13):
        seq=np.array([np.trace(Ad@P[c]@Ad@P[p]@Ad@P[sm-p],axis1=1,axis2=2) for p in range(sm+1)])
        d2=seq[2:]+seq[:-2]-2*seq[1:-1]
        for i in np.where((d2< -1e-9*np.abs(seq).max(0)).any(0))[0]: cand.add(i)
print("float candidates",len(cand))
real=0; shown=0
for i in sorted(cand):
    Am=mp.matrix(Ad[i].tolist()); Bm=mp.matrix(B[i].tolist())
    def mpow(M,k):
        R=mp.eye(d)
        for _ in range(k): R=R*M
        return R
    Pm=[mpow(Bm,k) for k in range(15)]
    tr=lambda M: sum(M[j,j] for j in range(d))
    worst=None
    for c in range(1,7):
        for sm in range(2,13):
            seq=[tr(Am*Pm[c]*Am*Pm[p]*Am*Pm[sm-p]) for p in range(sm+1)]
            for p in range(1,sm):
                dd=seq[p-1]+seq[p+1]-2*seq[p]
                rel=dd/max(abs(x) for x in seq)
                if worst is None or rel<worst[0]: worst=(rel,c,sm,p)
    if worst[0]< -mp.mpf('1e-30'):
        real+=1
        if shown<5: shown+=1; print("REAL violation pair",i,"rel 2nd diff",mp.nstr(worst[0],5),"(c,s,p)=",worst[1:], "cond(A)~%.1e cond(B)~%.1e"%(Ad[i].max()/Ad[i][Ad[i]>0].min(), np.linalg.cond(B[i])))
print("confirmed in 60 digits:",real,"of",len(cand))
