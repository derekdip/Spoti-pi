"""Step 1 (exploratory, not preregistered): best-first hierarchical interpolation with a surplus certificate.

Interpolant on [0,1]: piecewise linear through the chosen nodes. A candidate is the split point m of a leaf J = [a, b];
its surplus s = f(m) - chord_J(m). Best-first adds the candidate with the largest score s * |J| (the L1 area it removes,
to first order). Certificate: on a leaf where f is convex or concave, e = chord - f has one sign, is concave in |.|,
vanishes at a and b, so |e(m)| >= min(lam, 1 - lam) * max_J |e| with lam = (m - a)/|J|. Hence
    max error <= max over leaves of |s_J| / min(lam_J, 1 - lam_J)          (rigorous on convex or concave leaves).
Measured: true max error on a dense set, the certificate, their ratio, and whether the certificate is ever violated."""
import math, sys
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp
mp.mp.dps = 30

# ---- the stable-norm slice f(t) = F(t, 1) = F(p, q)/q at t = p/q, exact via traces
def slice_fn(X, Y):
    Z = (X*Y + mp.sqrt(X**2*Y**2 - 4*(X**2 + Y**2))) / 2
    cache = {}
    def jump(T, S0, Sm1, k):
        """(S_k, S_{k-1}) for S_{j+1} = T S_j - S_{j-1}, by 2x2 matrix power."""
        a, b, c, d = mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)      # result
        x, y, z, w = T, mp.mpf(-1), mp.mpf(1), mp.mpf(0)              # step matrix
        while k:
            if k & 1: a, b, c, d = a*x + b*z, a*y + b*w, c*x + d*z, c*y + d*w
            x, y, z, w = x*x + y*z, x*y + y*w, z*x + w*z, z*y + w*w; k >>= 1
        return a*S0 + b*Sm1, c*S0 + d*Sm1
    def trace(p, q):
        """Trace of the class (p, q), 0 <= p/q <= 1: Stern-Brocot descent with whole runs of equal moves jumped."""
        if (p, q) in cache: return cache[(p, q)]
        u, v, Tu, Tv, To = (0, 1), (1, 1), mp.mpf(Y), Z, mp.mpf(X)
        if (p, q) == u: return Tu
        if (p, q) == v: return Tv
        while True:
            A = p*u[1] - u[0]*q; B = v[0]*q - p*v[1]                   # both > 0 while u < p/q < v
            if A == B: Tw = Tu*Tv - To; cache[(p, q)] = Tw; return Tw    # p/q is the mediant
            if A < B:                                                    # k moves left: v -> k u + v
                k = (B - 1) // A
                if (k + 1) * A == B:                                     # lands with p/q = (k+1)u + v as the next mediant
                    Sk, Skm1 = jump(Tu, Tv, To, k + 1); cache[(p, q)] = Sk; return Sk
                Sk, Skm1 = jump(Tu, Tv, To, k)
                v, Tv, To = (k*u[0] + v[0], k*u[1] + v[1]), Sk, Skm1
            else:                                                        # k moves right: u -> u + k v
                k = (A - 1) // B
                if (k + 1) * B == A:
                    Rk, Rkm1 = jump(Tv, Tu, To, k + 1); cache[(p, q)] = Rk; return Rk
                Rk, Rkm1 = jump(Tv, Tu, To, k)
                u, Tu, To = (u[0] + k*v[0], u[1] + k*v[1]), Rk, Rkm1
    def f(t):
        t = Fr(t); p, q = t.numerator, t.denominator
        return float(mp.acosh(trace(p, q) / 2) / q)
    return f

def gelu(x): return 0.5 * x * (1 + math.erf(x / math.sqrt(2)))
FUNCS = {
    "stable norm, modular torus": (slice_fn(3, 3), "convex"),
    "stable norm, systole trace 2.05": (slice_fn(mp.mpf("2.05"), mp.mpf("9.5")), "convex"),
    "softplus on [-6, 6]": (lambda t: math.log1p(math.exp(12*float(t) - 6)), "convex"),
    "GELU on [-4, 4]": (lambda t: gelu(8*float(t) - 4), "one inflection pair (convex on [-1.4, 1.4]... not globally)"),
    "sqrt(t)": (lambda t: math.sqrt(float(t)), "concave, singular at 0"),
    "|t - 1/3|": (lambda t: abs(float(t) - 1/3), "convex, one kink"),
    "sin(2 pi t)": (lambda t: math.sin(2*math.pi*float(t)), "not convex"),
}

def split_point(a, b, mode):
    if mode == "dyadic": return (a + b) / 2
    return Fr(a.numerator + b.numerator, a.denominator + b.denominator)

def run(f, mode, N, eval_pts, fe):
    nodes = {Fr(0): f(Fr(0)), Fr(1): f(Fr(1))}
    def cand(a, b):
        m = split_point(a, b, mode); fm = f(m)
        lam = float((m - a) / (b - a)); s = fm - (nodes[a] + (nodes[b] - nodes[a]) * lam)
        return dict(a=a, b=b, m=m, fm=fm, s=s, lam=lam, score=abs(s) * float(b - a))
    leaves = [cand(Fr(0), Fr(1))]
    hist = []
    xs = np.array([float(x) for x in eval_pts])
    for n in range(N + 1):
        if n in (4, 8, 16, 32, 64, 128, 256, 512) or n == N:
            ks = sorted(nodes); kx = np.array([float(k) for k in ks]); ky = np.array([nodes[k] for k in ks])
            err = np.max(np.abs(np.interp(xs, kx, ky) - fe))
            cert = max(abs(c["s"]) / min(c["lam"], 1 - c["lam"]) for c in leaves)
            hist.append((n, err, cert))
        if n == N: break
        i = max(range(len(leaves)), key=lambda j: leaves[j]["score"]); c = leaves.pop(i)
        nodes[c["m"]] = c["fm"]
        leaves += [cand(c["a"], c["m"]), cand(c["m"], c["b"])]
    return hist

if __name__ == "__main__":
    # dense evaluation set: all fractions with denominator <= 120 plus k/2048 (exact rationals, so the stable norm is exact)
    pts = sorted({Fr(p, q) for q in range(1, 121) for p in range(0, q + 1)} | {Fr(k, 512) for k in range(513)})
    for name, (f, kind) in FUNCS.items():
        fe = np.array([f(x) for x in pts])
        print(f"\n{name}  [{kind}]")
        for mode in ("dyadic", "farey"):
            h = run(f, mode, 256, pts, fe)
            row = "  ".join(f"N={n}: err {e:.1e} cert/err {c/e:5.2f}{'  VIOLATED' if c < e*(1-1e-9) and e > 1e-14 else ''}" for n, e, c in h if n in (8, 32, 128, 256))
            print(f"  {mode:6s} {row}")
        sys.stdout.flush()
