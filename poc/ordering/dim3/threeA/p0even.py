"""Check of the proof of the p=0, s even case in class a:
 (J) F(c,c,r) <= F(c,0,c+r)   (pointwise AM-GM over closed walks: x_0 x_c x_2c <= x_c (x_0^2 + x_2c^2)/2; B >= 0 entrywise)
 (E) F(c,c,q-c) >= F(c,q/2,q/2)  (c=p endpoint if c <= q-c, q=c endpoint otherwise; all PD)
Also check (J) for indefinite entrywise-nonneg B (should hold: PD not used)."""
import numpy as np
rng=np.random.default_rng(9)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def F(l,A,Bp): return np.trace(A@Bp[l[0]]@A@Bp[l[1]]@A@Bp[l[2]])
bad=dict(J=0,E=0,Jind=0); n=0
for t in range(20000):
    d=rng.integers(3,6); A=np.diag(rng.exponential(size=d)**rng.uniform(1,3))
    while True:
        B=randpd(d,rng.uniform(.5,3)); B=np.abs(B)  # abs may break PD
        if np.linalg.eigvalsh(B).min()>0: break
    Bi=np.abs(rng.normal(size=(d,d))); Bi=(Bi+Bi.T)/2
    for M,key in ((B,'J'),(Bi,'Jind')):
        Bp=[np.linalg.matrix_power(M/np.abs(np.linalg.eigvalsh(M)).max(),k) for k in range(15)]
        for c in range(1,5):
            for r in range(0,7):
                if F((c,c,r),A,Bp)>F((c,0,c+r),A,Bp)*(1+1e-9)+1e-300: bad[key]+=1
    Bp=[np.linalg.matrix_power(B/np.linalg.eigvalsh(B).max(),k) for k in range(15)]
    for c in range(1,6):
        for q in range(2,13,2):
            n+=1
            if F((c,c,q-c),A,Bp)<F((c,q//2,q//2),A,Bp)*(1-1e-9) and q-c>=0: bad['E']+=1
print(bad)
