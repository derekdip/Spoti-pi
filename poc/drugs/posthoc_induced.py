"""POST-HOC (not pre-registered): when does the commutator sign flip? (i) generators sharing off-diagonals (all pre-registered
models) vs (ii) drug-induced switching: drug A raises S->R switching (stress-induced tolerance), holiday raises R->S reversion."""
import numpy as np, math
from scipy.linalg import expm
rng = np.random.default_rng(5); U = lambda a, b: rng.uniform(a, b); LU = lambda a, b: math.exp(rng.uniform(math.log(a), math.log(b)))
def detcomm(A, B):
    A = A / math.sqrt(np.linalg.det(A)); B = B / math.sqrt(np.linalg.det(B)); return np.linalg.det(A @ B - B @ A)
def christ(a, b): n = a + b; return [((k + 1) * b) // n - (k * b) // n for k in range(n)]
def prod(A, B, w):
    M = np.eye(2)
    for c in w: M = M @ (B if c else A)
    return M
# (i) random Metzler pairs with identical off-diagonals
neg = 0
for _ in range(20000):
    o = rng.uniform(0, 1, 2); dA = rng.uniform(-2, 1, 2); dB = rng.uniform(-2, 1, 2); t = U(.1, 5)
    MA = np.array([[dA[0], o[0]], [o[1], dA[1]]]); MB = np.array([[dB[0], o[0]], [o[1], dB[1]]])
    neg += detcomm(expm(t * MA), expm(t * MB)) < -1e-12
print("(i) shared off-diagonals: draws with det(comm) < 0:", neg, "/ 20000")
# (ii) drug-induced switching
flip = 0; rows = []
for _ in range(2000):
    tau = U(3, 14); r = U(.01, .1); k = U(.05, .5); eps = U(0, .2); c = U(0, .05)
    m1A = LU(1e-3, 3e-1); m2A = LU(1e-4, 1e-2)      # on drug: fast S->R induction, slow reversion
    m1B = LU(1e-4, 1e-2); m2B = LU(1e-3, 3e-1)      # holiday: slow induction, fast reversion
    MA = np.array([[r - k - m1A, m2A], [m1A, r - eps * k - m2A]]); MB = np.array([[r - m1B, m2B], [m1B, r - c - m2B]])
    A, B = expm(tau * MA), expm(tau * MB); D = detcomm(A, B)
    gc = (np.linalg.matrix_power(prod(A, B, christ(4, 4)), 20) @ [1, 1e-3]).sum()
    gb = (np.linalg.matrix_power(prod(A, B, [0] * 4 + [1] * 4), 20) @ [1, 1e-3]).sum()
    rows.append((D, gb / gc)); flip += D < 0
neg_rows = [x for x in rows if x[0] < 0]; pos_rows = [x for x in rows if x[0] > 0]
print(f"(ii) drug-induced switching: det(comm) < 0 in {flip}/2000 draws")
if neg_rows: print("   det<0: block/Christoffel burden ratio median %.3g (block better if <1): share block better %.1f%%" % (np.median([x[1] for x in neg_rows]), 100 * np.mean([x[1] < 1 for x in neg_rows])))
print("   det>0: block/Christoffel median %.3g, share block better %.1f%%" % (np.median([x[1] for x in pos_rows]), 100 * np.mean([x[1] < 1 for x in pos_rows])))
# (iii) POST-HOC, derived from det[M_A,M_B] = -(bg-cf)^2 - (pf-qb)(qc-pg), p = M_A11-M_A22, q = M_B11-M_B22:
# drugs with similar selection (p ~ q) but different switching speed should flip the sign.
flip = better = 0; rows = []
for _ in range(2000):
    tau = U(3, 14); r = U(.01, .1); sel = U(.02, .3)                         # same differential selection under both
    sA = LU(1e-4, 1e-2); sB = sA * LU(10, 100)                                # B induces much faster switching, same ratio
    ratio = LU(.2, 5)
    MA = np.array([[r, sA * ratio], [sA, r - sel]]); MB = np.array([[r - .02, sB * ratio], [sB, r - .02 - sel * U(.8, 1.2)]])
    MA[0, 0] -= sA; MA[1, 1] -= sA * ratio; MB[0, 0] -= sB; MB[1, 1] -= sB * ratio
    A, B = expm(tau * MA), expm(tau * MB); D = detcomm(A, B); Dg = np.linalg.det(MA @ MB - MB @ MA)
    gc = (np.linalg.matrix_power(prod(A, B, christ(4, 4)), 20) @ [1, 1]).sum()
    gb = (np.linalg.matrix_power(prod(A, B, [0] * 4 + [1] * 4), 20) @ [1, 1]).sum()
    flip += D < 0; better += (D < 0) and gb < gc; rows.append((D, Dg, gb / gc))
print(f"(iii) similar selection, different switching: det(comm)<0 in {flip}/2000; of those, block schedule better in {better};"
      f" sign agreement exp-level vs generator-level {sum((d > 0) == (g > 0) for d, g, _ in rows)}/2000;"
      f" median block/Christoffel burden when det<0: {np.median([x[2] for x in rows if x[0] < 0]) if flip else float('nan'):.4f}")
# (iv) POST-HOC: det[M_A,M_B] = -(bg-cf)^2 + (pf-qb)(pg-qc). Opposite selection (p<0<q) makes the second term >= 0, so a flip
# needs the switching-asymmetry term (bg-cf)^2 to dominate: weak selection, drugs acting mainly through induced switching (plasticity).
for label, selrange in (("strong selection", (.05, .5)), ("moderate", (.005, .05)), ("weak selection", (.0005, .005))):
    flip = better = n = 0; ratios = []
    for _ in range(2000):
        tau = U(3, 14); r = U(.01, .1); k = U(*selrange); c = U(0, 1) * k
        m1A = LU(1e-3, 3e-1); m2A = LU(1e-4, 1e-2); m1B = LU(1e-4, 1e-2); m2B = LU(1e-3, 3e-1)
        MA = np.array([[r - k - m1A, m2A], [m1A, r - m2A]]); MB = np.array([[r - m1B, m2B], [m1B, r - c - m2B]])
        A, B = expm(tau * MA), expm(tau * MB); D = detcomm(A, B)
        x0 = [1, 1e-3]
        gc = (np.linalg.matrix_power(prod(A, B, christ(4, 4)), 20) @ x0).sum(); gb = (np.linalg.matrix_power(prod(A, B, [0] * 4 + [1] * 4), 20) @ x0).sum()
        # brute-force optimum among all (4,4) arrangements, asymptotic growth
        best = None
        for mask in range(256):
            w = [(mask >> i) & 1 for i in range(8)]
            if sum(w) != 4: continue
            t = np.trace(prod(A, B, w)); best = t if best is None else min(best, t)
        tc = np.trace(prod(A, B, christ(4, 4))); n += 1
        if D < 0: flip += 1; better += tc > best * (1 + 1e-12); ratios.append(gb / gc)
    print(f"(iv) {label}: det<0 in {flip}/{n}; of those Christoffel NOT the best (4,4) schedule in {better};"
          f" median block/Christoffel burden {np.median(ratios) if ratios else float('nan'):.4f}")
