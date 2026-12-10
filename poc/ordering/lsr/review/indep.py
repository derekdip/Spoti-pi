import mpmath as mp, random
from math import gcd
mp.mp.dps=60
def christ(m,N): return ''.join('A' if ((t+1)*m)//N-(t*m)//N==1 else 'B' for t in range(N))
def prod(w,A,B):
    M=mp.eye(2)
    for c in w: M=M*(A if c=='A' else B)
    return M
tr=lambda M:M[0,0]+M[1,1]
rho=lambda z:(z+mp.sqrt(z*z-4))/2
def Lf(m,N,A,B):
    if m==0: return mp.log(rho(tr(B)))
    if m==N: return mp.log(rho(tr(A)))
    return mp.log(rho(tr(prod(christ(m,N),A,B))))/N
# example pair
A=mp.matrix([[2,0],[0,mp.mpf(1)/2]]); B=mp.matrix([[1,1],[1,2]])
# golden t*: chords between consecutive Fibonacci convergents
F=[1,1]
while len(F)<25: F.append(F[-1]+F[-2])
for k in range(8,20,2):
    a,b=F[k-2],F[k]; c,d=F[k-1],F[k+1]
    s=(Lf(c,d,A,B)-Lf(a,b,A,B))/(mp.mpf(c)/d-mp.mpf(a)/b)
    print(k,b,d,mp.nstr(s,25),mp.nstr(mp.e**s,25))
# t=1: chords around 3/5
L35=Lf(3,5,A,B)
for N in (50,200):
    for m in [(3*N)//5-1,(3*N)//5+1]:
        if gcd(m,N)==1: print('chord 3/5 vs',m,N, mp.nstr((Lf(m,N,A,B)-L35)/(mp.mpf(m)/N-mp.mpf(3)/5),15))
