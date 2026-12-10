"""Are the Perron directions of the rotations of a Christoffel word ordered on the positive quadrant
like a circle rotation (by i*p/q mod 1, possibly reversed)?  Random crossing pairs."""
import numpy as np, itertools
from fractions import Fraction
rng=np.random.default_rng(3)
def christ(p,q):  # lower Christoffel word, 'A' count p out of q
    return ''.join('A' if ((t+1)*p)//q-(t*p)//q==1 else 'B' for t in range(q))
def M(w,A,B):
    X=np.eye(2)
    for c in w: X=X@(A if c=='A' else B)
    return X
bad=0; tot=0
for trial in range(300):
    l=np.exp(rng.uniform(0.05,1.5)); p=np.exp(rng.uniform(-1.5,1.5)); r=np.exp(rng.uniform(-2,1.5))
    A=np.diag([l,1/l]); B=np.array([[p,r],[r,(1+r*r)/p]])
    for q in range(3,14):
        for pp in range(1,q):
            if np.gcd(pp,q)>1: continue
            w=christ(pp,q); ang=[]
            for i in range(q):
                wi=w[i:]+w[:i]; X=M(wi,A,B); ev,V=np.linalg.eig(X); k=np.argmax(ev.real); vv=V[:,k].real; vv*=np.sign(vv[0])
                ang.append(np.arctan2(vv[1],vv[0]))
            order=np.argsort(ang)
            rot=np.argsort([(i*pp)%q for i in range(q)])
            ok=any(all(order==np.roll(rot,s)) or all(order==np.roll(rot[::-1],s)) for s in range(q))
            # also inverse rotation
            rot2=np.argsort([(-i*pp)%q for i in range(q)])
            ok=ok or any(all(order==np.roll(rot2,s)) for s in range(q))
            tot+=1; bad+= (not ok)
print("cases",tot,"not rotation-ordered",bad)
