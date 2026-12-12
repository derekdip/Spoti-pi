import numpy as np
from scipy.linalg import fractional_matrix_power as fmp
exec(open(__file__.replace('bmv_continuous','bmv_christoffel')).read().split('worst=')[0])
def f(ks,A,B):
    M=np.eye(2)
    for k in ks: M=M@fmp(A,k)@B
    return np.trace(M).real
viol=0; tot=0; worst=9
for t in range(20000):
    A,B=rpd(),rpd(); m=rng.integers(2,6)
    ks=rng.exponential(size=m)*rng.choice([0.3,1,3])
    s=ks.mean()
    r=f(ks,A,B)/f([s]*m,A,B); tot+=1
    if r<1-1e-10: viol+=1
    worst=min(worst,r)
print('continuous: tests',tot,'violations',viol,'min ratio',worst)
# 3x3 sanity: does it fail?
viol3=0
for t in range(3000):
    A,B=rpd(3),rpd(3); m=3; ks=rng.exponential(size=m)*2
    M=np.eye(3); M2=np.eye(3)
    for k in ks: M=M@fmp(A,k)@B
    for k in [ks.mean()]*m: M2=M2@fmp(A,k)@B
    viol3+= np.trace(M).real < np.trace(M2).real-1e-9
print('3x3 continuous violations /3000:',viol3)
