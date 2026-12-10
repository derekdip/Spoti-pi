import mpmath as mp
from math import gcd
exec(open('indep.py').read().split('# example pair')[0])
mp.mp.dps=50
A=mp.matrix([[2,0],[0,mp.mpf(1)/2]]); B=mp.matrix([[1,1],[1,2]])
for logt,name in [(mp.mpf('-0.83617027168648619843141559633'),'t*'),(mp.mpf(0),'t=1')]:
    vals=[]
    for N in range(1,17):
        for m in range(0,N+1):
            if gcd(m,N)!=1: continue
            vals.append((Lf(m,N,A,B)+(1-mp.mpf(m)/N)*logt,m,N))
    vals.sort()
    print(name,[(m,N,mp.nstr(v-vals[0][0],5)) for v,m,N in vals[:4]])
w='BBABBABABBABA'
def bal(w):
    n=len(w)
    for k in range(1,n):
        c=[sum(1 for i in range(k) if w[(s+i)%n]=='A') for s in range(n)]
        if max(c)-min(c)>1: return False
    return True
print(bal(w), w.count('A'), bal('BABAA'))
