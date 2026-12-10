import numpy as np
exec(open("rule_stress.py").read().split("for a,b,phi in")[0])
def run2(a,b,phi,maxlen):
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
    tot=fail=failany=0; ex=[]
    for n in range(3,10):
        for m in range(2,14):
            if n+m>maxlen: continue
            for k in comps(m,n):
                if max(k)-min(k)<2: continue
                tot+=1; z=Z(k); M,mn=max(k),min(k)
                ok=False; okany=False
                for i in range(n):
                    for j in range(n):
                        if k[i]<k[j]+2: continue
                        k2=list(k); k2[i]-=1; k2[j]+=1
                        if Z(k2)<=z:
                            okany=True
                            if k[i]==M and k[j]==mn: ok=True
                    if ok: break
                fail+= not ok; failany+= not okany
                if not ok and len(ex)<5: ex.append(k)
    return tot,fail,failany,ex
print(run2(0.01,0.01,0.7,17))
