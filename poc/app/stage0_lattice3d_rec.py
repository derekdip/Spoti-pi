"""Stage 0 (exploratory): proper recurrence analogue of the Fibonacci lattice in d=3.
n = u_m, z = (1, u_{m+1}, u_{m+2}) mod n for cubic recurrences; compare with best Korobov at the same n.
Sanity: in d=2 the Fibonacci lattice (n=F_m, z=(1,F_{m+1})) should match the best 2-D Korobov vector."""
import numpy as np
from stage0_lattice3d import wce_tab, wce
def seq(c, N):  # u_{k+3} = c0 u_{k+2} + c1 u_{k+1} + c2 u_k, u = 0,0,1
    u = [0, 0, 1]
    while abs(u[-1]) < N: u.append(c[0] * u[-1] + c[1] * u[-2] + c[2] * u[-3])
    return u
def bestkor(n, T, d):
    k = np.arange(n); best = 9
    for a in range(1, n):
        z = (1, a) if d == 2 else (1, a, a * a % n); best = min(best, wce(z, n, T))
    return best
F = [1, 1]
while F[-1] < 30000: F.append(F[-1] + F[-2])
print("d=2 Fibonacci sanity: n, e_fib/e_bestKorobov")
for m in range(10, len(F) - 2, 3):
    n = F[m]; T = wce_tab(n); print(n, round(wce((1, F[m + 1] % n), n, T) / bestkor(n, T, 2), 3))
for name, c in {"totreal x3+x2-2x-1": (-1, 2, 1), "tribonacci": (1, 1, 1), "plastic x3-x-1 (u_{k+3}=u_{k+1}+u_k)": (0, 1, 1)}.items():
    u = seq(c, 25000); print("\nd=3", name, ": n, e_rec/e_bestKorobov")
    for m in range(len(u) - 2):
        n = abs(u[m])
        if n < 200 or n > 25000: continue
        T = wce_tab(n); z = (1, u[m + 1] % n, u[m + 2] % n)
        print(n, round(wce(z, n, T) / bestkor(n, T, 3), 3), flush=True)
