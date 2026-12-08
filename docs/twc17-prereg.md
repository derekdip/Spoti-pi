# TWC-17 pre-registration — do {9} and {3} obey a 2-descent valuation law like {6}?

Committed before running. This extends TWC-16b (the {6} valuation law, Y/8 = 2^e·odd², read as the 2-part
of BSD) to the self-paired quartic classes. If it holds, the three self-paired classes are governed by one
mechanism.

## Objects
- **Curve.** E_D: y² = x³ − Dx over K = Q(i). D is the unique quartic twist whose trace matches ψχ_j for
  j = 3, 9 (`twc14_quartic.find_D`; it must be unique for every prime, or the run is invalid).
- **Descent.** On E_D the endomorphism 1+i has kernel {O, T}, and E_{−4D} = E_D. So the 2-isogeny descent
  x ↦ x mod K*² computes Sel^{(1+i)}(E_D/K) inside K(S,2) = ⟨i, 1+i, λ⟩.
- **s := dim Sel^{(1+i)} − 1** = r_{Z[i]} + dim Ш[1+i], where r_{Z[i]} is half the Z-rank.
- **Code.** `poc/stepanov/twc17_selmer.py`. Local images are found by sampling with exact Gaussian arithmetic.
  A prime is valid only if the image sizes are exactly 4 at (1+i) and 2 at λ.
- **Method checks already run** (`twc17_check_method.py`; no outcome data looked at):
  - The sizes are (4, 2) at the 9 small primes tested.
  - **Positive control:** D = 2 (the point (2,2) has infinite order) gives s = 1.
- **Amplitude.** Y = |S_j|²/p^{j/12}, Euler-corrected for 1/sl as in TWC-16 (`twc17_y.py`). Write
  Y = 2^e·m² with m odd; a Y not of that form is reported.
  - Y was inspected for p = 13, 37, 73, 97 only, to validate the extractor.
- **Regimes.** cl is used for p ≡ 1 mod 8 and sl/1/sl for p ≡ 5 mod 8. Zeros occur only in cl (TWC-16).
- **Asai class.** A(p, j) holds when (p ≡ 1 mod 16 and χ_j(1+i) = 1) or (p ≡ 9 mod 16 and χ_j(1+i) = i).
  The sign convention for χ_j(1+i) is the one under which TWC-16's published zero rule holds. That is fixed
  from the zero data, which is already public.
- **Range.** p ≡ 1 mod 12, 13 ≤ p < 20 000: 555 primes, 1110 (p, j) cases.
  - Training: p < 10 000.
  - Test: 10 000 ≤ p < 20 000.

## Predictions
- **T1 (required by BSD):** every zero has s ≥ 1.
- **T2 (sl/1/sl regime, p ≡ 5 mod 8):** s = 0 for every (p, j). There Y/Y_min is always an odd square, which
  leaves no 2-part for rank or Ш.
- **T3 (first-descent half of the selection rule):** s ≥ 1 ⇒ the Asai class.
  - This is genuinely uncertain. For {6} the analogous statement failed: the Selmer class was twice the
    zero class, and the remainder was Ш.
- **T4 (valuation law, cl regime):** let a cell be c = (j, p mod 16, χ_j(1+i)), and let e₀(c) be the set of
  e values among training primes with s = 0.
  - **T4a:** each cell with s = 0 training primes has exactly one value e₀(c), and every s = 0 test prime
    matches it.
  - **T4b:** whenever s ≥ 1 and L ≠ 0, e − e₀(c) is even and ≥ 2. This reads as |Ш[2^∞]| ≥ 4, a square.
    It is checked on all primes where e₀(c) exists. Cells with no s = 0 primes are listed as untestable.
- **Descriptive:** the fraction with L ≠ 0 among s ≥ 1 primes, per cell. Is there a forced-Ш cell, like
  p ≡ 9 mod 16 for {6}?

"Fail as written" will be reported for any prediction that fails, with no rescue.
