"""TWC-14 P3: points of infinite order on E^mu: y^2 = x^3 - mu^2 x over K = Q(i), mu in {lam, i*lam}.
2-cover search: x = d1 a^2/e^2, x - mu = d2 (.)^2/e^2, x + mu = d1 d2 (.)^2/e^2, d's in <i, 1+i, lam> mod squares."""
import sys, json, itertools
import numpy as np, sympy as sp
from twc7_lfun import primary
from twc8_confirm import canon
def gmul(x, y): return (x[0]*y[0] - x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def primary_primes(qmax, p):
    out = []
    for q in sp.primerange(5, qmax):
        if q % 4 != 1 or q == p: continue
        a, b = primary(int(q)); out.append((int(q), (a, b)))
    return out
def choose_mu(p):
    """mu in {lam, i lam} whose quadratic symbol (mu/alpha) equals chi_6(alpha) on small primary alpha."""
    a, b = primary(p); lam = (a, b); r = (-a * pow(b, -1, p)) % p
    score = {}
    for name, mu in (("lam", lam), ("ilam", gmul((0, 1), lam))):
        ok = 0; n = 0
        for q, al in primary_primes(300, p):
            chi6 = pow((al[0] + al[1] * r) % p, (p - 1) // 2, p)          # (alpha/lam)_2 as +-1 mod p
            chi6 = 1 if chi6 == 1 else -1
            ra = (-al[0] * pow(al[1], -1, q)) % q                           # i mod alpha
            sym = pow((mu[0] + mu[1] * ra) % q, (q - 1) // 2, q); sym = 1 if sym == 1 else -1
            ok += chi6 == sym; n += 1
        score[name] = ok / n
    return score
def is_sq(Xr, Xi):
    """vectorised: is Xr + i Xi a square in Z[i]? (exact)"""
    z = np.sqrt(Xr.astype(np.complex128) + 1j * Xi)
    wr, wi = np.rint(z.real).astype(np.int64), np.rint(z.imag).astype(np.int64)
    return (wr * wr - wi * wi == Xr) & (2 * wr * wi == Xi)
def divide(Xr, Xi, d):
    """X/d if exact, else mask False."""
    n = d[0] ** 2 + d[1] ** 2; yr = Xr * d[0] + Xi * d[1]; yi = Xi * d[0] - Xr * d[1]
    ok = (yr % n == 0) & (yi % n == 0)
    return yr // n, yi // n, ok
def search(p, mu, H):
    a0, b0 = primary(p); lam = (a0, b0)
    gens = [(0, 1), (1, 1), lam]; D = []
    for bits in itertools.product((0, 1), repeat=3):
        d = (1, 0)
        for g, bt in zip(gens, bits):
            if bt: d = gmul(d, g)
        D.append(d)
    rng = range(-H, H + 1)
    A = np.array([(x, y) for x in rng for y in rng if (x > 0 or (x == 0 and y > 0))], dtype=np.int64)
    Ee = np.array([(x, y) for x in range(1, H + 1) for y in range(0, H + 1)], dtype=np.int64)
    a2 = np.stack([A[:, 0]**2 - A[:, 1]**2, 2*A[:, 0]*A[:, 1]], 1)
    e2 = np.stack([Ee[:, 0]**2 - Ee[:, 1]**2, 2*Ee[:, 0]*Ee[:, 1]], 1)
    me2 = np.stack([mu[0]*e2[:, 0] - mu[1]*e2[:, 1], mu[0]*e2[:, 1] + mu[1]*e2[:, 0]], 1)
    for d1 in D:
        da = np.stack([d1[0]*a2[:, 0] - d1[1]*a2[:, 1], d1[0]*a2[:, 1] + d1[1]*a2[:, 0]], 1)
        Xr = da[:, None, 0] - me2[None, :, 0]; Xi = da[:, None, 1] - me2[None, :, 1]
        Yr = da[:, None, 0] + me2[None, :, 0]; Yi = da[:, None, 1] + me2[None, :, 1]
        for d2 in D:
            qr, qi, ok = divide(Xr, Xi, d2); m = ok & is_sq(qr, qi) & ((Xr != 0) | (Xi != 0))
            if not m.any(): continue
            d12 = gmul(d1, d2); ia, ie = np.nonzero(m)
            sr, si, ok2 = divide(Yr[ia, ie], Yi[ia, ie], d12)
            good = ok2 & is_sq(sr, si) & ((Yr[ia, ie] != 0) | (Yi[ia, ie] != 0))
            for k in np.nonzero(good)[0]:
                return dict(d1=d1, a=tuple(map(int, A[ia[k]])), e=tuple(map(int, Ee[ie[k]])))
    return None
def verify(mu, sol):
    import cypari2; pari = cypari2.Pari()
    K = pari.nfinit("y^2+1"); m = f"({mu[0]}+{mu[1]}*y)"
    E = pari.ellinit(f"[0,0,0,-{m}^2,0]", K)
    d1 = f"({sol['d1'][0]}+{sol['d1'][1]}*y)"; a = f"({sol['a'][0]}+{sol['a'][1]}*y)"; e = f"({sol['e'][0]}+{sol['e'][1]}*y)"
    x = pari(f"Mod({d1}*{a}^2/{e}^2, y^2+1)"); rhs = x**3 - pari(f"Mod({m}^2,y^2+1)") * x
    # find y via nfroots of t^2 - rhs
    roots = pari.nfroots(K, pari(f"x^2 - ({rhs.lift()})"))
    if len(roots) == 0: return "not-on-curve"
    P = [x.lift(), roots[0]]
    if not pari.ellisoncurve(E, P): return "not-on-curve"
    return "torsion" if pari.ellorder(E, P) != 0 else "infinite"
if __name__ == "__main__":
    lo, hi, H = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); res = {}
    for p in sp.primerange(lo, hi):
        p = int(p)
        if p % 12 != 1: continue
        a, b = primary(p); sc = choose_mu(p); row = {"score": sc}
        for name, mu in (("lam", (a, b)), ("ilam", gmul((0, 1), (a, b)))):
            sol = search(p, mu, H)
            row[name] = None if sol is None else dict(sol, status=verify(mu, sol))
        res[p] = row; print(p, sc, {k: (v and v["status"]) for k, v in row.items() if k != "score"}, flush=True)
    json.dump(res, open(f"twc14_rank_{lo}_{hi}_H{H}.json", "w"))
