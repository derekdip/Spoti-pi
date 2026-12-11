import numpy as np
rng=np.random.default_rng(14)
D=lambda P,N: np.trace(P@N@P@P@N@N)-np.trace(np.linalg.matrix_power(P@N,3))
errs=[];ok=0
for t in range(2000):
    X=np.abs(rng.normal(size=(3,3)));P=X@X.T;Y=np.abs(rng.normal(size=(3,3)));N=Y@Y.T
    mu=np.linalg.eigvalsh(P)[0]; tt=mu*1.5+1e-3; V=P-tt*np.eye(3)
    sstar=tt/(tt-mu)                      # P(s)=tt I + s V singular at s*
    Ps=tt*np.eye(3)+sstar*V
    f=lambda s:D(tt*np.eye(3)+s*V,N)/s**2
    lin=[f(s) for s in (0.3,0.6,0.9)]
    errs.append(abs(lin[0]-2*lin[1]+lin[2])/max(1,abs(lin[1])))
    ok+= (np.linalg.eigvalsh(Ps)[0]<1e-9) and Ps.min()>-1e-12 and sstar>1
print("max second-difference of D/s^2 (should be 0):",max(errs)," exit singular & nonneg & s*>1:",ok,"/2000")
