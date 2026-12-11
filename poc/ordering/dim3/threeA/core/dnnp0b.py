import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(8)
def mp(B,k): return np.linalg.matrix_power(B,k)
def G(P,N,l): return np.trace(P@mp(N,l[0])@P@mp(N,l[1])@P@mp(N,l[2]))
def run(d,c,q,K=60,dnn=False):
    def f(z):
        X=np.exp(z[:d*d].reshape(d,d)); Y=np.exp(z[d*d:].reshape(d,d)); P=X@X.T; N=Y@Y.T
        return np.log(G(P,N,(c,0,q)))-np.log(G(P,N,(c,1,q-1)))
    return min(minimize(f,rng.normal(size=2*d*d)*rng.uniform(0.5,4),method='L-BFGS-B',options={'maxiter':2000}).fun for t in range(K))
for c,q in [(3,2),(4,2),(5,3),(6,2)]: print("d3",(c,0,q),run(3,c,q),flush=True)
for c,q in [(1,2),(1,3),(2,3)]: print("d5",(c,0,q),run(5,c,q,40),flush=True)
# DNN (not CP) at d=5: Horn-type matrix perturbations: random DNN via projecting
def rand_dnn(d):
    while True:
        X=rng.normal(size=(d,d)); S=X@X.T; S=np.abs(S)*rng.uniform(0.5,1.5,size=(d,d)); S=(S+S.T)/2
        w,V=np.linalg.eigh(S); w=np.maximum(w,0); S=V@np.diag(w)@V.T
        if S.min()>=0: return S
bad=0
for t in range(20000):
    P=rand_dnn(5); N=rand_dnn(5)
    if G(P,N,(1,0,2))<G(P,N,(1,1,1))*(1-1e-12): bad+=1
print("d5 random DNN pairs (1,0,2)<(1,1,1):",bad)
