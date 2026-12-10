import math, numpy as np, mpmath as mp
mp.mp.dps=60
def christ(a,N):  # cyclic balanced word with a ones ('A'=1) of length N
    return [((t+1)*a)//N - (t*a)//N for t in range(N)]
# (4) structural count: positions with s_{t+P'} != s_t
for (m,n) in [(2,2),(4,6),(6,4),(8,8),(3,6),(6,9),(10,4)]:
    d=math.gcd(m,n); mp_,np_=m//d,n//d; P=mp_+np_; out=[]
    for L in [n*j for j in (1,2,5,10,30)]:
        N=L*(m+n)+1; s=christ(L*m+1,N)
        out.append(sum(1 for t in range(N) if s[(t+P)%N]!=s[t]))
    print((m,n),"n'=",np_,"#{t: s_{t+P'}!=s_t} for growing L:",out)
# (3)-(5) numerically on a stuck word, random crossing pair
rng=np.random.default_rng(1)
def mat(w,A,B):
    M=mp.eye(2)
    for c in w: M=M*(A if c==1 else B)
    return M
for trial in range(3):
    lam=mp.mpf(1+rng.random()); r=mp.mpf(0.2+rng.random()); p=mp.mpf(1+rng.random()); q=(1+r*r)/p
    A=mp.matrix([[lam,0],[0,1/lam]]); B=mp.matrix([[p,r],[r,q]])
    mu=(A[0,0]+A[1,1])**2+(p+q)**2+mp.re((A*B)[0,0]+(A*B)[1,1])**2-(A[0,0]+A[1,1])*(p+q)*((A*B)[0,0]+(A*B)[1,1])
    W=[int(c) for c in "0011001100110101"]; m=sum(W); n=len(W)-m   # letter 1 = A
    C=christ(m,len(W))
    trW=mp.re(mat(W,A,B)[0,0]+mat(W,A,B)[1,1]); trC=mp.re(mat(C,A,B)[0,0]+mat(C,A,B)[1,1])
    rows=[]
    for L in [n*j for j in (1,2,4,8)]:
        WL=mat(W,A,B)**L*A; CL=mat(christ(L*m+1,L*(m+n)+1),A,B)
        rows.append((L, float(mp.log(WL[0,0]+WL[1,1])/L), float(mp.log(CL[0,0]+CL[1,1])/L)))
    rhoW=max(abs(e) for e in mp.eig(mat(W,A,B))[0]); rhoC=max(abs(e) for e in mp.eig(mat(C,A,B))[0])
    print(f"mu={float(mu):.3f} trW={float(trW):.4g} trC={float(trC):.4g} logrhoW={float(mp.log(rhoW)):.5f} logrhoC={float(mp.log(rhoC)):.5f}")
    for row in rows: print("   L=%d  (1/L)log tr(W^L A)=%.5f  (1/L)log tr C_L=%.5f"%row)
