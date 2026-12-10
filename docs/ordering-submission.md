# Submission notes: "Balanced words minimize the trace for crossing pairs in SL₂(ℝ)"

Paper source: `paper/ordering.tex` (PDF: `paper/ordering.pdf`).

## Decisions only the author can make

1. **Author block.** Replace `AUTHOR NAME / AFFILIATION / EMAIL` in `\author{...}`.
2. **AI-assistance disclosure.** The Acknowledgements section currently says that computations, literature searches and drafting were done with substantial help from an AI system. arXiv and most journals require such a disclosure and do not allow an AI system as an author. Check the chosen venue's policy and adjust the wording. You must be able to vouch for every proof yourself.
3. **Code availability.** The paper currently says "available from the author on request". If the repository (or a cleaned subset of `poc/ordering/`) will be public, replace this with the URL.
4. **Venue.** Suggestions, in order of fit:
   - *Ergodic Theory and Dynamical Systems*: the paper's ergodic-optimization and lower-spectral-radius results, and it published Jenkinson–Pollicott.
   - *Journal of Modern Dynamics*.
   - *Journal of the London Mathematical Society*.
   - A splitting option, if a referee asks for a shorter paper: the trace theorem plus the ergodic results in one paper, and the lower-spectral-radius section (`sec:lsr`) as a separate note.
5. **arXiv categories.** Primary: math.DS. Cross-lists: math.CO (Christoffel words), math.GT (one-holed / cone tori), math.FA or math.SP (trace inequalities).

## Status of the mathematics

- **Main theorem, uniqueness, co-parallel theorem, ergodic and measure-uniqueness theorems, lower spectral radius, discrete case.**
  - Proved in the paper.
  - Two earlier adversarial readings (measure uniqueness; lower spectral radius) found only presentation gaps, which were fixed.
  - A further referee-style read of the full paper was run before submission; see "Referee-style read" below.
- **Higher dimension.**
  - Prop. `prop:highd` is proved.
  - Conjecture `conj:highd` is stated as open, with numerical evidence only. The full exploratory record (including failed certificate searches) is in `docs/ordering-crossing-notes.md`, not in the paper.
- **Still missing: review by a specialist.** This is the main remaining risk. A reader from ergodic optimization / joint spectral radius (the Jenkinson–Pollicott, Bochi–Morris, Breuillard–Sert circle) or from SL₂ character varieties (Goldman, Tan–Wong–Zhang) would be ideal.

## Draft note to a specialist reader

> Subject: Request for comments: Christoffel words minimize the trace for crossing pairs in SL₂(ℝ)
>
> Dear …,
>
> I am writing to ask whether you would be willing to look at a preprint before I submit it. The main result is a converse to the Jørgensen–Smith theorem. For hyperbolic A, B ∈ SL₂(ℝ) with crossing axes (Fricke invariant μ < 4), the Christoffel word has the smallest trace among all positive words with given letter counts, and it is the unique minimizer. For μ < 0 this is classical (simple geodesics on the one-holed torus). The range 0 ≤ μ < 4, which includes cone tori and non-discrete representations, appears to be new. Equivalently, Christoffel words minimize the trace of words in two 2×2 positive definite matrices.
>
> Consequences in the paper:
> - Sturmian measures are the unique Lyapunov-minimizing measures at each frequency.
> - The lower spectral radius of {A, tB} is a complete devil's staircase with explicit plateau lengths q·log((z²−μ)/(z²−4)), and lower finiteness fails on a null set of Hausdorff dimension 0.
> - An iff for minimality over whole homology classes: μ ≤ 0 or cone angle 2π/k.
>
> The proof is combinatorial: an exact Ising-ring formula for the trace, a reflection bijection, and a height-function argument. A second proof uses submodularity.
>
> I would be grateful for any comments, especially on whether the results are already known in some form, and on the lower-spectral-radius section, which overlaps most with existing literature. The paper was prepared with substantial help from an AI assistant; I have checked the arguments, but an expert reading is exactly what I am looking for.
>
> With thanks, …

## Referee-style read (pre-submission), and what was done

**Fixed in the paper:**
- **Lemma `lem:sturm` was false as stated.** (AABB)^∞ satisfies the slope bound for α = ½ but is not balanced. B_α is now defined as balanced ∩ slope bound, and continuity is via portmanteau on both closed conditions. Downstream results (Thm erg, muniq, lsr) are unaffected once the lemma is fixed.
- **Prop `prop:star` relied on an uninspectable computer certificate.** The certificate polynomial Π is now displayed. It is a sum of visibly positive terms built from the form Φ of Lemma `lem:gain`. The identity was verified exactly (`poc/ordering/erg/star_display.py`).
- **The identity tr(K·W) = (μ−3) tr W was misstated.** It holds for the representatives AB, AAB, BAB and fails for ABA, ABB; the text now names the representatives.
- **The "3×3 Hillar–Johnson example" was not supported.** It is replaced by Hillar–Johnson Thm 1.10 (tr(ABA^pB^q) can be negative, p, q ≥ 2) plus our own 3×3 counterexamples.
- **Novelty claim for the lower-spectral-radius staircase.** Morris–Sidorov (JEMS 2013) proved a devil's staircase with irrational values on a set of Hausdorff dimension zero, for the *upper* spectral radius of a specific family. The remark now cites them and states our result as the lower-radius analogue for arbitrary crossing pairs.
- **Minor gaps closed:**
  - the gcd > 1 step (why blocks have counts (m′, n′));
  - the forward direction of the co-parallel normal form (explicit formulas for μ − 4 and tr AB − ½ tr A tr B);
  - the angle computation in Lemma `lem:quad`;
  - the closedness step in Lemma `lem:trunc`, plus a classical citation for μ < 0;
  - the swap remark (one direction only);
  - Thm `thm:lsr` item 3, which now has its own proof line.
- **Uniqueness of the minimizer** is now part of Theorem 1.
- **Formal definitions** of crossing, co-parallel and anti-parallel pairs are in the introduction.
- **Citations added:** Lagarias–Wang; Hare–Morris–Sidorov–Theys; Morris–Sidorov; Lieb–Thirring; Araki.
- **Notation:** the cone angle is now ϑ throughout §geom, separate from the fugacity θ.
- **Removed:** repository script paths, references to internal review, and the lab-notebook higher-dimension material.

**Not yet done (presentation; a journal referee may ask for these):**
- Remaining notation reuse: x (fugacity, K_S value, λ⁻²), m (count and index), σ, Σ, τ, F, C, K, P, h used for more than one object, though each use is local to its section.
- Christoffel-tree conventions: slope = A-frequency; factor order XY vs YX; the depth convention behind "q > n" in Prop `prop:kink`.
- Index convention in Lemma `lem:word` (which B is "the i-th").
- Dependence of H_c on k; definition of C_{h₀}; the norm in Lemma `lem:uh`; lattice closure of 𝓗_{m,N} and the rank function in §sub.
- Two normal forms are used for μ > 4 (Thm `thm:cop` versus the "Non-crossing pairs" paragraph).
- Optional references: Gurvits (lower spectral radius), Aubry / Aubry–Le Daeron (crossing mechanism), Nielsen (primitive elements), and a reference for "balanced cyclic words are rotations of C^d".
