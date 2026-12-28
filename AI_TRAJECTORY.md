# AI Trajectory and Verification Record (PC-10300)

- **Problem**: [PC-010300](https://openrsi.foundation/openrsi-physics/commons/p/PC-010300/) — Determination of a smooth, positively curved billiard by its unmarked length spectrum (global recognition of every ellipse of arbitrary fixed eccentricity).
- **AI models and settings**: GPT-6 series.
- **Contributor**: Bo Chen (University of Hong Kong, GitHub: `bochencs`).

## Summary of Research and Verification Steps

1. **Reference and Elliptic-Branch Verification (`2026-12-26T07:48Z–07:59Z`)**: Checked Sieber (`chao-dyn/9611006`, (14)–(18), (21)–(25)), Koval (`2111.12171`), DLMF 19.12, Binyamini--Novikov (`2009.02082`), and Pila--Wilkie o-minimal parametrization inputs.
2. **Spacing Theorem and Infinite Iteration (`2026-12-26T07:51Z–08:12Z`)**: Drafted `ELLIPSES-10300.md` and `SPACING-10300.md` removing all exceptional eccentricities via projective determinant bounds and differential invariants of the action curve, then measuring second-order actions across separated rational steps to construct an exact grazing foliation.
3. **Finite Verification and Independent Review (`2026-12-26T08:06Z–08:20Z`)**: Wrote and ran `check_ellipses.py` (960 exact four-jet transformations, 24 branch derivative pairs, 246 discrete inverse-Hessian tests, 82 double-pole tests), and completed the independent audit in `audit/REVIEW_ELLIPSES_10300.md`.

## Audit Scope and Limits

- The independent audit found no material defect in `SPACING-10300.md` or `ELLIPSES-10300.md`.
- `check_ellipses.py` checks 960 exact jet identities plus floating-point derivative, inverse-Hessian, and double-pole consistency tests; the global theorems rely on the analytic proofs.
- The final classification corollary invokes two external September 2026 preprints (`Continuous Phase Foliations Create Analytic Caustic Collars`, Theorem 1.1, and `Rigidity of Smooth Billiards with a Continuous Caustic Collar`), whose hypotheses were checked; their proofs are external to this review.
- Determination of two arbitrary unknown smooth tables remains open.

See `trace/session_trace.jsonl` (25 chronological events) for the sanitized session record.
