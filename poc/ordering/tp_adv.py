import numpy as np, itertools
from scipy.optimize import minimize
exec(open('gen_nxn.py').read().split("for d in")[0])
rng=np.random.default_rng(14)
def tp_from(x,d,sym):
    # Loewner-Whitney: product of elementary bidiagonal factors with positive params, times positive diagonal
    idx=0; M=np.eye(d)
    for rep in range(d-1):
        for i in range(d-1):
            L=np.eye(d); L[i+1,i]=np.exp(np.clip(x[idx],-4,4)); idx+=1; M=M@L
    D=np.diag(np.exp(np.clip(x[idx:idx+d],-3,3))); idx+=d; M=M@D
    if sym: M=M@M.T   # symmetric TP
    else:
        for rep in range(d-1):
            for i in range(d-1):
                U=np.eye(d); U[i,i+1]=np.exp(np.clip(x[idx],-4,4)); idx+=1; M=M@U
    return M
def nparams(d,sym): return (d-1)**2+d+(0 if sym else (d-1)**2)
for d in (3,4):
    for sym in (True,False):
        for sortedfield in (True,False):
            npB=nparams(d,sym); worst=(0,None)
            for (m,n) in [(3,3),(4,3),(5,3),(4,4)]:
                c=min(christ(m,n)[i:]+christ(m,n)[:i] for i in range(m+n))
                for w in necklaces(m,n):
                    if w==c: continue
                    def f(x):
                        h=np.clip(x[:d],-3,3); h=np.sort(h) if sortedfield else h
                        A=np.diag(np.exp(h)); B=tp_from(x[d:],d,sym); tc=tr(c,A,B)
                        return (tr(w,A,B)-tc)/abs(tc)
                    for s in range(4):
                        r=minimize(f,rng.normal(size=d+npB),method='Nelder-Mead',options={'maxiter':3000})
                        if r.fun<worst[0]: worst=(r.fun,(m,n,w))
            print(f"d={d} symmetricB={sym} fields sorted={sortedfield}: most negative relative gap {worst[0]:.3g} {worst[1]}",flush=True)
