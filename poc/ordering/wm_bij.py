import random, itertools
# positions t=0..n-1 on a cycle; bond t = (t, t+1 mod n); bond n-1 = (n-1,0) = b*
def boundaries(S,n): return {t for t in range(n) if ((t in S) != (((t+1)%n) in S))}
def mir_pos(t,n): return n-1-t
def mir_bond(b,n): return (n-2-b)%n          # bond (t,t+1) -> (n-2-t, n-1-t)
def Phi(C,S,n):
    m=None
    for t in range(1,(n+1)//2+1):
        if t>=n-t: m=t; break                # reached middle
        sym = (t in S)==((n-1-t) in S)
        both = ((t-1) in C) and (mir_bond(t-1,n) in C)
        if sym or both: m=t; break
    if m is None: m=n//2
    outer=set(range(m))|set(range(n-m,n))
    S2={ (mir_pos(t,n) if t in outer else t) for t in S }
    # bonds fully inside outer region or at its borders get mirrored; middle bonds fixed
    def outer_bond(b): return (b in outer) and (((b+1)%n) in outer) or b==m-1 or b==(n-1-m)%n
    C2={ (mir_bond(b,n) if outer_bond(b) else b) for b in C }
    return C2,S2,m
random.seed(3); tot=bad=0; badkind={}
for trial in range(200000):
    n=random.randint(2,14); c=random.randint(1,n); r=random.randint(1,n-1)
    C=set(random.sample(range(n),c))
    if (n-1) not in C: continue
    # random S that is union of C-blocks, type R: n-1 in S, 0 not in S
    cuts=sorted(C); blocks=[]
    for a,b in zip(cuts,cuts[1:]+[cuts[0]+n]): blocks.append([x%n for x in range(a+1,b+1)])
    lab=[random.random()<0.5 for _ in blocks]; S={x for bl,l in zip(blocks,lab) if l for x in bl}
    if not ((n-1) in S and 0 not in S): continue
    k=[random.randint(0,4) for _ in range(n)]   # ell_t
    tot+=1
    C2,S2,m=Phi(C,S,n)
    ok = (len(C2)==len(C) and len(S2)==len(S) and boundaries(S2,n)<=C2 and (0 in S2) and ((n-1) not in S2))
    C3,S3,m3=Phi(C2,S2,n)
    ok = ok and C3==C and S3==S and m3==m
    gain=sum(k[t] for t in S2)-sum(k[t] for t in S); D=sum(k[t]-k[n-1-t] for t in range(m))
    ok = ok and gain==D and boundaries(S,n)<=C
    if not ok: bad+=1; badkind.setdefault(n,(C,S,C2,S2,m))
print("random R-configs",tot,"violations (validity/involution/gain=D_m)",bad, list(badkind.items())[:2])
