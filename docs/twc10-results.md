# TWC-10 results: the Stickelberger-class law on fresh primes (16 000 < p < 32 000)

Preregistration: `docs/twc10-prereg.md` (1d86cc1). Code: `poc/stepanov/twc10_fresh.py` and `twc10_r5.py`. Logs:
`twc10_fresh.log` and `twc10_r5.log`.

| id | prediction | result |
|---|---|---|
| R1 | s = 3/4 rate flat (within ±0.08 of baseline) and ≥ 0.08, in each series | **FAIL as written.** cl 87/588 = 0.148 passes (baseline 0.185). **sl 12/291 = 0.041 fails** (baseline 0.106). **1/sl 28/294 = 0.095 fails** (baseline 0.205; outside ±0.08) |
| R2 | s = 1/4 rate ≤ 0.01 | **PASS**: sl 0/294, cl 1/588, 1/sl 0/291 |
| R3 | cl s = 1/2 rate in [0.005, 0.05] | **PASS**: 25/1955 = 0.013 |
| R4 | cl rate(3/4) > rate(1/2) > rate(1/4) | **PASS**: 0.148 > 0.013 > 0.002 |
| R5 | sl {7, 11}: 2^k·p^{3/4}·c exact, with c odd and ≤ 25 | **PASS**: 13/13 nonzero cases exact (error 0); c ∈ {1 (×7), 3 (×4), 11, 13}; 2 zeros |

## Rate against p (descriptive; all data p < 32 000)

Each cell is the zero rate, with the number of positions in brackets.

| series, s | 0–4k | 4–8k | 8–12k | 12–16k | 16–20k | 20–24k | 24–28k | 28–32k |
|---|---|---|---|---|---|---|---|---|
| sl, 3/4 | 0.096 (104) | 0.115 (87) | 0.145 (83) | 0.070 (86) | 0.052 (77) | 0.028 (72) | 0.030 (66) | 0.053 (76) |
| 1/sl, 3/4 | 0.245 (106) | 0.148 (81) | 0.268 (82) | 0.146 (82) | 0.132 (76) | 0.128 (78) | 0.091 (66) | 0.027 (74) |
| cl, 3/4 | 0.213 (183) | 0.161 (168) | 0.184 (141) | 0.180 (150) | 0.157 (159) | 0.163 (141) | 0.100 (150) | 0.174 (138) |
| cl, 1/2 | 0.038 (655) | 0.018 (560) | 0.035 (510) | 0.021 (530) | 0.006 (520) | 0.019 (485) | 0.013 (470) | 0.015 (480) |

## What survives and what doesn't

**Survives:**
- The **class law**. Zero frequency is ordered by s(j) = (j + j′)/24: s = 1/4 essentially never vanishes, s = 1/2
  rarely, s = 3/4 often.
- The **exact form** |S_j S_j′| = 2^k · p^{s} · c, with a small odd c, for sl {7, 11} out to p ≈ 18 500.

**Fails:**
- "**Flat** rate for s = 3/4" holds for cl but not for sl and 1/sl. Those decay by a factor of about 3 between
  p ≈ 6000 and p ≈ 26 000.

That is in tension with "c bounded ⇒ fixed zero probability". Possible explanations, untested:
- c grows slowly (11 and 13 appear a little more often at larger p);
- the 2-adic part 2^{k−5} ∈ {1, 2, 4, 8} belongs in the effective size;
- P(c = 0) depends on a slowly varying arithmetic quantity.

The saturation heuristic explains **which** positions vanish and the order of magnitude. It does **not** yet explain
the precise rate.
