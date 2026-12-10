import numpy as np, itertools
exec(open('mconvex.py').read().split("for trial")[0])
from mpmath import mp, mpf, matrix, exp, cos, sin
mp.dps=50
def run(a,b,phi,maxlen=15):
    a,b,phi=mpf(a),mpf(b),mpf(phi)
    R=matrix([[cos(phi),-sin(phi)],[sin(phi),cos(phi)]])
    B=R*matrix([[exp(b),0],[0,exp(-b)]])*R.T
    pw={}
    def Ak(k):
        if k not in pw: pw[k]=matrix([[exp(a*k),0],[0,exp(-a*k)]])
        return pw[k]
    def Z(k):
        M=matrix([[1,0],[0,1]])
        for ki in k: M=M*Ak(ki)*B
        return M[0,0]+M[1,1]
    tot=fail=0; ex=None
    for n in range(2,8):
        for m in range(2,13):
            if n+m>maxlen: continue
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                tot+=1; z0=Z(k)
                good=False
                for i in range(n):
                    if k[i]!=max(k): continue
                    for j in range(n):
                        if k[j]!=min(k): continue
                        k2=list(k); k2[i]-=1; k2[j]+=1
                        if Z(k2)<=z0: good=True; break
                    if good: break
                if not good:
                    fail+=1; ex=ex or k
    return tot,fail,ex
for a,b,phi in [(0.01,0.5,0.01),(0.01,2,0.01),(0.001,1,0.001),(2,0.1,0.01),(0.05,3,0.02),(1,1,1.5),(0.01,0.01,0.7),(3,3,0.001)]:
    print(f"a={a} b={b} phi={phi}:", run(a,b,phi))
