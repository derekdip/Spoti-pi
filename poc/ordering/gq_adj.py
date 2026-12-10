import collections, numpy as np
exec(open('gq_rule.py').read().split("# sanity")[0])
pat_ok=collections.Counter(); pat_all=collections.Counter(); words=0; ex=[]
for n in range(4,12):
    P=prep(n)
    for m in range(1,n):
        C=mech(m,n)
        for k in comps(m,n):
            if max(k)-min(k)!=1: continue
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            if k!=min(tuple(k[i:]+k[:i]) for i in range(n)): continue
            if period(k)<n: continue
            words+=1; kk=np.array(k); oks=[]
            for t in range(n):
                for (i,j) in ((t,(t+1)%n),((t+1)%n,t)):
                    if not(k[i]==1 and k[j]==0): continue
                    k2=kk.copy(); k2[i],k2[j]=0,1
                    if V(tuple(k2))>=V(k)-1e-9: continue
                    # window of 4 around: oriented so the 1 moves rightwards
                    if j==(i+1)%n: p=(k[(i-1)%n],1,0,k[(j+1)%n])
                    else: p=(k[(i+1)%n],1,0,k[(j-1)%n])
                    good=all(cx_leq(Mat@k2,Mat@kk,q**J) for r,(Mat,J) in P.items() for q in qs)
                    pat_all[p]+=1; pat_ok[p]+=good; good and oks.append(p)
            if not oks: ex.append(k)
print("primitive binary non-C words",words,"with no good adjacent V-swap",len(ex),ex[:4])
for p in sorted(pat_all): print(p,"good",pat_ok[p],"of",pat_all[p])
