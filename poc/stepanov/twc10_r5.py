"""R5: cofactor c for sl {7,11} at 15 fresh primes (p = 5 mod 16, 16000-20000). b fixed at 3 (prereg)."""
import sys, math
import mpmath as mp
import twc9_egs; mp.mp.dps = 20
twc9_egs.VP = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi))
from twc9_egs import sums
from twc9_betasize import odd_part
for p in [int(x) for x in sys.argv[1].split(",")]:
    S = sums(p); P = float(abs(S[7]) * abs(S[11]))
    if P < 1e-6: print(p, "ZERO", flush=True); continue
    k, c, err = odd_part(P / p ** 0.75)
    print(p, "c =", c, "2^%s" % k, "err %.1e" % err, "PASS" if (err < 1e-10 and c <= 25) else "FAIL", flush=True)
