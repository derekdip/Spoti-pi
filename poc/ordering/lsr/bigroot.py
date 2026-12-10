"""For Christoffel Farey neighbours X,Y: is tr XY the LARGER root of the Fricke quadratic,
i.e. tr XY >= tr X tr Y / 2  (equivalently tr XY >= tr XY^{-1})?  Root pair (B,A) excluded/included."""
import numpy as np
rng=np.random.default_rng(7); fails_root=0; fails_deep=0; n=0; worst=np.inf
for t in range(3000):
    l=np.exp(rng.uniform(0.02,2)); p=np.exp(rng.uniform(-3,3)); r=np.exp(rng.uniform(-3,3))
    A=np.diag([l,1/l]); B=np.array([[p,r],[r,(1+r*r)/p]])
    st=[(B,A,0)]
    while st:
        X,Y,dep=st.pop(); x,y,z=np.trace(X),np.trace(Y),np.trace(X@Y)
        if dep==0: fails_root+= z<x*y/2
        else:
            n+=1; fails_deep+= z<x*y/2; worst=min(worst,(z-x*y/2)/(x*y))
        if dep<9: C=X@Y; st+= [(X,C,dep+1),(C,Y,dep+1)]
print("root pair (B,A) with trBA < trA trB/2:",fails_root,"/3000")
print("deeper neighbour pairs:",n,"failures:",fails_deep,"min (z-xy/2)/(xy):",worst)
