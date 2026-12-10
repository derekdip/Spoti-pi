import numpy as np, random, math
random.seed(1)
def rnd_det1():
    while True:
        a,b,c=[10**random.uniform(-2,1) for _ in range(3)]
        d=(1+b*c)/a; return np.array([[a,b],[c,d]])
viol_gen=0; viol_word=0; n=20000
for t in range(n):
    L,K,w=10**random.uniform(-2,0.7),10**random.uniform(-2,0.7),10**random.uniform(-2,1.5)
    A=np.array([[1+L,0],[1,1/(1+L)]]); B=np.array([[1+K,w],[0,1/(1+K)]])
    AB,BA=A@B,B@A
    for kind in ('gen','word'):
        if kind=='gen': P,Q=rnd_det1(),rnd_det1()
        else:
            P=np.eye(2); Q=np.eye(2)
            for _ in range(random.randint(0,6)): P=P@(A if random.random()<.5 else B)
            for _ in range(random.randint(0,6)): Q=Q@(A if random.random()<.5 else B)
        T=lambda X,Y: np.trace(P@X@Q@Y)
        if T(BA,BA)*T(AB,AB) < T(AB,BA)*T(BA,AB)*(1-1e-12):
            if kind=='gen': viol_gen+=1
            else: viol_word+=1
print("reversed (*) fails: general nonneg det1 P,Q:",viol_gen,"/",n,"; words:",viol_word,"/",n)
