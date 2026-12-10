import numpy as np, math, random
exec(open('erg1.py').read().split('worst=1e9')[0])
random.seed(2); rng=np.random.default_rng(5)
rows=[]
for trial in range(12):
    lam=1+3*random.random(); p=0.2+3*random.random(); mu=random.uniform(-3,3.99)
    A,B=pair(lam,p,mu)
    al=np.linspace(0.02,0.98,49); Ls=np.array([L(A,B,a) for a in al]); sec=Ls[:-2]-2*Ls[1:-1]+Ls[2:]
    for a in (0.2,0.37,0.5,0.71):
        Lv=L(A,B,a,N=4000)
        reps=[chi_seq(A,B,(rng.random(100000)<a).astype(int)) for _ in range(8)]
        rows.append((np.mean(reps)-Lv, np.std(reps)/math.sqrt(8), trial, a, mu))
rows.sort()
for r in rows[:5]: print("bernoulli gap %.4f  (se %.4f) trial %d alpha %.2f mu %.2f"%r)
