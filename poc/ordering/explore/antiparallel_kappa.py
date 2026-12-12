import numpy as np, itertools, random, math
exec(open(__file__.replace('antiparallel_kappa','antiparallel_scan')).read().split('stats=')[0])
random.seed(3)
rows=[]
for trial in range(1500):
    x,y=random.uniform(.05,.95),random.uniform(.05,.95)
    S=-10**random.uniform(-2,1.5)
    A=np.array([[x,0],[1,1]])/math.sqrt(x); B=np.array([[1,S],[0,y]])/math.sqrt(y)
    tA,tB,tAB=np.trace(A),np.trace(B),np.trace(A@B)
    kappa=abs(tAB)-tA*tB/2
    nmax=nmin=nminK=tot=0; ell=0
    for m in range(1,6):
        for n in range(1,6):
            if math.gcd(m,n)!=1: continue
            ws=necklaces(m,n); C=can(christ(m,n)); K=can('A'*m+'B'*n); vals={}
            for w in ws:
                M=np.eye(2)
                for ch in w: M=M@(A if ch=='A' else B)
                vals[w]=abs(np.trace(M)); ell+= vals[w]<2
            tot+=1; nmax+= max(vals,key=vals.get)==C; nmin+= min(vals,key=vals.get)==C; nminK+= min(vals,key=vals.get)==K
    rows.append((kappa,tAB,nmax/tot,nmin/tot,nminK/tot,ell))
for name,cond in [('kappa>0',lambda r:r[0]>0),('kappa<0',lambda r:r[0]<0)]:
    sel=[r for r in rows if cond(r)]
    print(name,len(sel),'maxC all-1 frac',np.mean([r[2]==1 for r in sel]),'mean maxC',np.mean([r[2] for r in sel]).round(3),
          'minClustered all-1 frac',np.mean([r[4]==1 for r in sel]),'any elliptic',np.mean([r[5]>0 for r in sel]))
bad=[r for r in rows if r[0]>0 and (r[2]<1 or r[4]<1)]
print('kappa>0 failures',len(bad)); print([tuple(round(v,3) for v in r) for r in bad[:10]])
