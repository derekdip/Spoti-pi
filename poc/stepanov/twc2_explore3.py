"""Exploration (post-hoc): p-parts of class groups of subfields of ray class fields of K = Q(i) at a split p."""
import sys, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9, silent=True)
p, maxd = int(sys.argv[1]), int(sys.argv[2])
pari(f"K = bnfinit(y^2+1, 1); P = idealprimedec(K, {p})[1]")
for tag, mod in (("ray mod P", "P"), ("ray mod (1+i)^3 P = K(E[P])", "idealmul(K, idealpow(K, idealprimedec(K,2)[1], 3), P)")):
    pari(f"R = bnrinit(K, {mod}, 1)"); n = int(pari("R.cyc")[0]); print(tag, "cyclic of order", n, flush=True)
    for d in [d for d in range(2, n + 1) if n % d == 0 and d <= maxd]:
        t = time.time()
        pol = pari(f"polredbest(bnrclassfield(R, matdiagonal([{d}]), 2))")
        cl = [int(c) for c in pari(f"bnfinit({pol}, 1).cyc")]
        print(f"  relative degree {d} (abs {2*d}): class group {cl[:6]}{'...' if len(cl) > 6 else ''}; {p}-part {[c for c in cl if c % p == 0]} ({time.time()-t:.0f}s)", flush=True)
