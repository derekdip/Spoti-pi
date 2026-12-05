"""Recover S_j^n exactly in Z[zeta12] (n = order of the cubic-part action) and factor it."""
import sys
import mpmath as mp, cypari2
from twc9_egs import sums, primary
pari = cypari2.Pari(); pari.set_real_precision(60); mp.mp.dps = 60
nf = pari.nfinit(pari("polcyclo(12,z)"))
def recover(v):
    z = [mp.expjpi(mp.mpf(2 * e) / 12) for e in range(4)]
    vec = pari([pari.complex(str(v.real), str(v.imag))] + [pari.complex(str(w.real), str(w.imag)) for w in z])
    ld = [int(c) for c in pari.lindep(vec)]
    return ld
for p in [int(x) for x in sys.argv[1].split(",")]:
    S = sums(p); a, b = primary(p)
    for j in range(1, 12):
        if abs(S[j]) < 1e-30: 
            if j % 2: print(p, j, "S=0"); 
            continue
        for n in (3, 1):
            ld = recover(S[j] ** n)
            if ld[0] and max(abs(c) for c in ld) < 10**12:
                # value = -(ld1 + ld2 z + ld3 z^2 + ld4 z^3)/ld0
                el = pari("(-(%d + %d*z + %d*z^2 + %d*z^3))/%d" % (ld[1], ld[2], ld[3], ld[4], ld[0]))
                nrm = pari.nfeltnorm(nf, el); fac = pari.factor(nrm)
                print(p, j, "S^%d in Q(z12):" % n, el, "| norm", nrm, "=", fac, "| |S|/sqrtp=%.3f" % float(abs(S[j]) / mp.sqrt(p)), flush=True)
                break
        else:
            print(p, j, "no small relation for S or S^3", flush=True)
