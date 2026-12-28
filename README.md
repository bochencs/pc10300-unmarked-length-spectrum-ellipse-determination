# PC-10300: Determination of Every Ellipse by Its Unmarked Length Spectrum

This repository provides a partial result, proof modules, independent review, and verification script for OpenPhysics Commons problem [PC-010300](https://openrsi.foundation/openrsi-physics/commons/p/PC-010300/).

## Main Result

Let $E$ be a planar ellipse of arbitrary fixed eccentricity $0 \le e < 1$ (including the circle), and let $B$ be a bounded convex planar billiard table with $C^\infty$ boundary of everywhere strictly positive curvature.

1. **Self-Contained Grazing Foliation Theorem**: If the unmarked reflected periodic length set $\mathcal{L}(B)$ is contained in $\Lambda(E)$ (even only for reflected orbits of sufficiently small positive rotation number, or only for maximal lengths $M_B(p,q)$ at reduced rationals $0 < p/q < \epsilon$), then $B$ admits a full grazing annulus foliated by individually invariant essential circles, conjugate to an integrable twist on each dyadic band of small positive rotation numbers (`modules/ELLIPSES-10300.md`, supported by `modules/SPACING-10300.md`).
2. **Global Ellipse Recognition Corollary (Using External September 2026 Preprints)**: Invoking the external classification of continuous phase foliations / physical caustic collars (`Continuous Phase Foliations Create Analytic Caustic Collars, Theorem 1.1` and `Rigidity of Smooth Billiards with a Continuous Caustic Collar`), $B$ is congruent to $rE$ for some positive integer $r$ (and conversely every $rE$ satisfies $\mathcal{L}(rE) \subset \Lambda(E)$). In particular, full equality $\Lambda(B) = \Lambda(E)$ forces $B$ to be congruent to $E$ for **every** fixed eccentricity $0 \le e < 1$, with no closeness or derivative bounds assumed on $B$.

## Explicit Scope and External Inputs

- **Open parts remaining**: Determination of two arbitrary unknown smooth strictly convex tables with equal unmarked length spectra remains open here.
- **External September 2026 classification preprints**: The grazing foliation theorem is self-contained. The final corollary classifying that inner grazing annulus as an ellipse invokes two external September 2026 preprints:
  - [Continuous Phase Foliations Create Analytic Caustic Collars, Theorem 1.1](https://github.com/openai/math/tree/main/preprints/Continuous-Phase-Foliations-Create-Analytic-Caustic-Collars-September-24-2026)
  - [Rigidity of Smooth Billiards with a Continuous Caustic Collar](https://github.com/openai/math/tree/main/preprints/Rigidity-of-Smooth-Billiards-with-a-Continuous-Caustic-Collar-September-24-2026)
  We verified the hypotheses and applicability of these preprints; their proofs are external inputs not reproved here.
- For the `PC-10300` smooth positive-curvature hypotheses, the optional $C^3$/flat-point reductions mentioned in `ELLIPSES-10300.md` §4 are not needed.

## Repository Contents

- `paper.pdf` / `paper/main.pdf` / `paper/main.tex`: Unified manuscript uniting `ELLIPSES-10300.md`, `SPACING-10300.md`, and `REVIEW_ELLIPSES_10300.md`.
- `modules/ELLIPSES-10300.md`: Main proof from unmarked length inclusion to exact conjugacy, full grazing foliation, and integer-dilation/congruence classification.
- `modules/SPACING-10300.md`: Projective-determinant and o-minimal spacing theorem eliminating all exceptional eccentricities.
- `audit/REVIEW_ELLIPSES_10300.md`: Independent review of the spacing proof, finite normalization, infinite iteration, and numerical checks.
- `scripts/check_ellipses.py`: Verification of 960 exact four-jet transformations, 24 branch derivative pairs, 246 discrete inverse-Hessian tests, and 82 double-pole tests.
- `trace/session_trace.jsonl` & `AI_TRAJECTORY.md`: Sanitized derivation, script execution, and independent review trajectory.
- `CITATION.cff` & `SHA256SUMS`: Citation metadata and SHA-256 checksums.

## Reproduction

```bash
python3 -B scripts/check_ellipses.py
```

## License

Text and data are licensed under CC BY 4.0; code is licensed under Apache-2.0.
