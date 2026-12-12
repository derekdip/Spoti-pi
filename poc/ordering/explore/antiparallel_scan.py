import numpy as np, itertools, random, math
random.seed(1)
def necklaces(m,n):
    seen=set(); out=[]
    for pos in itertools.combinations(range(m+n),m):
        w=['B']*(m+n)
        for p in pos: w[p]='A'
        w=''.join(w)
        r=min(w[i:]+w[:i] for i in range(len(w)))
        if r not in seen: seen.add(r); out.append(r)
    return out
def christ(m,n):
    # lower Christoffel word
    return ''.join('A' if ( (i+1)*m//(m+n) - i*m//(m+n) ) else 'B' for i in range(m+n))
def can(w): return min(w[i:]+w[:i] for i in range(len(w)))
def specrad(M):
    return max(abs(np.linalg.eigvals(M)))
stats={'max_is_C':0,'min_is_C':0,'tot':0}
examples=[]
for trial in range(60):
    x,y=random.uniform(.05,.95),random.uniform(.05,.95)
    S=-10**random.uniform(-2,1.5)
    A=np.array([[x,0],[1,1]])/math.sqrt(x); B=np.array([[1,S],[0,y]])/math.sqrt(y)
    mu=np.trace(A)**2+np.trace(B)**2+np.trace(A@B)**2-np.trace(A)*np.trace(B)*np.trace(A@B)
    for m in range(1,7):
        for n in range(1,7):
            if math.gcd(m,n)!=1: continue
            ws=necklaces(m,n); C=can(christ(m,n))
            vals={}
            for w in ws:
                M=np.eye(2)
                for ch in w: M=M@(A if ch=='A' else B)
                vals[w]=specrad(M)
            wmax=max(vals,key=vals.get); wmin=min(vals,key=vals.get)
            stats['tot']+=1; stats['max_is_C']+= (wmax==C); stats['min_is_C']+=(wmin==C)
            if trial<6 and (m,n) in [(2,3),(3,4),(2,5)]:
                examples.append((round(mu,3),round(S,3),(m,n),'max',wmax,'min',wmin,'C',C))
print(stats)
for e in examples: print(e)
