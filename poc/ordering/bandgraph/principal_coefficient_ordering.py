import itertools, collections, math
def padd(a,b):
    r=dict(a)
    for k,v in b.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
def pmulmono(a,e):
    return {tuple(x+y for x,y in zip(k,e)):v for k,v in a.items()}
def F(word):
    N=len(word); lab=[0]
    for c in word[:-1]: lab.append((lab[-1]+(1 if c=='A' else -1))%3)
    assert (lab[-1]+(1 if word[-1]=='A' else -1))%3==0
    tot={}
    for s0 in (0,1):
        # dp over states, weight on element i
        e0=[0,0,0]; e0[lab[0]]+=s0
        cur={s0:{tuple(e0):1}}
        for i in range(N):
            nxt=collections.defaultdict(dict)
            for s,poly in cur.items():
                for t in (0,1):
                    c=word[i]
                    if c=='A' and s==0 and t==1: continue
                    if c=='B' and s==1 and t==0: continue
                    if i==N-1:
                        if t!=s0: continue
                        nxt[t]=padd(nxt[t],poly)
                    else:
                        e=[0,0,0]; e[lab[i+1]]+=t
                        nxt[t]=padd(nxt[t],pmulmono(poly,tuple(e)))
            cur=nxt
        tot=padd(tot,cur.get(s0,{}))
    return tot
def christoffel(m,n):
    # lower Christoffel word with m A's, n B's (A up)
    w=[]; 
    for k in range(1,m+n+1):
        w.append('A' if math.floor(k*m/(m+n))>math.floor((k-1)*m/(m+n)) else 'B')
    return ''.join(w)
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def words(m,n):
    out=set()
    for pos in itertools.combinations(range(m+n),m):
        w=['B']*(m+n)
        for p in pos: w[p]='A'
        out.add(canon(''.join(w)))
    return out
perms=list(itertools.permutations(range(3)))
def permute(P,p): return {tuple(k[p[i]] for i in range(3)):v for k,v in P.items()}
def dominates(C,W):
    D=padd(C,{k:-v for k,v in W.items()}); return all(v>=0 for v in D.values()) and D!={}
for m,n in [(5,11),(11,5),(1,7),(7,1),(7,13),(13,7)]:
    if (m-n)%6: continue
    C=canon(christoffel(m,n)); FC=F(C); ws=words(m,n)
    res=collections.Counter()
    for w in ws:
        if w==C: continue
        Fw=F(w)
        shift=any(dominates(FC,permute(Fw,p)) for p in [(0,1,2),(1,2,0),(2,0,1)])
        anyp=any(dominates(FC,permute(Fw,p)) for p in perms)
        # q-specialization
        qC=collections.Counter(); qW=collections.Counter()
        for k,v in FC.items(): qC[sum(k)]+=v
        for k,v in Fw.items(): qW[sum(k)]+=v
        qdom=all(qC[d]>=qW[d] for d in set(qC)|set(qW))
        res[(qdom,shift,anyp)]+=1
    print((m,n),'words',len(ws),'Christoffel',C,'(q-dominated, 3-var dominated up to rotation of labels, up to any relabel):',dict(res))
print('--- restricted to words crossing each arc as often as C (up to relabel) ---')
def counts(w):
    lab=[0]
    for c in w[:-1]: lab.append((lab[-1]+(1 if c=='A' else -1))%3)
    return tuple(sorted(collections.Counter(lab)[i] for i in range(3)))
for m,n in [(5,11),(7,13)]:
    C=canon(christoffel(m,n)); FC=F(C); cc=counts(C); r=collections.Counter()
    for w in words(m,n):
        if w==C: continue
        same = counts(w)==cc
        Fw=F(w)
        r[(same, any(dominates(FC,permute(Fw,p)) for p in perms))]+=1
    print((m,n),'C arc counts',cc, {('same counts' if k[0] else 'diff counts', 'dominated' if k[1] else 'NOT'):v for k,v in r.items()})
