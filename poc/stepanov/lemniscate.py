"""Core mechanism of the Alpoge-Claude argument in its simplest case (Rubinstein's explainer, sections I.2-I.3):
A_n = sl^(n)(0), the derivatives of the lemniscate sine, are integers whose p-adic valuation at inert primes
(p = 3 mod 4) follows the smooth law n p/(p^2-1) = n(1/p + 1/p^3 + ...), while split primes get nothing.
Computed exactly from sl'' = -2 sl^3 (Leibniz: A_{n+2} = -2 * (sl^3)^(n)(0))."""
import math, sys
from sympy import primerange, factorint

def lemniscate(N):
    A = [0]*(N+3); B = [0]*(N+3); A[1] = 1          # B_n = (sl^2)^(n)(0)
    C = [[1]]
    for n in range(1, N+3):
        prev = C[-1]; C.append([1] + [prev[i-1] + prev[i] for i in range(1, n)] + [1])
    for n in range(0, N+1):
        B[n] = sum(C[n][i]*A[i]*A[n-i] for i in range(n+1) if A[i] and A[n-i])
        cube = sum(C[n][i]*A[i]*B[n-i] for i in range(n+1) if A[i] and B[n-i])
        A[n+2] = -2*cube
    return A

def v(x, p):
    e = 0
    while x % p == 0: x //= p; e += 1
    return e

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 401
    A = lemniscate(N)
    print("A_1..A_17:", [A[n] for n in (1, 5, 9, 13, 17)], "A_17 =", factorint(A[17]))
    inert = [p for p in primerange(3, 60) if p % 4 == 3]; split = [p for p in primerange(3, 60) if p % 4 == 1]
    viol = 0; maxexc = {}
    for n in range(1, N+1, 4):
        for p in inert:
            e = v(A[n], p); pred = n*p/(p*p-1)
            if e < math.floor(pred): viol += 1
            maxexc[p] = max(maxexc.get(p, -9), e - pred)
        for p in split:
            if A[n] % p == 0 and n % 4 == 1 and p in (5, 13, 17, 29): viol += 1000
    print(f"n <= {N}: violations of v_p(A_n) >= floor(np/(p^2-1)) at inert p<60: {viol}")
    print("max excess over prediction:", {p: round(x, 3) for p, x in maxexc.items()})
    print("\n  n |  v3 pred |  v7 pred | v11 pred | v5 v13")
    for n in (17, 49, 101, 201):
        print(f"{n:4d} | {v(A[n],3):3d} {3*n/8:5.1f} | {v(A[n],7):3d} {7*n/48:5.1f} | {v(A[n],11):3d} {11*n/120:5.1f} | {v(A[n],5)} {v(A[n],13)}")
    # Defect D3: Chebyshev's inequality sum e_p log p <= log|A_n| is true but off by a factor 2
    print("\n  n | log|A_n| | inert-prime divisibility sum | n log n / 2")
    for n in (101, 201, 401):
        if n > N: break
        s = sum(v(A[n], p)*math.log(p) for p in primerange(3, n+1) if p % 4 == 3)
        print(f"{n:4d} | {math.log(abs(A[n])):8.1f} | {s:8.1f} | {n*math.log(n)/2:8.1f}")
