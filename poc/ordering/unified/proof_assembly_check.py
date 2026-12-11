import sympy as sp, random, itertools
x,y,S=sp.symbols('x y S')
A=sp.Matrix([[x,0],[1,1]]); B=sp.Matrix([[1,S],[0,y]]); L={'A':A,'B':B}
c=(1-x)*(1-y); T=S-c; K=A*B-B*A
det={'A':x,'B':y}
def br(r,v): return sum(v**i for i in range(r))          # [r]_v
def prod(w):
    M=sp.eye(2)
    for ch in w: M=M*L[ch]
    return M
def lin(co,Z):  # co on (z11, zh12, z21, z22)
    return sp.expand(co[0]*Z[0,0]+co[1]*sp.cancel(Z[0,1]/S)+co[2]*Z[1,0]+co[3]*Z[1,1])
def XiE(r,a):
    if a=='A': return [x**(r+1)*br(r,y), S*br(r,y)*br(r+1,x), 0, br(r,y)]
    return [br(r,x), 0, S*br(r,x)*br(r+1,y), y**(r+1)*br(r,x)]
def Xigb(r):
    X1,Y1=br(r+1,x),br(r+1,y)
    return [S*X1*Y1 + x*(br(r,x)+x**r*Y1), S*y*X1*Y1, S*X1*Y1, y*(br(r,y)+y**r*X1)]
def Qg(r,Z):  # Q(B^r Z A^r) for Z = I, A, B via direct (base cases)
    return sp.cancel(sp.expand(-(K*B**r*Z*A**r).trace())/(T*S))
# Xi for balanced pair-sequence delta (list of (u,v)) in context g^r, applied to word-matrix Z
def Xi(r,delta,Z):
    if not delta: return 0
    u,v=delta[0]
    if u==v:   # E then rest: composition
        rest=delta[1:]
        Ur=prod(''.join(p[0] for p in rest)); Vr=prod(''.join(p[1] for p in rest)[::-1])
        return lin(XiE(r,u),Ur*Z*Vr)+det[u]*Xi(r,rest,Z)
    # g ... matching b
    h=0
    for idx,(a,b) in enumerate(delta):
        h+= 1 if (a,b)==('B','A') else (-1 if (a,b)==('A','B') else 0)
        if h==0: break
    inner=delta[1:idx]; rest=delta[idx+1:]
    Ur=prod(''.join(p[0] for p in rest)); Vr=prod(''.join(p[1] for p in rest)[::-1])
    Zr=Ur*Z*Vr
    Ui=sp.Mul(*[det[p[0]] for p in inner]) if inner else 1
    first= Xi(r+1,inner,A*Zr*B) + Ui*lin(Xigb(r),Zr)       # Xi_{r, g inner b}(Zr)
    dfirst=x*y*Ui
    return first + dfirst*Xi(r,rest,Z)
def Qassembled(pairs,mid):
    # ballot pairs -> delta0 g delta1 g ... ; returns Q(U mid V^rev)
    # split by unmatched g's
    blocks=[[]]; h=0; stack=[]
    seq=pairs
    # find unmatched g positions: scan, matched via stack
    matched=set()
    for i,(a,b) in enumerate(seq):
        if (a,b)==('B','A'): stack.append(i)
        elif (a,b)==('A','B'): j=stack.pop(); matched|={i,j}
    unm=set(stack)
    parts=[[]]
    for i,p in enumerate(seq):
        if i in unm: parts.append([])
        else: parts[-1].append(p)
    k=len(parts)-1; total=0; coef=1
    Zm=L[mid] if mid else sp.eye(2)
    for r,part in enumerate(parts):
        # inner word after this part
        inner=''
        Uin=''.join(''.join(p[0] for p in pp) for pp in parts[r+1:])
        # build inner matrix: for r<k, X = B * (rest) * A
        def build(rr):
            if rr>k: return Zm
            Ui=prod(''.join(p[0] for p in parts[rr])); Vi=prod(''.join(p[1] for p in parts[rr])[::-1])
            return Ui*(B*build(rr+1)*A if rr<k else Zm)*Vi
        X=(B*build(r+1)*A) if r<k else Zm
        total+=coef*Xi(r,part,X)
        coef*=sp.Mul(*[det[p[0]] for p in part]) if part else 1
    total+=coef*Qg(k,Zm)
    return sp.expand(total)
random.seed(5); bad=0; tested=0
while tested<60:
    s=random.randint(1,6); mid=random.choice(['','A','B'])
    pairs=[]; h=0
    for _ in range(s):
        opts=[('A','A'),('B','B'),('B','A')]+([('A','B')] if h>0 else [])
        p=random.choice(opts); pairs.append(p); h+= {('B','A'):1,('A','B'):-1}.get(p,0)
    U=''.join(p[0] for p in pairs); V=''.join(p[1] for p in pairs)
    M=prod(U)*(L[mid] if mid else sp.eye(2))*prod(V[::-1])
    direct=sp.expand(sp.cancel(sp.expand(-(K*M).trace())/(T*S)))
    asm=Qassembled(pairs,mid)
    tested+=1
    if sp.expand(direct-asm)!=0: bad+=1; print('MISMATCH',U,mid,V)
print('tested',tested,'mismatch',bad)
for k in range(0,5):
    print(k,[sp.factor(Qg(k,Z)) for Z in (sp.eye(2),A,B)])
