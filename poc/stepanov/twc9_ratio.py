"""R = S_j / S_q (q = pure-quartic index with the same quartic part) transforms by a cubic character: R^3 in Q(zeta12).
Recover R^3 exactly and factor: the order-12 analogue of Asai's A_lambda."""
import sys
import mpmath as mp, cypari2
import twc9_egs; mp.mp.dps = 110
twc9_egs.VP = mp.gamma(mp.mpf(1) / 4) ** 2 / (2 * mp.sqrt(2 * mp.pi))
from twc9_egs import sums
pari = cypari2.Pari(); pari.set_real_precision(110)
nf = pari.nfinit(pari("polcyclo(12,z)"))
z = [mp.expjpi(mp.mpf(2 * e) / 12) for e in range(4)]
for p in [int(x) for x in sys.argv[1].split(",")]:
    S = sums(p)
    q = 3 if abs(S[3]) > 1e-50 else 9
    for j in ((7, 11) if q == 3 else (1, 5)):
        R3 = (S[j] / S[q]) ** 3
        vec = pari([pari.complex(mp.nstr(w.real, 105), mp.nstr(w.imag, 105)) for w in [R3] + z])
        ld = [int(c) for c in pari.lindep(vec)]
        if ld[0] and max(abs(c) for c in ld) < 10**25:
            el = pari("(-(%d + %d*z + %d*z^2 + %d*z^3))/%d" % (ld[1], ld[2], ld[3], ld[4], ld[0]))
            print(p, p % 16, "j=%d/q=%d" % (j, q), "R^3 =", el, "| norm =", pari.factor(pari.nfeltnorm(nf, el)), flush=True)
        else:
            print(p, p % 16, "j=%d/q=%d" % (j, q), "R=0" if abs(S[j]) < 1e-60 else "no relation", flush=True)
