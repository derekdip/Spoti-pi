exec(open('wm_gen.py').read().split("stuck=[")[0])
def wins(W,l): N=len(W); return sorted(sum(W[(s+t)%N] for t in range(l)) for s in range(N))
def maj(u,v):
    a=b=0
    for x,y in zip(sorted(u,reverse=True),sorted(v,reverse=True)):
        a+=x;b+=y
        if a>b: return False
    return True
def word(k,view):  # rebuild word from runs: other-letter then runs of 'view' letter
    out=[]
    for x in k: out+= [1-view]+[view]*x
    return tuple(out)
stuck=[tuple(int(c) for c in l.strip()) for l in open('stuck.txt')]
rest=[]
for W in stuck:
    ok=False
    for view in (0,1):
        k=runs(W,view); n=len(k)
        for a in range(n):
            for b in range(n):
                if a==b or k[a]==0: continue
                s,st=sigma_dom(k,a,b)
                if s and st: ok=True
    if not ok: rest.append(W)
print(len(rest),"remaining")
for W in rest:
    N=len(W); best=None
    for view in (0,1):
        k=runs(W,view); n=len(k)
        for a in range(n):
            for b in range(n):
                if a==b or k[a]==0: continue
                k2=list(k); k2[a]-=1; k2[b]+=1; W2=word(k2,view)
                if all(maj(wins(W2,l),wins(W,l)) for l in range(1,N)) and any(wins(W2,l)!=wins(W,l) for l in range(1,N)):
                    best=(view,a,b,''.join(map(str,W2))); break
            if best: break
        if best: break
    print(''.join(map(str,W)), "strict WM single transfer:", best)
