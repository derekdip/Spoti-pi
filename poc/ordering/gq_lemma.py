import itertools, collections, numpy as np
exec(open('h_lemma.py').read().split("tot=bad=0")[0])
qs=(0.02,0.1,0.3,0.5,0.7,0.9,0.99)
tot=bad=0; ex=[]
for n in range(3,12):
    byr=collections.defaultdict(list)
    for mask in range(1,2**n-1):
        byr[bin(mask).count('1')].append(([i for i in range(n) if mask>>i&1],arcs(mask,n)))
    for m in range(1,14):
        if n+m>17: continue
        C=mech(m,n)
        for k in comps(m,n):
            for r,lst in byr.items():
                Kk=np.array([sum(k[i] for i in S) for S,j in lst]); KC=np.array([sum(C[i] for i in S) for S,j in lst]); J=np.array([j for S,j in lst])
                Ts=range(min(Kk.min(),KC.min()),max(Kk.max(),KC.max())+1)
                for q in qs:
                    w=q**J; tot+=1
                    if any((w*np.maximum(Kk-T,0)).sum() < (w*np.maximum(KC-T,0)).sum()-1e-9 for T in Ts):
                        bad+=1; len(ex)<5 and ex.append((k,r,q))
print("G_q checks",tot,"failures",bad); print(ex)
