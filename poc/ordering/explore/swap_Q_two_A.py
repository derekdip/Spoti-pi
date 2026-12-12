import sympy as sp
x,y,S=sp.symbols('x y S')
A=sp.Matrix([[x,0],[1,1]]); B=sp.Matrix([[1,S],[0,y]])
c=(1-x)*(1-y); T=S-c
def tr(w):
    M=sp.eye(2)
    for ch in w: M=M*(A if ch=='A' else B)
    return sp.expand(M.trace())
def Q(w1,w2):  # w2 more balanced
    return sp.factor(sp.cancel((tr(w2)-tr(w1))/(S*T)))
# m=2: A B^k A B^(n-k)
for n in range(2,8):
    out=[]
    for k in range(0,n//2):
        q=sp.expand(Q('A'+'B'*k+'A'+'B'*(n-k),'A'+'B'*(k+1)+'A'+'B'*(n-k-1)))
        out.append((k,q.subs({S:1,x:1,y:1}),sp.factor(q)))
    print('n=',n); [print('   ',o) for o in out]
