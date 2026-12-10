# Iterative version: is every uneven composition k NON-terminal, i.e. conv(dihedral orbit of k) contains an integer
# composition k' (same sum, entries>=0) with sum k'^2 < sum k^2 ?
import itertools, numpy as np
from scipy.optimize import linprog
exec(open('hull_lemma.py').read().split("for group in")[0])
tot=stuck=0; ex=[]; seen=set()
for n in range(3,9):
    for m in range(2,13):
        if n+m>15: continue
        allc=list(comps(m,n))
        for k in allc:
            if max(k)-min(k)<2: continue
            c=canon(k)
            if c in seen: continue
            seen.add(c); tot+=1
            O=orbit(k,'dihedral'); s2=sum(x*x for x in k)
            # candidates: compositions with smaller sum of squares, and each coordinate within [min k, max k]
            cands=[kk for kk in allc if sum(x*x for x in kk)<s2 and min(kk)>=min(k) and max(kk)<=max(k)]
            if not any(in_hull(np.array(kk,float),O) for kk in cands):
                stuck+=1; ex.append(k)
print("uneven necklaces",tot,"stuck (no more-even integer point in dihedral hull):",stuck); import collections; print(collections.Counter(len(e) for e in ex)); [print(e) for e in ex if len(e)>=6][:0]; print([e for e in ex if len(e)>=6][:25])
