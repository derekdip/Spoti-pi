import itertools, collections
exec(open('seg_major.py').read().split("tot=bad=0")[0])
def allM(k):
    n=len(k); return {L:multisets(k,L) for L in range(1,n)}
def maj_all(MA,MB):  # MA ≺ MB for all L,r ?
    return all(majorized(MA[L][r],MB[L][r]) for L in MA for r in MA[L])
def single_cross(u,v):  # u more concentrated: CDF_u - CDF_v changes sign at most once (- then +)
    lo=min(min(u),min(v)); hi=max(max(u),max(v)); cu=collections.Counter(u); cv=collections.Counter(v)
    Fu=Fv=0; signs=[]
    for t in range(lo,hi+1):
        Fu+=cu[t]; Fv+=cv[t]; d=Fu-Fv
        if d!=0: signs.append(1 if d>0 else -1)
    # concentrated: F_u <= F_v below, >= above : signs pattern -,...,-,+,...,+
    return all(not(signs[i]==1 and signs[i+1]==-1) for i in range(len(signs)-1))
cache={}
t1=f1=0; t2=f2=0
for n in range(3,9):
    for m in range(1,10):
        if n+m>12: continue
        C=mech(m,n); MC=allM(C)
        for k in comps(m,n):
            Mk=allM(k)
            for L in Mk:
                for r in Mk[L]:
                    t2+=1; f2+= not single_cross(MC[L][r],Mk[L][r])
            if max(k)-min(k)>=2:
                t1+=1; ok=False
                for i in range(n):
                    for j in range(n):
                        if k[i]==max(k) and k[j]==min(k):
                            k2=list(k); k2[i]-=1; k2[j]+=1
                            if maj_all(allM(tuple(k2)),Mk): ok=True; break
                    if ok: break
                f1+= not ok
print(f"(1) uneven k with NO max->min transfer that reduces all multisets: {f1}/{t1}")
print(f"(2) (k,L,r) where balanced CDF is not single-crossing-concentrated: {f2}/{t2}")
