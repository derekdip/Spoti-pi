# Ergodic version checks for crossing pairs.
# chi(S_alpha) via Christoffel words of slope ~alpha; chi of Bernoulli / Markov / random-periodic measures with same frequency.
import numpy as np, math, random
random.seed(2); rng=np.random.default_rng(2)
def pair(lam,p,mu):
    r=math.sqrt(4-mu)/(lam-1/lam); q=(1+r*r)/p
    return np.diag([lam,1/lam]), np.array([[p,r],[r,q]])
def chi_word(A,B,w):
    v=np.array([1.,1.]); s=0
    for _ in range(3):
        for c in w:
            v=(A if c else B)@v; n=np.linalg.norm(v); s+=math.log(n) if _==2 else 0; v/=n
    return s/len(w)
def chris(m,N): return [((t+1)*m)//N-(t*m)//N for t in range(N)]
def L(A,B,alpha,N=2000):
    m=round(alpha*N); return chi_word(A,B,chris(m,N))
def chi_seq(A,B,seq):
    v=np.array([1.,1.]); s=0
    for i,c in enumerate(seq):
        v=(A if c else B)@v; n=np.linalg.norm(v); v/=n
        if i>=200: s+=math.log(n)
    return s/(len(seq)-200)
worst=1e9
for trial in range(12):
    lam=1+3*random.random(); p=0.2+3*random.random(); mu=random.uniform(-3,3.99)
    A,B=pair(lam,p,mu)
    # convexity of L on grid
    al=np.linspace(0.02,0.98,49); Ls=np.array([L(A,B,a) for a in al])
    sec=Ls[:-2]-2*Ls[1:-1]+Ls[2:]
    for a in (0.2,0.37,0.5,0.71):
        Lv=L(A,B,a,N=4000)
        # Bernoulli(alpha)
        b=chi_seq(A,B,(rng.random(200000)<a).astype(int))
        # Markov chain with frequency a and sticky transitions
        st=random.uniform(0.0,0.95); seq=[]; c=int(rng.random()<a)
        P01=(1-st)*a; P10=(1-st)*(1-a)   # stationary freq of 1 = a
        for _ in range(200000):
            seq.append(c); c = (1 if rng.random()<P01 else 0) if c==0 else (0 if rng.random()<P10 else 1)
        mk=chi_seq(A,B,seq)
        worst=min(worst,b-Lv,mk-Lv)
    print("pair %d mu=%.2f  min 2nd diff of L: %.2e  (convex if >= ~0)"%(trial,mu,sec.min()))
print("min over tests of chi(measure)-L(alpha):",worst)
