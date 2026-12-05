# TWC-5: the 109 coincidence. Exploration so far (post hoc) and a preregistered replication

## What was observed, post hoc

At p = 109, U and T7 vanish in the same two classes, k = 64 and 100. Everything below came from exploring after
TWC-1 to TWC-4, so it is **post hoc**:

1. **No global congruence.** The ratio T7_n/U_n mod 109 over all n varies irregularly. So T7 is not ≡ λ·μ^n·U
   (`poc/stepanov/twc5_explore.py`).
2. **U's two classes at 109 form a mirror pair.** 64 + 100 ≡ (p + 3)/2 (mod p − 1). The same holds at 61: 36 + 56 ≡ 32.
3. **The scan.** All split p < 4000, U computed mod p by the b_k recursion (`twc5_ubad.py`), with the classes
   split into a lower half k ≤ (p + 3)/2 and an upper half k > (p + 3)/2. The mirror maps each half to itself:
   - lower: k ↦ (p + 3)/2 − k;
   - upper: k ↦ (3p + 1)/2 − k.

   It preserves the visible classes k ≡ 0 mod 4 only when p ≡ 5 (mod 8). For p ≡ 5 mod 8:

   | half | observed mirror pairs | expected under random placement, given the per-prime counts |
   |---|---|---|
   | upper | **13** | 0.39 |
   | lower | 0 | 0.01 |

   The upper-half bad rate for p ≡ 5 mod 8 is 40 classes against 16.8 expected at 1/p per class. The lower half is at
   chance (19 vs 17.5), and so is p ≡ 1 mod 8.
4. **Twists rarely pair.** With p < 2000 (`twc5_twbad.py`, which reproduces TWC-1's sets exactly for p < 300):

   | object | mirror pairs |
   |---|---|
   | T3 | 1 (877) |
   | T7 | 2 (109, 1453) |
   | T11 | 1 (1693) |

   The only U–twist shared classes are U–T7 at 109, and the only twist–twist sharing is T7–T11 at 53, one class.

## Reading (a hypothesis, not yet derived)

For p ≡ 5 (mod 8), the upper-half U coefficient behaves like a product of two independent mod-p factors: one
symmetric under the mirror, giving pairs, and one not, giving singles. Under this reading the 109 coincidence splits
into:

- **(a) structural:** U's two classes at 109 are one mirror event, not two;
- **(b) a genuine accident:** T7 also vanishes at that pair. A rough chance estimate is Σ over U-pairs of 1/p,
  which is about 0.04 for p < 2000.

**A candidate mechanism, not checked.** Mod p,

    (1 − u)^{−1/2} ≡ (1 − u)^{(p−1)/2},

so the elliptic logarithm z = Σ_j binom(2j, j)4^{−j} s^{4j+1}/(4j + 1), with s = x^{−1/2}, has coefficients
≡ (−1)^j binom((p−1)/2, j)/(4j + 1). Those binomials are symmetric under j ↔ (p − 1)/2 − j.

## Preregistered replication

The fresh range is split p with 4000 < p < 6000. The data are not yet computed. The tests are the same code and the
same definitions.

| id | prediction |
|---|---|
| R1 | p ≡ 5 mod 8, upper half: mirror pairs ≥ 5 × the random-placement expectation, and at least 4 pairs |
| R2 | p ≡ 5 mod 8, lower half: mirror pairs ≤ 1 |
| R3 | p ≡ 5 mod 8, upper half: bad-class count ≥ 1.5 × its 1/p expectation. Lower half and p ≡ 1 mod 8 upper: each within 0.6–1.5 × expectation |
| R4 (uncertain) | at least one third of the upper-half bad classes at p ≡ 5 mod 8 lie in mirror pairs |
