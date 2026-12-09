"""Post-hoc: (1) gcd(u_m,u_{m+1}) at h0=0 dips; (2) how much of the finite CF of u_{m+1}/u_m agrees with CF(theta)
(model: agreement up to q ~ n^{3/4}, since |u_{m+1}/u_m - theta| ~ n^{-3/2}); (3) tail partial quotients vs Gauss-Kuzmin."""
import math, mpmath as mp, collections
from fractions import Fraction
mp.mp.dps = 400
th = max(mp.polyroots([1, 0, -1, -1], maxsteps=800, extraprec=2500), key=abs).real
def cfq(x, K):
    a = []; 
    for _ in range(K): t = int(mp.floor(x)); a.append(t); x = 1 / (x - t)
    return a
TH = cfq(th, 400)
def cf_rat(p, q):
    a = []
    while q: a.append(p // q); p, q = q, p % q
    return a
u = [0, 0, 1]
while u[-1] < 10 ** 80: u.append(u[-2] + u[-3])
fr = []; tails = []; g = 0; tot = 0
for m in range(40, len(u) - 2):
    n, a = u[m], u[m + 1]; c = cf_rat(a, n); k = 0
    while k < len(c) and c[k] == TH[k]: k += 1
    q0, q1 = 1, 0
    for t in c[:k]: q0, q1 = t * q0 + q1, q0
    fr.append(math.log(max(q0, 2)) / math.log(n)); tails += c[k + 1:]
    tot += 1; g += math.gcd(n, a) > 1
print("agreement depth: log q_agree / log n  mean %.3f  (model 0.75); min %.3f max %.3f" % (sum(fr) / len(fr), min(fr), max(fr)))
print("fraction of m with gcd(u_m,u_{m+1})>1: %.3f (%d/%d)" % (g / tot, g, tot))
C = collections.Counter(tails); N = len(tails)
print("tail partial quotients vs Gauss-Kuzmin P(a=k)=log2(1+1/(k(k+2))):")
for k in (1, 2, 3, 4, 10):
    print("  a=%d: observed %.3f  GK %.3f" % (k, C[k] / N, math.log2(1 + 1 / (k * (k + 2)))))
print("  a>=100: observed %.4f  GK %.4f" % (sum(v for kk, v in C.items() if kk >= 100) / N, math.log2(1 + 1 / 100)))
