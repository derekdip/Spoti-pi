import math, collections
stuck=[l.strip() for l in open('stuck.txt')]
def H(W):
    N=len(W); m=W.count('1'); h=[0]
    for c in W: h.append(h[-1]+N*int(c)-m)
    return h[:N]
for s in stuck:
    N=len(s); h=H(s); mx=max(h); M=[t for t in range(N) if h[t]==mx]
    d=math.gcd(s.count('1'),N)
    mid=[x for x in M if any(((x-l)%N in M) and ((x+l)%N in M) for l in range(1,N))]
    print(s,"N",N,"d",d,"maxima",M,"gaps",[ (M[(j+1)%len(M)]-M[j])%N for j in range(len(M))],"all midpoints:",len(mid)==len(M))
