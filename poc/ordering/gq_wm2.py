import itertools
exec(open('gq_word.py').read().split("C=collections.Counter()")[0])
tot=agree=0; ex=[]
for N in range(4,11):
    for a in range(1,N//2+1):
        cls={}
        for pos in itertools.combinations(range(N),a):
            W=canon(tuple(1 if i in pos else 0 for i in range(N)))
            if W not in cls: cls[W]=[wins(W,l) for l in range(1,N)]
        Ws=list(cls)
        for W in Ws:
            for W2 in Ws:
                if W==W2: continue
                wm=all(majorized(cls[W2][l],cls[W][l]) for l in range(N-1))
                s=safe(runs(W,0),runs(W2,0)); tot+=1; agree+= wm==s
                if wm!=s and len(ex)<5: ex.append((W2,W,wm,s))
print("ordered pairs",tot,"G_q-order == window-majorization:",agree,ex)
