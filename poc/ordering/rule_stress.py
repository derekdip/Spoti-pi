import numpy as np
import itertools, sys
from mpmath import mp, mpf, matrix, exp, cos, sin
mp.dps=40
exec(open("mconvex.py").read().split("for trial")[0])
def dist(i,j,n): return min((i-j)%n,(j-i)%n)
def pick(k):
    n=len(k); M,mn=max(k),min(k); nb=lambda x:k[(x-1)%n]+k[(x+1)%n]
    pairs=[(i,j) for i in range(n) if k[i]==M for j in range(n) if k[j]==mn]
    return max(pairs,key=lambda p:(nb(p[0])-nb(p[1]),-dist(*p,n)))
def run(a,b,phi,maxlen):
    a,b,phi=mpf(a),mpf(b),mpf(phi)
    R=matrix([[cos(phi),-sin(phi)],[sin(phi),cos(phi)]]); B=R*matrix([[exp(b),0],[0,exp(-b)]])*R.T
    cache={}
    def Ak(k):
        if k not in cache: cache[k]=matrix([[exp(a*k),0],[0,exp(-a*k)]])*B
        return cache[k]
    def Z(k):
        M_=matrix([[1,0],[0,1]])
        for ki in k: M_=M_*Ak(ki)
        return M_[0,0]+M_[1,1]
    tot=fail=0; ex=[]
    for n in range(3,10):
        for m in range(2,14):
            if n+m>maxlen: continue
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                i,j=pick(k); k2=list(k); k2[i]-=1; k2[j]+=1; tot+=1
                if Z(k2)>Z(k): fail+=1; len(ex)<3 and ex.append(k)
    return tot,fail,ex
for a,b,phi in [(0.01,0.5,0.01),(0.01,2,0.01),(0.001,1,0.001),(2,0.1,0.01),(0.05,3,0.02),(1,1,1.5),(0.01,0.01,0.7),(3,3,0.001),(0.3,0.3,0.3),(0.7,1.2,0.2)]:
    print(f"a={a} b={b} phi={phi}:", run(a,b,phi,17), flush=True)
