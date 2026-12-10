# Claim: A,B in SL2(R), trA,trB>2, det(AB-BA)>0  <=>  exists inner product making A,B both symmetric (so SPD).
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(0); bad=0; n=0
for _ in range(20000):
    M=rng.normal(size=(2,2,2)); A,B=[m/np.sqrt(abs(np.linalg.det(m))) for m in M]
    if np.linalg.det(A)<0 or np.linalg.det(B)<0: continue
    if np.trace(A)<2.01 or np.trace(B)<2.01: continue
    C=A@B-B@A
    if np.linalg.det(C)<=1e-9: continue
    n+=1
    # metric G (SPD) with G A symmetric and G B symmetric: solve linear system for G=[[p,q],[q,r]]
    rows=[]
    for X in (A,B):
        # (G X) - (G X)^T = 0 -> one equation (offdiag)
        f=lambda p,q,r: (np.array([[p,q],[q,r]])@X)
        e=[f(1,0,0),f(0,1,0),f(0,0,1)]; rows.append([E[0,1]-E[1,0] for E in e])
    ns=sl.null_space(np.array(rows))
    if ns.shape[1]!=1: bad+=1; continue
    p,q,r=ns[:,0]; G=np.array([[p,q],[q,r]]); 
    if p<0: G=-G
    if not np.all(np.linalg.eigvalsh(G)>0): bad+=1
print("crossing pairs tested",n,"no SPD metric:",bad)
