# EP01 boundary/center interaction test (WP-039 Gate 3)

Predeclared design (frozen before execution): coupled perturbation, t=.2. Baseline n=400, outer=1, onesided closure. Variants outer=1.5 at n=600 (same spacing) and closure=flat at n=400. Acceptance: final-state interior difference (r<=.8, all five fields) < 1e-5 per variant (PR103 precedent); center region inside the corrected inner characteristic cone minus .025 buffer, and region beyond the corrected outer cone plus .025 buffer, each show relative density contrast against the homogeneous comparison state < 1e-5.

## Execution record (2026-12-06, thinx-muse, Python 3 with SciPy): criteria met

Interior differences: 0.0 for both variants (bit-identical interior at this horizon; the perturbation has not reached the outer boundary and the stencil is local). Corrected cone edges [0.19421989, 0.80578004]. Center contrast 5.7717005381924e-10; outer contrast 7.460822817488229e-10; both < 1e-5.

Scope: this establishes that center and outer boundary do not contaminate the interior over this horizon for this benchmark. It is not a physical outer matching condition and says nothing about longer horizons; see the extended stability record for t=1.0.
