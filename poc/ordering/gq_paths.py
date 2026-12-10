import itertools, collections, numpy as np
exec(open('h_lemma.py').read().split("tot=bad=0")[0])
qs=(0.05,0.3,0.6,0.9)
def prep(n):
    byr=collections.defaultdict(list)
    for mask in range(1,2**n-1):
        byr[bin(mask).count('1')].append(([i for i in range(n) if mask>>i&1],arcs(mask,n)))
    return {r:(np.array([[1 if i in S else 0 for i in range(n)] for S,j in lst]),np.array([j for S,j in lst])) for r,lst in byr.items()}
def cx_leq(KA,KB,w):  # weighted: KA <=_cx KB  (equal weighted means assumed)
    Ts=range(int(min(KA.min(),KB.min())),int(max(KA.max(),KB.max()))+1)
    return all((w*np.maximum(KA-T,0)).sum() <= (w*np.maximum(KB-T,0)).sum()+1e-9 for T in Ts)
def V(w):
    n=len(w); a=sum(w)/n; return sum((sum(w[(s+t)%n] for t in range(l))-l*a)**2 for l in range(1,n) for s in range(n))
ta=fa=tb=fb=0; exb=[]
for n in range(4,11):
    P=prep(n)
    for m in range(1,12):
        if n+m>15: continue
        C=mech(m,n)
        for k in comps(m,n):
            kk=np.array(k)
            if max(k)-min(k)>=2:
                for r,(Mat,J) in P.items():
                    Kk=Mat@kk
                    for q in qs:
                        w=q**J; ta+=1; ok=False
                        for i in range(n):
                            if k[i]!=max(k): continue
                            for j in range(n):
                                if k[j]!=min(k): continue
                                k2=kk.copy(); k2[i]-=1; k2[j]+=1
                                if cx_leq(Mat@k2,Kk,w): ok=True; break
                            if ok: break
                        fa+= not ok
            elif max(k)-min(k)==1 and m<n:
                if min(tuple(k[i:]+k[:i]) for i in range(n))==min(tuple(C[i:])+tuple(C[:i]) for i in range(n)): continue
                v0=V(k)
                for r,(Mat,J) in P.items():
                    Kk=Mat@kk
                    for q in qs:
                        w=q**J; tb+=1; ok=False
                        for i in range(n):
                            for j in range(n):
                                if k[i]>k[j]:
                                    k2=kk.copy(); k2[i],k2[j]=k2[j],k2[i]
                                    if V(tuple(k2))<v0-1e-9 and cx_leq(Mat@k2,Kk,w): ok=True; break
                            if ok: break
                        if not ok: fb+=1; len(exb)<5 and exb.append((k,r,q))
print(f"(a) uneven k, per (r,q): no max->min transfer reducing: {fa}/{ta}")
print(f"(b) binary non-Christoffel, per (r,q): no V-decreasing swap reducing: {fb}/{tb}", exb)
