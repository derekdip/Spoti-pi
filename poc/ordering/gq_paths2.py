import math, numpy as np
exec(open('gq_paths.py').read().split("ta=fa=tb=fb=0")[0])
# (b) diagnostics: list all failures with gcd; and test 2-step paths (any V-decreasing word reachable by <=2 swaps)
fails=[]; twofix=0
for n in range(4,11):
    P=prep(n)
    for m in range(1,n):
        C=mech(m,n)
        for k in comps(m,n):
            if max(k)-min(k)!=1: continue
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            kk=np.array(k); v0=V(k)
            sw=[]
            for i in range(n):
                for j in range(n):
                    if k[i]>k[j]:
                        k2=kk.copy(); k2[i],k2[j]=k2[j],k2[i]; sw.append(k2)
            for r,(Mat,J) in P.items():
                Kk=Mat@kk
                for q in qs:
                    w=q**J
                    if any(V(tuple(k2))<v0-1e-9 and cx_leq(Mat@k2,Kk,w) for k2 in sw): continue
                    g=math.gcd(sum(k),n)
                    # two-step: swaps then swap, final V lower, final reduces
                    ok2=False
                    for k2 in sw:
                        for i in range(n):
                            for j in range(n):
                                if k2[i]>k2[j]:
                                    k3=k2.copy(); k3[i],k3[j]=k3[j],k3[i]
                                    if V(tuple(k3))<v0-1e-9 and cx_leq(Mat@k3,Kk,w): ok2=True;break
                            if ok2:break
                        if ok2:break
                    twofix+=ok2; fails.append((k,r,q,g,ok2))
for f in fails: print(f)
print("fails",len(fails),"fixed by 2-swap",twofix, "all gcd>1:",all(f[3]>1 for f in fails))
