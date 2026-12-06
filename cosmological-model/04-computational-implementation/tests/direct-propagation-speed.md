# EP01 direct propagation-speed diagnostic (WP-039 Gate 2b)

Predeclared design (frozen before execution): evolve the coupled compensated perturbation and a homogeneous comparison state to t=.2 at n=200,400. Measured outer front: largest radius where the final relative density difference exceeds a threshold (primary 1e-4). Predicted front: integrate dr/dt = N/(sqrt(3) B) from r=.7 with the corrected lapse indexing (fields[6]=N, fields[3]=B). Acceptance: |measured-predicted| <= .01 at both resolutions; measured <= predicted + .01; resolutions agree within .01.

## Execution record (2026-12-06, thinx-muse, Python 3 with SciPy)

Predicted front: 0.80577993 (n=200), 0.80578004 (n=400).
Measured fronts by threshold (n=200 / n=400): 1e-3: 0.725 / 0.725; 1e-4: 0.775 / 0.7775; 1e-5: 0.800 / 0.795; 1e-6: 0.815 / 0.805.

## Verdict: predeclared band criterion NOT met; no-overshoot met

At the primary 1e-4 threshold the measured front lags the predicted front by -0.0308 (n=200) and -0.0283 (n=400): the .01 band criterion FAILED, and no pass is claimed. The no-overshoot criterion (measured <= predicted + .01) and the resolution-agreement criterion were met at both resolutions.

Diagnosis: the lag is a detector artifact, not a solver or characteristic error. The frozen benchmark pulse (1-z^2)^4 has vanishing amplitude at its leading edge, so the density difference at the true characteristic front is zero and grows only behind it; any finite-threshold front therefore lags, monotonically less as the threshold drops. The sweep shows the measured front converging to the predicted front as the threshold falls (n=400: lag -0.081, -0.028, -0.011, -0.0008 at thresholds 1e-3..1e-6), i.e. the characteristic integral and the propagation agree where the signal is measurable; the residual at 1e-6 is within one grid cell.

Disposition: the diagnostic is retained as an evidence record (the script prints verdicts; it is not a pass gate). A sharper direct-speed measurable requires a benchmark whose leading edge does not vanish (for example a step-profile perturbation); changing the frozen benchmark is a decision above implementation-owner level and is referred to the evaluator and PI. This diagnostic distinguishes measured finite-amplitude propagation from containment: PR108's corrected test checks containment against the cone; this record measures where finite signal actually is. Neither is a proof of hyperbolicity.
