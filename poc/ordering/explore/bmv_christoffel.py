import numpy as np, itertools, math, random
from scipy.linalg import fractional_matrix_power as fmp
rng=np.random.default_rng(0)
def rpd(d=2,cond=None):
    Q,_=np.linalg.qr(rng.normal(size=(d,d)))
    ev=np.exp(rng.normal(scale=rng.choice([.3,1,3]),size=d))
    return Q@np.diag(ev)@Q.T
def christ(m,n):
    return ''.join('A' if ((i+1)*m//(m+n)-i*m//(m+n)) else 'B' for i in range(m+n))
def trw(w,A,B):
    M=np.eye(A.shape[0])
    for ch in w: M=M@(A if ch=='A' else B)
    return np.trace(M).real
worst=1e9; cnt=0; viol=0; worst_case=None
for t in range(4000):
    A,B=rpd(),rpd()
    for nA in range(1,9):
        for mB in range(1,9):
            w=christ(nA,mB)
            lhs=trw(w,A,B)
            rhs=np.trace(np.linalg.matrix_power(fmp(A,nA/mB)@B,mB)).real
            r=lhs/rhs; cnt+=1
            if r<1-1e-9: viol+=1
            if r<worst: worst=r; worst_case=(nA,mB)
print('tests',cnt,'violations of trC >= Tr(A^{n/m}B)^m:',viol,'min ratio',worst,worst_case)
# also the minimum over ALL words vs rhs (sanity: equals Christoffel)
