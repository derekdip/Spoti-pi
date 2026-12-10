import numpy as np, collections
exec(open('geo/sharp.py').read().split("for mu_t in")[0])
def canon(w):
    rots=[w[i:]+w[:i] for i in range(len(w))]; return min(rots)
for mu_t in [2.01,2.3]:
    A,B,mu=pair_mu(mu_t); M={'a':A,'A':np.linalg.inv(A),'b':B,'B':np.linalg.inv(B)}
    found=collections.OrderedDict()
    for w in sorted(W,key=len):
        m=w.count('a')-w.count('A'); n=w.count('b')-w.count('B')
        if m<=0 or n<=0: continue
        P=np.eye(2); Q=np.eye(2)
        for c in w: P=P@M[c]
        for c in christ(m,n): Q=Q@M[c]
        if abs(np.trace(P))<np.trace(Q)*(1-1e-9):
            found.setdefault(canon(''.join(w)),(m,n,round(abs(np.trace(P)),4),round(np.trace(Q),4)))
        if len(found)>=8: break
    print("mu",round(mu,3),"tr[A,B]=",round(mu-2,3)); [print("  ",k,v) for k,v in found.items()]
