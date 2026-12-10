"""On general-PD pairs that violate three-A minimality: which step of the reduction fails?"""
import numpy as np
rng=np.random.default_rng(5)
def randpd(d,sc):
    S=rng.normal(size=(d,d))*sc; S=(S+S.T)/2; w,V=np.linalg.eigh(S); return V@np.diag(np.exp(w))@V.T
def F(l,A,B):
    P=np.eye(len(A))
    for t in l: P=P@A@np.linalg.matrix_power(B,t)
    return np.trace(P)
christ=lambda n: [((t+1)*n)//3-(t*n)//3 for t in range(3)]
found=0; tries=0
while found<6 and tries<20000:
    tries+=1; d=rng.integers(3,5); sc=rng.uniform(1,4); A=randpd(d,sc); B=randpd(d,sc)
    for n in range(3,9):
        fb=F(christ(n),A,B)
        for a in range(n+1):
            for b in range(n+1-a):
                l=(a,b,n-a-b)
                if F(l,A,B)<fb*(1-1e-9):
                    found+=1
                    # discrete convexity along line with fixed middle coordinate
                    srt=sorted(l); c=srt[1]; s=n-c
                    seq=[F((c,p,s-p),A,B) for p in range(s+1)]
                    d2=[seq[i-1]+seq[i+1]-2*seq[i] for i in range(1,s)]
                    print(f"n={n} l={l} F={F(l,A,B):.4g} Fbal={fb:.4g}; fixed c={c}: seq {np.round(seq,4).tolist()} min 2nd diff {min(d2) if d2 else None:.3g}; signs of seq {[np.sign(x) for x in seq]}")
                    break
            else: continue
            break
        else: continue
        break
print("tries",tries)
