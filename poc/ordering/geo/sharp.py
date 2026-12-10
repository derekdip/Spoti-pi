import numpy as np
exec(open('geo/allwords.py').read().split("W=words(9)")[0])
W=[w for w in words(9)]
rng2=np.random.default_rng(5)
def pair_mu(mu_t):
    # A=diag(lam,1/lam), B=[[p,r],[r,q]] pq-r^2=1: 4-mu=(lam-1/lam)^2 r^2 -> r from mu
    while True:
        lam=1+3*rng2.random(); r=np.sqrt(max(4-mu_t,0))/(lam-1/lam); p=0.3+3*rng2.random(); q=(1+r*r)/p
        A=np.diag([lam,1/lam]); B=np.array([[p,r],[r,q]])
        x,y,z=np.trace(A),np.trace(B),np.trace(A@B)
        if x>2 and y>2: return A,B,x*x+y*y+z*z-x*y*z
for mu_t in [1.9,1.99,2.0,2.01,2.05,2.2,2.5,3.0]:
    viol=tot=0; minrat=1e9
    for trial in range(25):
        A,B,mu=pair_mu(mu_t); M={'a':A,'A':np.linalg.inv(A),'b':B,'B':np.linalg.inv(B)}; trc={}
        for w in W:
            m=w.count('a')-w.count('A'); n=w.count('b')-w.count('B')
            if m<=0 or n<=0: continue
            P=np.eye(2)
            for c in w: P=P@M[c]
            if (m,n) not in trc:
                Q=np.eye(2)
                for c in christ(m,n): Q=Q@M[c]
                trc[(m,n)]=np.trace(Q)
            t=abs(np.trace(P)); tot+=1; rat=t/trc[(m,n)]; minrat=min(minrat,rat)
            viol+= rat<1-1e-9
    print(f"mu={mu_t:+.3f}: violations {viol}/{tot}, min |trW|/trC = {minrat:.6f}")
