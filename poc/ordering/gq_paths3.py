import math, numpy as np
exec(open('gq_paths.py').read().split("ta=fa=tb=fb=0")[0])
def moves(kk):
    k=list(kk); out=[]
    for i in range(len(k)):
        if k[i]!=max(k): continue
        for j in range(len(k)):
            if k[j]!=min(k): continue
            k2=kk.copy(); k2[i]-=1; k2[j]+=1; out.append(k2)
    return out
tot=one=two=0; ex=[]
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
                    one+=1
                    # two max->min transfers (second on the intermediate word), or a single transfer max->any-lower ... test 2-step
                    ok=any(cx_leq(Mat@k3,Kk,w) for k2 in M1 for k3 in moves(k2))
                    two+=ok
                    if not ok and len(ex)<6: ex.append((k,r,q,math.gcd(m,n)))
print("one-step fails",one,"fixed by two max->min steps",two,ex)
