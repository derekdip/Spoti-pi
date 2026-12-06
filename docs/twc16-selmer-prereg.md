# TWC-16b pre-registration — are the {6} selection rules 2-descent obstructions?

Committed before running. The curve is B = E^λ: y² = x(x−λ)(x+λ) over K = Q(i); μ = λ was fixed in TWC-14.

## Method
Full 2-descent:
- The Kummer map is P ↦ (x, x−λ) in (K*/K*²)², with global candidates from K(S,2) = ⟨i, 1+i, λ⟩.
- Local images at the places over 2 and λ are computed by sampling local points, using exact Gaussian-integer
  arithmetic.
- The sizes must come out as 16 at (1+i) and 4 at λ. Otherwise the run is reported invalid.
- s(p) = dim Sel₂ − 2, the part not accounted for by the 2-torsion.
- Over K the Mordell–Weil group is a Z[i]-module, so rank ≥ 1 forces Z-rank ≥ 2 and s ≥ 2.

## Predictions (all p ≡ 1 mod 12 below 20 000; 555 primes)
- **S1:** every cl{6} zero (23 primes) has s(p) ≥ 2. This is required by BSD plus rank ≤ Selmer rank.
- **S2:** {p : s(p) ≥ 2} is **exactly** the selection class {p ≡ 1 mod 16 and (1+i) a square mod λ}.
  If so, the selection rule is a 2-descent obstruction.
- **S3 (descriptive):** report the fraction of S2-class primes with s ≥ 2 and L ≠ 0. These should be primes
  where Ш[2] is non-trivial.
