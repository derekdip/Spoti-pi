import itertools, numpy as np
exec(open('coefpos.py').read().split("Jmax=")[0])
tot=bad=0; ex=[]; pat={}
for n in range(3,11):
    cuts={j:np.array([signs_for_cuts(set(T),n) for T in itertools.combinations(range(n),2*j)]) for j in range(1,n//2+1)}
    for m in range(1,13):
        if n+m>17: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.02,0.2,0.7,1.5,3.0):
                for c in (0.0,0.37,-1.3,2.6,-0.5):
                    Dl=Deltas(k,C,n,a,c,cuts); sc=scale(k,C,n,a,c,cuts); tot+=1
                    s=['0' if abs(x)<=1e-10*sc else ('+' if x>0 else '-') for x in Dl]
                    key=''.join(s); pat[key]=pat.get(key,0)+1
                    seen_neg=False; viol=False
                    for x in s:
                        if x=='-': seen_neg=True
                        elif x=='+' and seen_neg: viol=True
                    if viol: bad+=1; len(ex)<6 and ex.append((k,a,c,key,Dl/sc))
print("cases",tot,"SC violations (- then +):",bad)
print("sign patterns:",sorted(pat.items(),key=lambda t:-t[1])[:15]); [print(e) for e in ex]
