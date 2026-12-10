import math, numpy as np
exec(open('gq_paths3.py').read().split("tot=one=two=0")[0])
def period(k):
    n=len(k)
    for p in range(1,n+1):
        if n%p==0 and all(k[i]==k[(i+p)%n] for i in range(n)): return p
def pmoves(kk):  # same max->min transfer in every period copy
    k=list(kk); n=len(k); p=period(k); out=[]
    for i in range(p):
        if k[i]!=max(k): continue
        for j in range(p):
            if k[j]!=min(k): continue
            k2=kk.copy()
            for c in range(0,n,p): k2[i+c]-=1; k2[j+c]+=1
            out.append(k2)
    return out
left=0; per=0; fixedp=0; ex=[]
for n in range(4,11):
    P=prep(n)
    for m in range(1,12):
        if n+m>15: continue
        for k in comps(m,n):
            if max(k)-min(k)<2: continue
            kk=np.array(k); M1=moves(kk)
            for r,(Mat,J) in P.items():
                Kk=Mat@kk
                for q in qs:
                    w=q**J
                    if any(cx_leq(Mat@k2,Kk,w) for k2 in M1): continue
                    if any(cx_leq(Mat@k3,Kk,w) for k2 in M1 for k3 in moves(k2)): continue
                    left+=1; per+= period(k)<n
                    ok=any(cx_leq(Mat@k2,Kk,w) for k2 in pmoves(kk)); fixedp+=ok
                    if not ok: ex.append((k,r,q))
print("left",left,"periodic",per,"fixed by periodic move",fixedp,ex[:5])
# also: does periodic-first rule fix ALL one-step failures among periodic words?
