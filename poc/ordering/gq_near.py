import numpy as np
exec(open('gq_rule.py').read().split("# sanity")[0])
def cd(i,j,n): return min((i-j)%n,(j-i)%n)
tot=bad=nearbad=0; ex=[]
for n in range(3,10):
    P=prep(n)
    for m in range(2,13):
        if n+m>14: continue
        for k in comps(m,n):
            if max(k)-min(k)<2 or period(k)<n: continue
            if k!=min(tuple(k[i:]+k[:i]) for i in range(n)): continue
            kk=np.array(k); tot+=1
            pairs=[(i,j) for i in range(n) for j in range(n) if k[i]==max(k) and k[j]==min(k)]
            dmin=min(cd(i,j,n) for i,j in pairs)
            def good(i,j):
                k2=kk.copy(); k2[i]-=1; k2[j]+=1
                return all(cx_leq(Mat@k2,Mat@kk,q**J) for r,(Mat,J) in P.items() for q in qs)
            g=[p for p in pairs if good(*p)]
            bad+= not g
            if not any(cd(i,j,n)==dmin for i,j in g): nearbad+=1; len(ex)<6 and ex.append(k)
print("primitive uneven words",tot,"no uniform max->min move",bad,"no uniform NEAREST max->min move",nearbad,ex)
