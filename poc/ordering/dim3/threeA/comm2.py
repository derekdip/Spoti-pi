"""How general is the commuting-DNN certificate?  Keep B's eigenvectors V (class a), replace E by f(B) with
f = lambda^t (t real), random increasing f, random non-monotone f.  w_j = (V^T A Gamma A V)_jj, Gamma=[E,[E,A]]."""
import numpy as np
from scipy.optimize import linprog
exec(open('comm.py').read().split('for q in')[0].replace("int(sys.argv[1]) if len(sys.argv)>1 else 8","12"))
def lpmin(w,V):
    d=len(w); iu=np.triu_indices(d); Aub=-np.array([V[a]*V[b] for a,b in zip(*iu)])
    r=linprog(w/np.abs(w).max(),A_ub=Aub,b_ub=np.zeros(len(Aub)),A_eq=np.ones((1,d)),b_eq=[1],bounds=[(0,None)]*d,method='highs')
    return r.fun
modes=['t=0.1','t=0.3','t=7','t=15','rand-incr','rand-any','decr t=-1']
for m in modes:
    bad=0; N=1500
    for _ in range(N):
        d=rng.integers(3,7); A,B=classa(d,rng.uniform(.5,4)); lam,V=np.linalg.eigh(B)
        if m.startswith('t='): eps=lam**float(m[2:])
        elif m=='rand-incr': eps=np.sort(rng.exponential(size=d))  # lam ascending
        elif m=='rand-any': eps=rng.exponential(size=d)
        else: eps=lam**-1.
        E=V@np.diag(eps)@V.T; Gm=E@E@A-2*E@A@E+A@E@E; Z=A@Gm@A
        w=np.einsum('aj,ab,bj->j',V,Z,V)
        if lpmin(w,V)< -1e-9: bad+=1
    print(m,": cert fails",bad,"/",N,flush=True)
