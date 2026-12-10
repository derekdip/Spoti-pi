import math, numpy as np
exec(open('gq_P.py').read().split("tot={0:0")[0])
# exact criterion: move unit i->j (D=k_i-k_j>=1) reduces iff for all T:
#   sum_{R∋i∌j, K_R>=T+D} q^{arcs(R-i+j)} <= sum_{R∋i∌j, K_R>=T+1} q^{arcs(R)}
def crit(k,i,j,n,r,q):
    D=k[i]-k[j]; L=[];
    for mask in range(2**n):
        if bin(mask).count('1')!=r or not mask>>i&1 or mask>>j&1: continue
        K=sum(k[t] for t in range(n) if mask>>t&1)
        L.append((K,q**arcs(mask,n),q**arcs(mask^(1<<i)^(1<<j),n)))
    if not L: return True
    for T in range(min(x[0] for x in L)-D-1,max(x[0] for x in L)+1):
        if sum(w2 for K,w,w2 in L if K>=T+D) > sum(w for K,w,w2 in L if K>=T+1)+1e-12: return False
    return True
# sanity vs cx_leq on random cases
import random; random.seed(1); agree=0
for _ in range(400):
    n=random.randint(4,8); k=[random.randint(0,3) for _ in range(n)]
    i,j=random.sample(range(n),2)
    if k[i]<=k[j]: continue
    r=random.randint(1,n-1); q=random.choice(qs); P=prep(n); Mat,J=P[r]
    k2=np.array(k); k2[i]-=1; k2[j]+=1
    agree+= crit(k,i,j,n,r,q)==cx_leq(Mat@k2,Mat@np.array(k),q**J)
print("criterion sanity agree:",agree)
# uniform moves: one (period-symmetric) move that works for all r,q
nou=0; noadj=0; tot=0; exu=[]
for n in range(4,11):
    P=prep(n)
    for m in range(1,12):
        if n+m>14: continue
        C=mech(m,n)
        for k in comps(m,n):
            sp=max(k)-min(k)
            if sp==0: continue
            b=sp==1
            if b and min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
            if k!=min(tuple(k[i:]+k[:i]) for i in range(n)): continue  # one per rotation class
            kk=np.array(k); M=psym(kk,b); tot+=1
            good=[k2 for k2 in M if all(cx_leq(Mat@k2,Mat@kk,q**J) for r,(Mat,J) in P.items() for q in qs)]
            if not good: nou+=1; len(exu)<6 and exu.append(k)
            if b:
                adj=[k2 for k2 in good if sum(abs(a-c) for a,c in zip(k2,kk))>0 and any(k2[t]!=kk[t] and k2[(t+1)%n]!=kk[(t+1)%n] for t in range(n))]
                noadj+= not adj
print("words",tot,"no uniform move",nou,exu,"binary with no uniform adjacent move",noadj)
