# For nonneg Y (3x3, real nonneg spectrum): Schur forms for each eigenvalue order; sign of xyz.
import numpy as np, itertools
rng=np.random.default_rng(8)
def schur_order(Y,order):
    w,V=np.linalg.eig(Y); w=w.real; V=V.real
    # build orthonormal Q column by column: q1 spans v_{o1}, q2 completes span(v_{o1},v_{o2}), q3 the rest
    vs=[V[:,k] for k in order]
    Q,_=np.linalg.qr(np.column_stack(vs))
    T=Q.T@Y@Q; return T, Q, w[list(order)]
stats={}
n=0
for t in range(100000):
    Y=np.abs(rng.normal(size=(3,3)))**rng.uniform(0.3,4)
    ev=np.linalg.eigvals(Y)
    if np.max(np.abs(ev.imag))>1e-9*np.abs(ev).max(): continue
    n+=1
    w=np.linalg.eigvals(Y).real; perron=int(np.argmax(w))
    for order in itertools.permutations(range(3)):
        T,Q,_=schur_order(Y,order); x,y,z=T[0,1],T[0,2],T[1,2]
        key=("perron first" if order[0]==perron else "perron last" if order[2]==perron else "perron middle")
        s=stats.setdefault(key,[0,0]); s[0]+=1; s[1]+= x*y*z< -1e-12*np.abs(T).max()**3
print("samples",n)
for k,(tot,neg) in stats.items(): print(f"{k:15s}: xyz<0 in {neg/tot:.4f}")
