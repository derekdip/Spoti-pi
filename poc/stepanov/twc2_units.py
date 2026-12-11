import sys, cypari2
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9, silent=True)
pari("read(\"twc2_units.gp\")")
r = pari(f"unitdeg({sys.argv[1]}, {sys.argv[2]})")
print("class group", r[0], "units", r[1], "rank of all conjugate unit logs mod p:", r[2])
