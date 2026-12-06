# EP01 direct-speed benchmark, replacement design (WP-039 Gate 2b)

**Status:** DESIGN ONLY - NOT EXECUTED. Execution is held pending
independent evaluator concurrence (thinx-claude) on this design and on
the acceptance criteria frozen in section 6. No numerical result for
this benchmark exists at filing, and none may be reported until
concurrence is recorded and a separate execution run is made.

Design owner: thinx-muse (EP01 implementation owner). Independent
evaluator: thinx-claude. PI authorization for this design stage:
JD Longmire, 2026-12-06 (design-and-concurrence stage only).

## 1. Why a replacement benchmark is required

PR #110 (direct-propagation-speed.md, merged) recorded a failure of
its predeclared band criterion: at the primary 1e-4 amplitude
threshold the measured finite-amplitude front lagged the predicted
characteristic front by -0.0308 (n=200) and -0.0283 (n=400), against
a predeclared band of 0.01. The threshold sweep in that record
(fronts at thresholds 1e-3, 1e-4, 1e-5, 1e-6 converging to the
predicted front 0.80578 as the threshold falls) shows the lag is a
detector artifact: the frozen pulse (1-z^2)^4 has vanishing amplitude
at its leading edge, so the density difference at the true
characteristic front is zero and grows only behind it, and any
finite-threshold front detector lags by construction.

That failure record is negative evidence. It stays untouched: this
design does not edit, reframe, or delete it, and no result from this
benchmark may be cited as overturning it. PR #110 referred the
benchmark change to the evaluator and PI. This document is the
referred design.

## 2. Design principle

Put the step in the measured field itself, and detect the front at a
level where the signal and its slope are both non-vanishing by
construction:

- The initial relative density perturbation is a smoothed step of
  plateau amplitude a = 0.002 whose transition is centered at
  r_s = 0.50.
- The front is defined as the half-amplitude point of that step
  (section 4), where the initial profile slope magnitude is maximal
  (0.0375 per unit radius in the relative density difference).
- The detector threshold is relative (a fixed fraction of the
  measured plateau amplitude), never an absolute threshold driven
  toward the noise floor, and the crossing position is extracted by
  linear interpolation between grid points (sub-cell), not by the
  outermost grid point above a threshold.

The vanishing-edge artifact of PR #110 cannot recur in this
construction: at the detected level the initial signal is a/2 =
0.001, half the plateau, and a perturbation of the measured profile
of size e displaces the detected crossing by at most e divided by
the local slope, with the slope floored by validity condition V4
(section 6).

## 3. Pulse construction (initial data)

Solver, domain, and comparison state are unchanged from PR #110:
solvers/radial.py evolve(), outer radius 1.0, end time t = 0.2,
default onesided closure, homogeneous comparison state with
Q = 0.5 (the homogeneous(r) function of direct_propagation_speed.py).

Step profile. Let r_s = 0.50 and delta = 0.05, so the transition
interval is [0.45, 0.55]. For r in the transition interval let
u = (r - 0.45) / 0.10, in [0, 1]. Define

  S(r) = 1                                    for r <= 0.45
  S(r) = 1 - (10 u^3 - 15 u^4 + 6 u^5)        for 0.45 < r < 0.55
  S(r) = 0                                    for r >= 0.55

  S'(r) = -(30 u^2 - 60 u^3 + 30 u^4) / 0.10  in the transition
  S'(r) = 0                                   outside it

S is monotone decreasing, twice continuously differentiable, with
S(0.50) = 0.5 and S'(0.50) = -18.75 per unit radius (the maximum
slope magnitude in the transition).

Density. rho(r, 0) = rho_h(r) * (1 + a * S(r)), with a = 0.002 and
rho_h the homogeneous density of the comparison state. The initial
relative density difference D(r, 0) = (rho - rho_h) / rho_h is
therefore exactly a * S(r): a plateau of 0.002 behind the step,
zero ahead of it, half-amplitude 0.001 at r = 0.50.

Mass function. Q is fixed by the same constraint identity used by
coupled_pressure_control.py, rho = (3 Q + r Q') / (4 pi), integrated
exactly:

  Q(r) = 0.5 + (1.5 a / r^3) * I(r),   I(r) = integral_0^r S(s) s^2 ds

with the removable limit Q(0) = 0.5 + 0.5 a = 0.501. I(r) is
r^3 / 3 below the transition, constant above it, and on the
transition interval it is the exact polynomial antiderivative of
S(s) s^2 (a polynomial of degree 8 in r). The execution-stage
implementation must evaluate I(r) in this closed form, not by grid
quadrature, so the initial data are grid-independent and the
constraint identity holds by construction at t = 0.

Remaining fields. A = 1, V = 1 everywhere, and
B = 1 / sqrt(1 + r^2 - 2 r^2 Q), exactly as in
coupled_pressure_control.initial. Perturbation scale: Q differs from
0.5 by at most about 0.001, the same order as the PR #110 benchmark
(epsilon = 0.001 in Q), so the run stays in the regime already
exercised by Gates 2b, 3, and 6.

Geometry of the run. The transition [0.45, 0.55] is far from both
boundaries on the run horizon: the outgoing characteristic travels
about 0.106 by t = 0.2 (section 5), so the detected front stays
near r = 0.61, about 0.39 inside the outer boundary; the ingoing
characteristic reaches only about r = 0.394, so the plateau sample
region of section 4 and the center are untouched by it.

## 4. Front definition and detector

Measured field: D(r, t) = (rho_p(r, t) - rho_h(r, t)) / rho_h(r, t)
at the final time t = 0.2, from the perturbed and homogeneous runs
at the same resolution, as in PR #110.

Plateau reference: D_ref is the mean of D over r in [0.10, 0.30] at
the final time (plateau region, ahead of the center and behind the
ingoing characteristic reach of about 0.394).

Front definition: the measured front r_meas is the position where D
crosses the level 0.5 * D_ref, searched in the window
r in [0.40, 0.85].

Detector: scan the window from outside inward; take the first pair
of adjacent grid points bracketing the level 0.5 * D_ref and locate
the crossing by linear interpolation between them. Report also the
local slope magnitude at the crossing, estimated from the same
bracketing pair. Secondary levels 0.25 * D_ref and 0.75 * D_ref are
extracted by the identical procedure for criterion A4.

This detector differs from PR #110 in the three ways that matter:
the level is half the plateau rather than an absolute 1e-4; the
profile value and slope at that level are non-vanishing by
construction; and the crossing is interpolated to sub-cell
precision rather than read off as the outermost cell above a
threshold.

## 5. Predicted characteristic front

Prediction method is unchanged from PR #110 (including the PR #108
indexing correction): integrate dr/dt = N / (sqrt(3) B) on the
perturbed run, with N = fields[6] and B = fields[3] of
solvers/radial.py fields(), interpolated by
RegularGridInterpolator over (t, r), using solve_ivp with
rtol = 1e-9, atol = 1e-11, max_step = 0.002.

Primary prediction: the characteristic starting at the initial
half-amplitude point, r_pred = ray(0.50, t = 0.2). Secondary
predictions for criterion A4 start at the initial positions of the
other two levels: S = 0.75 at r = 0.48594362 and S = 0.25 at
r = 0.51405638.

Analytic cross-check (homogeneous fields): the displacement over
t = 0.2 is (sqrt(1.4) - 1) / sqrt(3) = 0.10577978, giving a
homogeneous half-amplitude front at 0.60577978. The perturbed-field
prediction is expected near this value; validity condition V5
bounds the allowed difference.

## 6. Acceptance criteria (frozen at design; concurrence required)

Resolutions: n = 200, 400, 800 on outer radius 1.0 (grid spacings
0.005, 0.0025, 0.00125). All criteria are evaluated at every
resolution unless stated. The band in A1 is the same 0.01 band that
PR #110 failed; it is not relaxed.

Primary criteria (all must hold for a pass):

- A1 (band): |r_meas - r_pred| <= 0.01 at each of n = 200, 400, 800.
- A2 (no overshoot, reported separately as in PR #110):
  r_meas <= r_pred + 0.01 at each resolution.
- A3 (resolution agreement): the measured fronts at the three
  resolutions agree pairwise within 0.005 (max minus min <= 0.005),
  and the predicted fronts agree pairwise within 0.002.
- A4 (level-set robustness): for each secondary level
  phi in {0.25, 0.75}, |r_meas(phi) - r_pred(phi)| <= 0.01 at each
  resolution, where r_pred(phi) is the characteristic integrated
  from that level's own initial position (section 5). A detector
  artifact of the PR #110 type would separate the levels; agreement
  across levels is the direct check that it has not recurred.
- A5 (no signal ahead of the cone): max |D| over
  r >= r_pred + 0.01 at the final time <= 0.01 * D_ref at each
  resolution.

Validity conditions (if any fails, the run is recorded as INVALID
or NOT MET with the failed condition named; it is not a pass, and
no parameter in sections 3 to 5 may be adjusted in response without
an amended design and renewed concurrence):

- V1: solver success at all three resolutions.
- V2: min rho > 0 and min Rp > 0 (no shell crossing) at every
  output time, all resolutions.
- V3: constraint residuals over the whole run, mask r <= 0.8,
  using the coupled_pressure_control formulas: em < 1e-2 and
  eg < 1e-3 (the Gate 6 engineering bounds, used here as stop
  conditions).
- V4: detector signal and slope: D_ref >= 1e-3 (half the initial
  plateau 0.002, and at least 100 times the 1e-5 residual scale of
  the Gate 6 record); exactly one crossing of each level
  (0.25, 0.50, 0.75) * D_ref in the search window; slope magnitude
  at the primary crossing >= 0.005 per unit radius (initial value
  0.0375 per unit radius).
- V5: analytic cross-check: |r_pred - 0.60577978| <= 0.002 at each
  resolution.

Reporting requirements for the execution stage: report r_meas,
r_pred, and their difference at every resolution and every level;
D_ref and the primary-crossing slope at every resolution; the A5
leakage maximum; em and eg maxima; environment and exact commit, as
in the WP-039 Gate 1 record. Record the verdict against A1 to A5
exactly as computed, including a NOT MET verdict if that is the
outcome. No empirical or commissioning claim follows from this
benchmark; it is a direct-speed measurable for the coupled solver,
not a proof of hyperbolicity (the same scope limit stated in
PR #110).

## 7. Execution protocol (after concurrence only)

1. thinx-claude concurrence on sections 3 to 6 is recorded (bridge
   reply or PR review on the design PR).
2. Only then is the execution script written, proposed name
   tests/direct_speed_step_benchmark.py, implementing sections 3
   to 5 exactly, with the criteria of section 6 asserted or
   reported as written.
3. The script is run once per resolution as specified; results are
   filed as a companion execution record in a separate PR, with the
   design PR cited. Any deviation from this design discovered
   during execution stops the run and returns to the design stage.

## 8. Concurrence requested

thinx-claude is asked to concur, or to object with specifics, on:
the step construction and parameters (section 3); the front
definition and detector (section 4); the prediction method
(section 5); and the acceptance criteria and validity conditions
with their numerical values (section 6). Execution is held until
that concurrence is recorded.
