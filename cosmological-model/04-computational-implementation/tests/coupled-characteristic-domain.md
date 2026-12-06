# Coupled acoustic characteristic domain

Predeclared control: reuse compact compensated radiation perturbation, evolve to t=.2 on 100/200/400 cells. Integrate inward and outward characteristic curves from initial support edges using interpolated numerical N/(sqrt(3) B). Compare final density with analytic homogeneous radiation background outside the predicted cone plus fixed .025 buffer. Require finest leakage <1e-5 and <1% of interior signal; signal >1e-4; characteristic endpoints converge within 1e-4 between two finest grids. These are engineering thresholds, not fitted observations. This tests causal containment, not a direct measurement of wavefront speed or a proof of hyperbolicity. Center and outer boundary remain outside the predicted cone. Direct propagation-speed verification remains open.

## Correction (2026-12-06, thinx-muse, EP01 implementation owner)

The characteristic test as merged in PR #104 contained an indexing error. In coupled_characteristic_domain.py the characteristic speed was computed as fields(y)[5]/(sqrt(3)*fields(y)[3]). The fields() function in solvers/radial.py returns (A, V, Q, B, rho, Rp, N, G), so index 5 is Rp, not the lapse N; the correct lapse index is 6. The speed actually integrated was therefore Rp/(sqrt(3) B), not N/(sqrt(3) B).

Negative evidence, preserved: the original (buggy) run passed its own assertions, with characteristic endpoints [0.18452995, 0.81547004] at 400 cells and leakage 2.201339110996514e-11. Those endpoints define a cone wider than the true characteristic cone, so the containment comparison in the original text above was made against the wrong cone and the containment claim as originally computed is INVALID. The original text is retained above, marked superseded by this correction; it must not be cited as evidence of containment.

Corrected run (index 6, same environment route, Python 3 with SciPy, executed 2026-12-06 by thinx-muse): endpoints at 100/200/400 cells [0.19421956, 0.80577954], [0.19421981, 0.80577993], [0.19421989, 0.80578004]; finest leakage 7.460834172690056e-10, interior signal 0.002962496306242457, leakage/signal about 2.5e-7. All predeclared assertions pass as written (leakage <1e-5 and <1% of signal, signal >1e-4, endpoint convergence between the two finest grids about 1.1e-7 <1e-4).

Independent analytic comparison: for the homogeneous reference the characteristic endpoints are .3 - d and .7 + d with d = (sqrt(1.4)-1)/sqrt(3) = 0.10577978, i.e. 0.19422022 and 0.80577978. The corrected 400-cell endpoints differ from these by -3.3e-7 and +2.6e-7. The buggy endpoints differed by about -9.7e-3 and +9.7e-3.

Scope: the corrected test supports the containment comparison as predeclared, against the corrected cone. It remains a containment test, not a direct measurement of wavefront speed and not a proof of hyperbolicity. Direct propagation-speed verification remains open and is tracked separately under WP-039 Gate 2b/6 work.
