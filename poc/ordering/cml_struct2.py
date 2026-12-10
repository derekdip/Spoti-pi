import itertools, collections
exec(open('cml_struct.py').read().split("cache={}")[0])
t1=f1=f1any=0; t3=f3=0; ex3=[]
memo={}
def getM(k):
    if k not in memo: memo[k]=allM(k)
    return memo[k]
for n in range(3,9):
    for m in range(1,10):
        if n+m>12: continue
        C=mech(m,n)
        for k in comps(m,n):
            Mk=getM(k)
            if max(k)-min(k)>=2:
                for L in Mk:
                    for r in Mk[L]:
                        t1+=1; ok=okany=False
                        for i in range(n):
                            for j in range(n):
                                if k[i]>=k[j]+2:
                                    k2=list(k); k2[i]-=1; k2[j]+=1; M2=getM(tuple(k2))
                                    if majorized(M2[L][r],Mk[L][r]):
                                        okany=True
                                        if k[i]==max(k) and k[j]==min(k): ok=True
                        f1+= not ok; f1any+= not okany
            elif max(k)-min(k)==1:   # binary level (after subtracting q): swap a 'q+1' with a 'q'
                isC=min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n))
                if isC: continue
                for L in Mk:
                    for r in Mk[L]:
                        t3+=1; ok=False
                        for i in range(n):
                            for j in range(n):
                                if k[i]>k[j]:
                                    k2=list(k); k2[i],k2[j]=k2[j],k2[i]; M2=getM(tuple(k2))
                                    if majorized(M2[L][r],Mk[L][r]) and M2[L][r]!=sorted(Mk[L][r]) and sorted(M2[L][r])!=sorted(Mk[L][r]):
                                        ok=True; break
                            if ok: break
                        if not ok:
                            # allow 'equal' multiset swaps only if they lead toward C? record
                            f3+=1; len(ex3)<5 and ex3.append((k,L,r))
print(f"(1') per (L,r): no max->min transfer reducing: {f1}/{t1}; no gap>=2 transfer reducing: {f1any}/{t1}")
print(f"(3) binary non-Christoffel (k,L,r): no swap strictly reducing: {f3}/{t3}", ex3)
