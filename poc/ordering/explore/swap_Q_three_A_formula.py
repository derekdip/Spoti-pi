"""Check: for three A's, moving one B from a gap of length a to the next gap (length b, a > b+1),
third gap k, the swap quotient is Q = y^b [a-b-1]_y * tr(A B^k)   (normal form, unscaled)."""
import sympy as sp, itertools
exec(open(__file__.replace('swap_Q_three_A_formula', 'swap_Q_two_A')).read().split('# m=2')[0])
br = lambda r: sum(y**i for i in range(r))
word = lambda g: ''.join('A' + 'B'*k for k in g)
tot = bad = 0
for n in range(2, 10):
    for g in itertools.product(range(n+1), repeat=3):
        if sum(g) != n: continue
        for i in range(3):
            j, l = (i+1) % 3, (i+2) % 3; a, b, k = g[i], g[j], g[l]
            if a > b+1:
                h = list(g); h[i] -= 1; h[j] += 1
                q = sp.cancel((tr(word(h)) - tr(word(g)))/(S*T))
                tot += 1; bad += sp.expand(q - y**b*br(a-b-1)*tr('A' + 'B'*k)) != 0
print('three-A swaps tested', tot, 'formula mismatches', bad)
