import sympy as sp, itertools
exec(open(__file__.replace('swap_Q_three_A','swap_Q_two_A')).read().split('# m=2')[0])
def word(g): return ''.join('A'+'B'*k for k in g)
seen=set()
for n in range(2,7):
  for g in itertools.product(range(n+1),repeat=3):
    if sum(g)!=n: continue
    # move one B from gap i to gap j (adjacent gaps: i -> i+1 cyclically means swap 'B A' -> 'A B' at boundary)
    for i in range(3):
        j=(i+1)%3
        if g[i]>=1:
            # word with gap i ending in B, then A starting gap j: ...B A B^{g_j}... ; swap BA->AB moves last B of gap i into gap j
            h=list(g); h[i]-=1; h[j]+=1
            if g[i]-1>=g[j]+1-0 and g[i]>g[j]+1:   # moving towards balance between these two gaps
                key=(tuple(g),tuple(h))
                q=sp.factor(sp.expand(sp.cancel((tr(word(h))-tr(word(g)))/(S*T))))
                print(g,'->',h, ' Q(1,1,1)=',q.subs({S:1,x:1,y:1}),'  Q=',q)
