"""Applications Stage 0 #6 (docs/app-stage0-drugs-prereg.md): commutator sign vs drug-schedule ordering."""
import numpy as np, math
from scipy.linalg import expm
rng = np.random.default_rng(11)
U = lambda a, b: rng.uniform(a, b); LU = lambda a, b: math.exp(rng.uniform(math.log(a), math.log(b)))
def model(kind):
    tau = U(3, 14); r = U(.01, .1); k = U(.05, .5); eps = U(0, .2)
    if kind in ("M1a", "M1b"):
        m = LU(1e-3, 1e-1); mxy, myx = (m, m) if kind == "M1a" else (m, m / LU(1, 100))
        if kind == "M1b" and rng.random() < .5: mxy, myx = myx, mxy
        MA = np.array([[r - k - mxy, myx], [mxy, r - eps * k - myx]])     # state (X, Y); A kills X
        MB = np.array([[r - eps * k - mxy, myx], [mxy, r - k - myx]])     # B kills Y
        x0 = np.array([1., 1.])
    else:
        c = U(0, .05); m1 = LU(1e-4, 1e-2); m2 = 0. if kind == "M3" else LU(1e-4, 1e-1)
        MA = np.array([[r - k - m1, m2], [m1, r - eps * k - m2]])           # state (S, R); A = drug
        MB = np.array([[r - m1, m2], [m1, r - c - m2]])                     # B = holiday
        x0 = np.array([1., 1e-3])
    return expm(tau * MA), expm(tau * MB), tau, x0
def christ(a, b): n = a + b; return [((k + 1) * b) // n - (k * b) // n for k in range(n)]
def prod(A, B, w):
    M = np.eye(2)
    for c in w: M = M @ (B if c else A)
    return M
def ntrace(M, n, dA, dB, a, b): return np.trace(M) / math.sqrt(dA ** a * dB ** b)
def run(kind, ndraw=300, nmax=12):
    agree = tot = ties = tiebad = 0; signs = [0, 0, 0]; ratios = []; rates = []
    for _ in range(ndraw):
        A, B, tau, x0 = model(kind); dA, dB = np.linalg.det(A), np.linalg.det(B)
        An, Bn = A / math.sqrt(dA), B / math.sqrt(dB)
        D = np.linalg.det(An @ Bn - Bn @ An)
        mu = np.trace(An)**2 + np.trace(Bn)**2 + np.trace(An @ Bn)**2 - np.trace(An) * np.trace(Bn) * np.trace(An @ Bn)
        s = 0 if abs(mu - 4) <= 1e-9 * 4 else (1 if D > 0 else -1); signs[s + 1] += 1
        # brute force all arrangements, a+b <= nmax
        lvl = np.array([np.eye(2)]); cnt = np.array([0])
        for n in range(1, nmax + 1):
            lvl = np.concatenate([lvl @ An, lvl @ Bn]); cnt = np.concatenate([cnt, cnt + 1])
            if n < 2: continue
            tr = lvl[:, 0, 0] + lvl[:, 1, 1]
            for b in range(1, n):
                t = tr[cnt == b]; tc = np.trace(prod(An, Bn, christ(n - b, b))); tol = 1e-9 * abs(tc)
                if s == 0:
                    ties += 1; tiebad += (t.max() - t.min()) > tol
                else:
                    tot += 1; agree += (tc <= t.min() + tol) if s > 0 else (tc >= t.max() - tol)
        # effect sizes at a representative composition a=4, b=4 and (6,2)
        for a, b in ((4, 4), (6, 2)):
            wc, wb = christ(a, b), [0] * a + [1] * b
            Pc, Pb = prod(A, B, wc), prod(A, B, wb)
            bc = (np.linalg.matrix_power(Pc, 20) @ x0).sum(); bb = (np.linalg.matrix_power(Pb, 20) @ x0).sum()
            ratios.append((a, b, s, bb / bc))
            rc = math.log(max(abs(np.linalg.eigvals(Pc)))) / ((a + b) * tau); rb = math.log(max(abs(np.linalg.eigvals(Pb)))) / ((a + b) * tau)
            rates.append((a, b, s, rb - rc))
    return agree, tot, ties, tiebad, signs, ratios, rates
for kind in ("M1a", "M1b", "M2", "M3"):
    agree, tot, ties, tiebad, signs, ratios, rates = run(kind)
    print(f"{kind}: sign(det comm) -,0,+ = {signs}  D1 agree {agree}/{tot} = {agree / max(tot, 1):.4%}  ties {ties} (non-tied {tiebad})")
    for a, b in ((4, 4), (6, 2)):
        r = np.array([x[3] for x in ratios if x[:2] == (a, b)]); d = np.array([x[3] for x in rates if x[:2] == (a, b)])
        lr = np.abs(np.log(r))
        print(f"   ({a},{b}) block/Christoffel burden after 20 cycles: median {np.median(r):.4g}, median |ratio| {math.exp(np.median(lr)):.4g},"
              f" 90th pct {math.exp(np.percentile(lr, 90)):.4g}, share >=1.10 either way {np.mean(lr >= math.log(1.1)):.1%};"
              f" growth-rate diff/day median {np.median(d):.2e}")
