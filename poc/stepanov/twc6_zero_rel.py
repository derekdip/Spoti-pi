import sympy as sp
from collections import Counter
from twc6_mirror_search import series
cnt = Counter(); examples = {}
names = ['sl', 'inv_sl', 'sl2', 'wp']
for p in sp.primerange(13, 1300):
    p = int(p)
    if p % 8 != 5: continue
    S = series(p)
    Z = {n: [d for d, v in s.items() if v == 0 and d >= 1 and d % 2 == (0 if n in ('sl2', 'wp') else 1)
             and not (n in ('sl2', 'wp') and d % 4 == 0) and not (n == 'sl' and d % 4 == 3) and not (n == 'inv_sl' and d % 4 == 1)]
         for n, s in S.items()}
    for i, f in enumerate(names):
        for g in names[i:]:
            for d in Z[f]:
                for e in Z[g]:
                    if f == g and e <= d: continue
                    for kind, val in (('sum', d + e), ('diff', e - d)):
                        r = val % (p - 1)
                        for base, lab in ((0, '0'), ((p - 1) // 2, 'h'), ((p - 1) // 4, 'q'), (3 * (p - 1) // 4, '3q')):
                            delta = (r - base) % (p - 1)
                            if delta > (p - 1) // 2: delta -= p - 1
                            if abs(delta) <= 8:
                                key = (f, g, kind, lab, delta); cnt[key] += 1; examples.setdefault(key, []).append((p, d, e))
for key, n in cnt.most_common(15):
    print(n, key, examples[key][:4])
