import numpy as np, itertools
rng=np.random.default_rng(3)
def terms(Z):
    # Phi = sum_{ijkl} Z_ij Y_ij Z_ik Z_lj * (psi_k om_l)/(psi_j om_i); monomial exponent in (logX,logY): om index 1 ~ X, psi index 1 ~ Y
    Y=Z@Z.T@Z; T=[]
    for i,j,k,l in itertools.product(range(2),repeat=4):
        c=Z[i,j]*Y[i,j]*Z[i,k]*Z[l,j]
        if c==0: continue
        al=np.array([(l==1)-(i==1),(k==1)-(j==1)],float); T.append((c,al))
    return T
bad=0;n=0;ratios=[]
for t in range(100000):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.3,3)
    U,s,Vt=np.linalg.svd(Z); u=np.abs(U[:,0]);v=np.abs(Vt[0]); L0=np.array([np.log(u[1]/u[0]),np.log(v[1]/v[0])])
    T=terms(Z); w={}; 
    for c,al in T:
        key=tuple(al); w[key]=w.get(key,0)+c*np.exp(al@L0)
    g=sum(val*np.array(k) for k,val in w.items())
    H=np.zeros((2,2))
    for k,val in w.items():
        if k>(0,0) or (k[0]==0 and k[1]>0) or (k[0]>0):
            km=tuple(-np.array(k)); 
            if k==(0.0,0.0): continue
            if km in w and (k[0]>0 or (k[0]==0 and k[1]>0)): H+=min(val,w[km])*np.outer(k,k)
    gap=s[1]**4*(s[0]**2-s[1]**2)
    try: need=0.25*g@np.linalg.solve(H,g)
    except: need=np.inf
    n+=1; ratios.append(need/max(gap,1e-300)); bad+= need>gap*(1+1e-9)+1e-12*s[0]**6
r=np.array(ratios)
print("sufficient condition fails:",bad,"/",n,"  quantiles of need/gap:",np.quantile(r,[0.5,0.9,0.99,1]))
# characterize failures
rng=np.random.default_rng(4); F=[];G=[]
for t in range(30000):
    Z=np.abs(rng.normal(size=(2,2)))**rng.uniform(0.3,3); Z/=Z.max()
    U,s,Vt=np.linalg.svd(Z); u=np.abs(U[:,0]);v=np.abs(Vt[0]); L0=np.array([np.log(u[1]/u[0]),np.log(v[1]/v[0])])
    w={}
    for c,al in terms(Z):
        w[tuple(al)]=w.get(tuple(al),0)+c*np.exp(al@L0)
    g=sum(val*np.array(k) for k,val in w.items()); H=np.zeros((2,2))
    for k,val in w.items():
        km=tuple(-np.array(k))
        if k!=(0.0,0.0) and km in w and (k[0]>0 or (k[0]==0 and k[1]>0)): H+=min(val,w[km])*np.outer(k,k)
    gap=s[1]**4*(s[0]**2-s[1]**2); need=0.25*g@np.linalg.solve(H,g)
    feat=[s[1]/s[0], min(Z[0,1]*Z[1,0],Z[0,0]*Z[1,1])/max(Z[0,1]*Z[1,0],Z[0,0]*Z[1,1]), Z.min()]
    (F if need>gap else G).append(feat)
F=np.array(F);G=np.array(G)
print("fail: median sigma2/sigma1 %.3f, median (min diag/offdiag product ratio) %.3f, median min entry %.3f"%tuple(np.median(F,0)))
print("ok:   median sigma2/sigma1 %.3f, median ratio %.3f, median min entry %.3f"%tuple(np.median(G,0)))
