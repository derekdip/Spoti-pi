"""Which coprime (m,n) give a closing Christoffel curve on each surface (N <= 40)."""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'surfaces_scan.py')).read().split('if __name__')[0])
for name in ['punctured torus','thrice-punctured sphere','four-punctured sphere']:
    tris,bound=SURF[name]; starts,run=walker(tris,bound)
    cop=[];
    for N in range(3,41):
        for m in range(1,N):
            n=N-m
            if math.gcd(m,n)!=1: continue
            C=balanced(m,n)
            if any(run(C,st) is not None for st in starts): cop.append((m,n))
    print(name,'coprime (m,n) with closing Christoffel curve, N<=40:',len(cop),cop[:14])
