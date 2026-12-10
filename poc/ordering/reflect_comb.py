import itertools
def comps(m,n):
    for c in itertools.combinations(range(m+n-1),n-1):
        prev=-1; out=[]
        for x in c+(m+n-1,): out.append(x-prev-1); prev=x
        yield tuple(out)
def has_dominating_reflection(k, any_pair=False):
    n=len(k); M,mn=max(k),min(k)
    for i in range(n):
        for j in range(n):
            if i==j: continue
            if any_pair:
                if k[i]<k[j]+2: continue
            elif k[i]!=M or k[j]!=mn: continue
            kk=list(map(float,k)); kk[i]-=.5; kk[j]+=.5
            # reflection sigma(y) = (i+j-y) mod n maps i<->j
            sig=lambda y:(i+j-y)%n
            # i's side: sites strictly closer (cyclic, along the arc) to i than to j... define via positions: walk from axis
            # sites y with sigma(y)!=y split into two orbits-halves; i's half = the set reachable from i without crossing fixed points/axis
            side=set(); y=i; d=(i-j)%n  # go away from j in both directions until hitting axis
            # simpler: y in i's side iff cyclic distance(y,i) < distance(y,j)
            dist=lambda p,q:min((p-q)%n,(q-p)%n)
            ok=all(kk[y]>=kk[sig(y)]-1e-12 for y in range(n) if dist(y,i)<dist(y,j))
            if ok: return True
    return False
tot=f1=f2=0; ex=[]
for n in range(3,10):
    for m in range(2,14):
        if n+m>18: continue
        for k in comps(m,n):
            if max(k)-min(k)<2: continue
            tot+=1
            a=has_dominating_reflection(k); b=has_dominating_reflection(k,True)
            f1+= not a; f2+= not b
            if not b and len(ex)<6: ex.append(k)
print("uneven",tot,"no dominating reflection (max/min pairs):",f1," (any pair with gap>=2):",f2); print(ex)
