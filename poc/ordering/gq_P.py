import math, numpy as np
exec(open('gq_paths4.py').read().split("left=0")[0])
def psym(kk, binary):
    k=list(kk); n=len(k); p=period(k); out=[]; v0=V(k)
    for i in range(p):
        for j in range(p):
            if binary:
                if not k[i]>k[j]: continue
            elif not (k[i]==max(k) and k[j]==min(k)): continue
            k2=kk.copy()
            for c in range(0,n,p):
                if binary: k2[i+c],k2[j+c]=k2[j+c],k2[i+c]
                else: k2[i+c]-=1; k2[j+c]+=1
            if binary and V(tuple(k2))>=v0-1e-9: continue
            out.append(k2)
    return out
tot={0:0,1:0}; bad={0:0,1:0}; ex=[]
for n in range(4,11):
    P=prep(n)
    for m in range(1,12):
        if n+m>15: continue
        C=mech(m,n)
        for k in comps(m,n):
            sp=max(k)-min(k)
            if sp==0: continue
            b = sp==1
            if b and min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            kk=np.array(k); M=psym(kk,b)
            for r,(Mat,J) in P.items():
                Kk=Mat@kk
                for q in qs:
                    tot[b]+=1
                    if not any(cx_leq(Mat@k2,Kk,q**J) for k2 in M):
                        bad[b]+=1; len(ex)<8 and ex.append((k,r,q,period(k)))
print("uneven: fails",bad[0],"/",tot[0],"  binary: fails",bad[1],"/",tot[1]); print(ex)
