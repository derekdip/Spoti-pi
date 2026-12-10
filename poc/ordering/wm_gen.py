import math
def runs(W,a):
    N=len(W); b=1-a; idx=[i for i in range(N) if W[i]==b]; return [ (idx[(s+1)%len(idx)]-i-1)%N for s,i in enumerate(idx)]
def sigma_dom(k,a,b):
    """transfer a->b; check every arc containing a not b has K >= K(mirror)+1; return (ok, strict)"""
    n=len(k); strict=False
    for u in range(1,n):          # extends u-1 left of a
        for v in range(1,n):      # extends v-1 right of a
            if u+v-1>=n: continue
            arc=[(a-u+1+t)%n for t in range(u+v-1)]
            if b in arc: continue
            mir=[(a+b-x)%n for x in arc]
            d=sum(k[x] for x in arc)-sum(k[x] for x in mir)
            if d<1: return False,False
            if d>=2: strict=True
    return True,strict
stuck=[tuple(int(c) for c in l.strip()) for l in open('stuck.txt')]
found=0; ex=[]
for W in stuck:
    ok=False
    for view in (0,1):
        k=runs(W,view); n=len(k)
        for a in range(n):
            for b in range(n):
                if a==b or k[a]==0: continue
                s,st=sigma_dom(k,a,b)
                if s and st: ok=(view,a,b); break
            if ok: break
        if ok: break
    found+= bool(ok)
    if not ok and len(ex)<5: ex.append(''.join(map(str,W)))
m=[sum(W) for W in stuck]
print("stuck words",len(stuck),"with a strict sigma-dominant transfer:",found,"| gcd>1 for all:",all(math.gcd(sum(W),len(W))>1 for W in stuck), ex)
