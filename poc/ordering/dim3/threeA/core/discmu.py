# feasibility of mu: need  max_{disc<0,gap<0} (-gap*h/|disc|)  <=  min_{disc>0} gap*h/disc
import numpy as np
rng=np.random.default_rng(1)
def inv(Y):
    e1=np.trace(Y); e2=(e1**2-np.trace(Y@Y))/2; e3=np.linalg.det(Y)
    disc=18*e1*e2*e3-4*e1**3*e3+e1**2*e2**2-4*e2**3-27*e3**2
    gap=np.trace(Y.T@Y.T@Y)-np.trace(Y@Y@Y); return gap,disc,e1
H={'trY^3':lambda Y,e1: e1**3,'sum^3':lambda Y,e1: Y.sum()**3,'trY*sum^2':lambda Y,e1:e1*Y.sum()**2,'trY^2*sum':lambda Y,e1:e1**2*Y.sum()}
lo={k:0.0 for k in H}; hi={k:np.inf for k in H}
for t in range(400000):
    Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,3)
    if t%3==0: Y[rng.integers(3),rng.integers(3)]=0
    if t%5==0: np.fill_diagonal(Y,np.diag(Y)*rng.uniform(0,1,3)**4)
    gap,disc,e1=inv(Y)
    for k,f in H.items():
        h=f(Y,e1)
        if disc<0 and gap<0: lo[k]=max(lo[k],-gap*h/(-disc))
        if disc>0: hi[k]=min(hi[k],gap*h/disc)
for k in H: print(f"{k:10s}: need mu >= {lo[k]:.4g}  and mu <= {hi[k]:.4g}   {'FEASIBLE' if lo[k]<=hi[k] else 'infeasible'}")
