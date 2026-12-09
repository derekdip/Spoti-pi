"""Stage 0 (exploratory): epsilon-rank of off-diagonal blocks of OPE projection kernels K_N(x,y)=Phi(x)^T Phi(y)
(orthonormal Legendre features), for two well-separated clusters, d=1 vs d=2 (graded degree order).
Question: is the far-field block rank O(1)/O(log) (structure to exploit) or does it grow like N^{(d-1)/d}?"""
import numpy as np
from numpy.polynomial import legendre as L
def phi1(x, n):  # orthonormal Legendre on [-1,1] wrt dx/2, degrees 0..n-1 -> (n, len(x))
    V = L.legvander(x, n - 1).T; return V * np.sqrt(2 * np.arange(n) + 1)[:, None]
def phi2(X, deg):  # total degree <= deg
    a = phi1(X[:, 0], deg + 1); b = phi1(X[:, 1], deg + 1)
    return np.array([a[i] * b[k - i] for k in range(deg + 1) for i in range(k + 1)])
def erank(M, eps=1e-10):
    s = np.linalg.svd(M, compute_uv=False); return int((s > eps * s[0]).sum())
rng = np.random.default_rng(0); m = 600
print("d=1: N, eps-rank of block between [-0.9,-0.5] and [0.5,0.9]")
for N in (50, 100, 200, 400, 800):
    x = rng.uniform(-.9, -.5, m); y = rng.uniform(.5, .9, m)
    print(N, erank(phi1(x, N).T @ phi1(y, N)))
print("d=2: deg, N, eps-rank between squares [-.9,-.5]^2 and [.5,.9]^2")
for deg in (9, 19, 29, 39):
    X = rng.uniform(-.9, -.5, (m, 2)); Y = rng.uniform(.5, .9, (m, 2)); P = phi2(X, deg); Q = phi2(Y, deg)
    print(deg, P.shape[0], erank(P.T @ Q))
