import itertools, numpy as np
from scipy.special import comb
exec(open('coefpos.py').read().split("Jmax=")[0])
tot=bad=0; ex=[]; badL={}
for n in range(3,11):
    N=n//2
    cuts={j:np.array([signs_for_cuts(set(T),n) for T in itertools.combinations(range(n),2*j)]) for j in range(1,N+1)}
    for m in range(1,13):
        if n+m>17: continue
        C=mech(m,n)
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            for a in (0.02,0.2,0.7,1.5,3.0):
                for c in (0.0,0.37,-1.3,2.6,-0.5):
                    Dl=Deltas(k,C,n,a,c,cuts); sc=scale(k,C,n,a,c,cuts); tot+=1
                    e=[sum(comb(N-j,L-j)*Dl[j-1] for j in range(1,L+1)) for L in range(1,N+1)]
                    neg=[L for L,v in zip(range(1,N+1),e) if v< -1e-10*sc*comb(N,L)]
                    if neg:
                        bad+=1; badL[(n,neg[0])]=badL.get((n,neg[0]),0)+1
                        if len(ex)<5: ex.append((k,a,c,[x/sc for x in e]))
print("cases",tot,"E(s) with a negative coefficient:",bad, badL); [print(x) for x in ex]
