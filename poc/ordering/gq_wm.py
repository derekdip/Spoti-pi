import itertools, collections
exec(open('gq_word.py').read().split("C=collections.Counter()")[0])
tot=fail=conv=convfail=0; ex=[]; exc=[]
for N in range(4,12):
    for a in range(1,N//2+1):   # #ones a (symmetry)
        cls={}
        for pos in itertools.combinations(range(N),a):
            W=tuple(1 if i in pos else 0 for i in range(N)); W=canon(W)
            if W not in cls: cls[W]=tuple(tuple(wins(W,l)) for l in range(1,N))
        Ws=list(cls)
        for W in Ws:
            for W2 in Ws:
                if W==W2: continue
                if not all(majorized(list(cls[W2][l]),list(cls[W][l])) for l in range(N-1)): continue
                tot+=1
                if not safe(runs(W,0),runs(W2,0)):
                    fail+=1; len(ex)<5 and ex.append((W2,W))
print("pairs W2 window-majorized by W:",tot,"G_q-order failures:",fail,ex)
