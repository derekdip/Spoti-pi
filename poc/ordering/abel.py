# Delta_j(k) = G_j(k) - G_j(C), G_j(k) = sum over cut-sets T (|T|=2j, cuts at bond positions) of 2cosh(a*sum_i eps_i (k_i+c))
# Test partial sums S_J = sum_{j<=J} Delta_j >= 0 for all J, many (a,c).
import itertools, numpy as np
def comps(m,n):
    for cc in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in cc+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def mech(m,n): return tuple(((i+1)*m)//n-(i*m)//n for i in range(n))
def signs_for_cuts(T,n):
    # cut after site t (bond between t and t+1) flips sign; start + at site 0... sign pattern up to global flip (cosh even)
    eps=[]; s=1
    for i in range(n):
        eps.append(s)
        if i in T: s=-s
    return np.array(eps)
rng=np.random.default_rng(4)
AC=[(a,c) for a in (0.02,0.2,0.7,1.5,3.0) for c in (0.0,0.37,-1.3,2.6)]
tot=bad=0; ex=[]
for n in range(3,9):
    cuts={j:[np.array(signs_for_cuts(set(T),n)) for T in itertools.combinations(range(n),2*j)] for j in range(1,n//2+1)}
    for m in range(1,12):
        if n+m>15: continue
        C=np.array(mech(m,n))
        for k in comps(m,n):
            if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            k=np.array(k)
            for a,c in AC:
                S=0.0; mag=0.0; tot+=1; okall=True
                for j in range(1,n//2+1):
                    E=np.array(cuts[j])
                    Gk=2*np.cosh(a*(E@(k+c))).sum(); GC=2*np.cosh(a*(E@(C+c))).sum()
                    S+=Gk-GC; mag+=Gk+GC
                    if S< -1e-9*mag: okall=False
                if not okall:
                    bad+=1
                    if len(ex)<6: ex.append((tuple(k),a,c))
print("checks",tot,"partial-sum failures",bad); print(ex)
