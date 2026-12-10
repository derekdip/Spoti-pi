# Do Christoffel words minimize |tr| over ALL cyclically reduced words with given abelianization (m,n)?
import numpy as np, itertools, math, random
rng=np.random.default_rng(0)
def pair(mu_target=None):
    while True:
        lam=1+3*rng.random(); r=0.05+2*rng.random(); p=0.5+2*rng.random(); q=(1+r*r)/p
        A=np.diag([lam,1/lam]); B=np.array([[p,r],[r,q]])
        x,y,z=np.trace(A),np.trace(B),np.trace(A@B); mu=x*x+y*y+z*z-x*y*z
        if mu_target is None or (mu_target[0]<mu<mu_target[1]): return A,B,mu
def christ(m,n):
    N=m+n; s=[((t+1)*m)//N-(t*m)//N for t in range(N)]; return ['a' if c else 'b' for c in s]
L={'a':0,'A':0,'b':1,'B':1}
def words(maxlen):  # cyclically reduced words over a,A,b,B (A=a^-1), up to length
    inv={'a':'A','A':'a','b':'B','B':'b'}
    out=[]
    def rec(w):
        if w and len(w)>=1:
            if inv[w[0]]!=w[-1]: out.append(tuple(w))
        if len(w)==maxlen: return
        for c in 'aAbB':
            if w and inv[w[-1]]==c: continue
            rec(w+[c])
    rec([]); return out
W=words(9)
print("cyclically reduced words up to length 9:",len(W))
for name,rng_mu in [("Fuchsian-type mu<0",(-50,-0.01)),("cone range 0<mu<4",(0.01,3.99))]:
    viol=0; tot=0; worst=None
    for trial in range(40):
        A,B,mu=pair(rng_mu); Ai=np.linalg.inv(A); Bi=np.linalg.inv(B)
        M={'a':A,'A':Ai,'b':B,'B':Bi}
        trc={}
        for w in W:
            m=w.count('a')-w.count('A'); n=w.count('b')-w.count('B')
            if m<=0 or n<=0: continue
            P=np.eye(2)
            for c in w: P=P@M[c]
            t=abs(np.trace(P))
            key=(m,n)
            if key not in trc:
                C=christ(m,n); Q=np.eye(2)
                for c in C: Q=Q@M[c]
                trc[key]=np.trace(Q)
            tot+=1
            if t<trc[key]*(1-1e-9):
                viol+=1
                if worst is None or t/trc[key]<worst[0]: worst=(t/trc[key],''.join(w),key,round(mu,3))
    print(name,": words with |tr| < tr(Christoffel) in same class:",viol,"/",tot," worst:",worst)
