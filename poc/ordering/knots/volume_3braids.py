"""Small-size scan: the balanced alternating 3-braid has the largest volume for m+n<=14. NOTE: this is FALSE in general; see volume_moves.py counter (first failures at m+n=26, coprime at 30).
Needs SnapPy (pip install snappy). Usage: python3 -I volume_3braids.py NMAX NMIN   e.g. 12 4.
Result recorded in docs/knots-jones-3braids.md: C is the maximum in all 3,114 comparisons for 4<=N<=14 (gcd=1 and gcd>1); strictness was checked for N=13,14 (2,403/2,403)."""
import snappy, itertools, math, collections, sys, warnings; warnings.filterwarnings('ignore')
def canon(w): return min(w[i:]+w[:i] for i in range(len(w)))
def christoffel(m,n): return canon(''.join('A' if math.floor(k*m/(m+n))>math.floor((k-1)*m/(m+n)) else 'B' for k in range(1,m+n+1)))
def balanced(m,n): g=math.gcd(m,n); return canon(christoffel(m//g,n//g)*g)
def necklaces(m,n):
    out=set()
    for pos in itertools.combinations(range(m+n),m):
        w=['B']*(m+n)
        for p in pos: w[p]='A'
        out.add(canon(''.join(w)))
    return out
def vol(w):
    b=[-2 if c=='A' else 1 for c in w]
    try: return float(snappy.Link(braid_closure=b).exterior().volume())
    except Exception as e: return float('nan')
S=collections.Counter(); bad=[]
for N in range(int(sys.argv[2]),int(sys.argv[1])+1):
  for m in range(2,N-1):
    n=N-m; C=balanced(m,n); vC=vol(C); g=math.gcd(m,n)
    for w in necklaces(m,n):
        if w==C: continue
        v=vol(w); ok = v<=vC+1e-8; S[("strict",v<vC-1e-8)]+=1
        S[('coprime' if g==1 else 'gcd>1', ok)]+=1
        if not ok and len(bad)<10: bad.append(((m,n),C,round(vC,4),w,round(v,4)))
  print(N, dict(S), flush=True)
for b in bad: print(b)
