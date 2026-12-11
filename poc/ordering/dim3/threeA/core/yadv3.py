import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from scipy.special import softmax
rng=np.random.default_rng(int(sys.argv[1]))
def mk(z): return softmax(z).reshape(3,3)*3
def score(Y):
    S=(Y+Y.T)/2; K=(Y-Y.T)/2; k=np.array([K[2,1],K[0,2],K[1,0]]); nk=np.linalg.norm(k)
    if nk<1e-14: return 1.0
    kh=k/nk; return 1-kh@S@kh/np.trace(S)
def pen(Y):
    ev=np.linalg.eigvals(Y); s=np.abs(ev).max(); return (np.sum(ev.imag**2)+np.sum(np.minimum(ev.real,0)**2))/s**2
best=np.inf; cnt=0
for t in range(int(sys.argv[2])):
    z=rng.normal(size=9)*rng.uniform(0.3,4)
    try:
        for mu in (1e1,1e3,1e5,1e7,1e9):
            z=minimize(lambda z: score(mk(z))+mu*pen(mk(z)),z,method='L-BFGS-B',options={'maxiter':4000}).x
    except Exception: continue
    Y=mk(z); ev=np.linalg.eigvals(Y)
    if np.abs(ev.imag).max()<1e-9*np.abs(ev).max() and ev.real.min()>-1e-12*np.abs(ev).max():
        cnt+=1; s=score(Y)
        if s<best: best=s; np.save("yadv3_best.npy",Y)
print("feasible",cnt,"min of 1 - k'Sk/trS :",best)
Y=np.load("yadv3_best.npy"); np.set_printoptions(precision=5); print(Y/Y.max()); print("eig",np.sort(np.linalg.eigvals(Y).real/np.abs(Y).max()))
