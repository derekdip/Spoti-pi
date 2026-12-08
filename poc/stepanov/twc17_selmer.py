"""TWC-17: (1+i)-Selmer rank of the quartic twists E_D: y^2 = x^3 - D x over K = Q(i) (classes {3}, {9}).
On E_D the endomorphism 1+i has kernel {O, T=(0,0)} and E_{-4D} = E_D (since -4 = (1+i)^4), so the
2-isogeny descent x -> x mod squares computes Sel^{(1+i)}(E_D/K) inside K(S,2) = <i, 1+i, odd primes of S>.
E(K)/(1+i)E(K) = (Z/2)^{r} + (torsion part, dim 1)  =>  s := dim Sel^{(1+i)} - 1 = r_{Z[i]} + dim Sha[1+i].
Expected local image sizes: 4 at (1+i) (|E[1+i]|/|1+i|_v), 2 at each odd bad prime."""
import sys, json, random, itertools
import sympy as sp
from twc7_lfun import primary
from twc16_selmer import gm, gpow, gsub, gdivexact, val, PI, cls2, cls_l
def local_image(clsf, pr, D, samples=8000, rng=None):
    img = {clsf(gm((-1, 0), D))}                     # T=(0,0) maps to b = -D
    if pr == PI:                                      # deviation (post-run fix): also sample near 2-adic sqrt(D)
        P12 = gpow(PI, 12)
        roots = [(a, b) for a in range(64) for b in range(64) if gdivexact(gsub(gm((a, b), (a, b)), D), P12) is not None]
        for _ in range(4000 if roots else 0):
            t = rng.choice(roots); w = (rng.randint(-40, 40), rng.randint(-40, 40))
            A = (t[0] + 0, t[1] + 0); A = (A[0] + gm(gpow(PI, rng.randint(4, 12)), w)[0], A[1] + gm(gpow(PI, rng.randint(4, 12)), w)[1])
            if A == (0, 0): continue
            f = gsub(gpow(A, 3), gm(D, A))
            if f != (0, 0) and clsf(f) == clsf((1, 0)): img.add(clsf(A))
    for _ in range(samples):
        u = (rng.randint(-80, 80), rng.randint(-80, 80))
        if u == (0, 0) or val(u, pr)[0] > 0: continue
        k = rng.randint(-6, 10); m = max(0, (-k + 1) // 2)
        A = gm(gpow(pr, k + 2 * m), u)                # X = A / pr^{2m}
        f = gsub(gpow(A, 3), gm(gm(D, A), gpow(pr, 4 * m)))
        if f == (0, 0): continue
        if clsf(f) != clsf((1, 0)): continue           # need X^3 - D X to be a local square
        img.add(clsf(A))
    return img
def selmer(D, odd, seed=1):
    """D Gaussian int; odd = list of (pi, p) odd primes dividing D."""
    rng = random.Random(seed + 7 * D[0] + 13 * D[1])
    I2 = local_image(cls2, PI, D, rng=rng); locs = [(cls2, I2, 4)]
    for pi, p in odd:
        r = (-pi[0] * pow(pi[1], -1, p)) % p
        f = (lambda pi, r, p: (lambda x: cls_l(x, pi, r, p)))(pi, r, p)
        locs.append((f, local_image(f, pi, D, rng=rng), 2))
    gens = [(0, 1), PI] + [pi for pi, _ in odd]; G = []
    for e in itertools.product((0, 1), repeat=len(gens)):
        d = (1, 0)
        for g, ee in zip(gens, e):
            if ee: d = gm(d, g)
        G.append(d)
    sel = [d for d in G if all(f(d) in I for f, I, _ in locs)]
    n = len(sel); dim = n.bit_length() - 1
    valid = all(len(I) == sz for _, I, sz in locs) and n & (n - 1) == 0
    return dict(sizes=[len(I) for _, I, _ in locs], sel=n, s=dim - 1, valid=valid)
if __name__ == "__main__":
    from twc14_quartic import find_D
    lo, hi = int(sys.argv[1]), int(sys.argv[2]); out = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1: continue
        Ds = find_D(p); lam = primary(p); row = {}
        for j in (3, 9):
            assert len(Ds[j]) == 1, (p, j, Ds[j])
            D = Ds[j][0]; row[j] = dict(D=D, **selmer(D, [(lam, p)]))
        out[p] = row
        if not all(v["valid"] for v in row.values()): print("INVALID", p, row, flush=True)
    json.dump(out, open(f"twc17_selmer_{lo}_{hi}.json", "w")); print("done", len(out))
