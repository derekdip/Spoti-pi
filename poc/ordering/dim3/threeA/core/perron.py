import numpy as np
rng=np.random.default_rng(9)
for d in (3,4,5):
    bad=0; worst=9; Nt=50000
    for t in range(Nt):
        X=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3); Y=np.abs(rng.normal(size=(d,d)))**rng.uniform(0.3,3)
        P=X@X.T; N=Y@Y.T
        W=(N@P@N@P)*(P@N).T
        rho=np.max(np.abs(np.linalg.eigvals(W))); t3=np.trace(P@N@P@N@P@N)
        r=rho/t3-1; worst=min(worst,r); bad+=r<-1e-12
    print("d",d,"rho(W) < tr((PN)^3):",bad/Nt,"worst rel",worst)
