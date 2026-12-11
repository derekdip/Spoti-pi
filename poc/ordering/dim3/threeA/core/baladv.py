# adversarial: minimize (lam_min+lam_mid)(sym PN)/tr(PN) at the balanced gauge, over 3x3 nonnegative pairs (exact param)
import numpy as np, warnings, sys
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
exec(open('balanced2.py').read().split('bad=[]')[0].replace('rng=np.random.default_rng(3); d=3','d=3'))
rng=np.random.default_rng(int(sys.argv[1]))
def build(s,rho):
    R=np.array([[1,rho[0],rho[1]],[rho[0],1,rho[2]],[rho[1],rho[2],1.]]); S=np.diag(np.exp(s)); return S@R@S, R
def obj(v):
    if np.any(v[[3,4,5,9,10,11]]<0) or np.any(v[[3,4,5,9,10,11]]>1) or np.any(np.abs(v[[0,1,2,6,7,8]])>6): return 10.0
    P,RP=build(v[0:3],v[3:6]); N,RN=build(v[6:9],v[9:12])
    if np.linalg.det(RP)<0 or np.linalg.det(RN)<0: return 10.0
    try:
        Pb,Nb,gres=gauge(P,N)
    except Exception: return 10.0
    if gres>1e-8: return 10.0
    S=(Pb@Nb+Nb@Pb)/2; lam=np.linalg.eigvalsh(S)/np.trace(Pb@Nb); return lam[0]+lam[1]
best=np.inf
for t in range(int(sys.argv[2])):
    x0=np.concatenate([rng.uniform(-3,3,3),rng.uniform(0,1,3),rng.uniform(-3,3,3),rng.uniform(0,1,3)])
    if obj(x0)>=10: continue
    r=minimize(obj,x0,method='Nelder-Mead',options={'maxiter':6000,'xatol':1e-10,'fatol':1e-14})
    if r.fun<best: best=r.fun; bx=r.x; print(t,"best",best,flush=True); np.save("baladv_best_%s.npy"%sys.argv[1],bx)
np.save("baladv_best_%s.npy"%sys.argv[1],bx)
