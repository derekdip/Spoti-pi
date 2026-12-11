exec(open(__file__.replace('swap_identity_random','swap_identity_check')).read().split("nmax,mmax=")[0])
import random
random.seed(7)
def word(k): return ''.join('A'*ki+'B' for ki in k)
def canon(s):
    r=s[::-1]; N=len(s)
    return min(min(s[i:]+s[:i] for i in range(N)),min(r[i:]+r[:i] for i in range(N)))
cnt=Counter(); tries=0
# zero-case characterization on small exhaustive
for n in range(2,7):
  for m in range(1,9):
    for k in itertools.product(range(m+1),repeat=n):
        if sum(k)!=m or k[0]==0: continue
        D=[sum(k[(-t)%n]-k[(1+t)%n] for t in range(ss)) for ss in range(1,n)]
        if min(D)<1: continue
        kp=list(k); kp[0]-=1; kp[1%n]+=1
        z=(tr(kp)==tr(k)); e=(canon(word(kp))==canon(word(k)))
        cnt[(z,e)]+=1
print('zero vs equivalent',cnt)
cnt=Counter()
while tries<300:
    n=random.randint(6,11); m=random.randint(n,14)
    cuts=sorted(random.sample(range(m+n-1),n-1)); k=[b-a-1 for a,b in zip([-1]+cuts,cuts+[m+n-1])]
    if k[0]==0: continue
    D=[sum(k[(-t)%n]-k[(1+t)%n] for t in range(ss)) for ss in range(1,n)]
    if min(D)<1: continue
    tries+=1
    kp=list(k); kp[0]-=1; kp[1%n]+=1
    d=tr(kp)-tr(k)
    if d==0: cnt['zero']+=1; continue
    q,r=divmod(d,den)
    ok=(r==0) and all(c>=0 for c in R.to_sympy(q).as_poly(S,x,y).coeffs())
    cnt[ok]+=1
print('random large',cnt)
