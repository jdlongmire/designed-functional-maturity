# WP-039 centre-regularity follow-up: specification and predeclared criteria

Status: criteria frozen at first commit of this pull request, before any
follow-up execution results existed in the pull request. Results are
recorded in a later commit.

## Authority and approval

PI-approved Item 2 of the EP01 recommendation sequence. Processing of the
cloned DFM repository and local execution of its solver code under the
system execution-risk check was explicitly approved by JD Longmire (PI)
in the "Refine BWM-DFM models" side chat, 2026-12-06 03:53 CT, in these
words: "Approve processing the cloned DFM repo despite the risk check,
and run the centre-regularity follow-up".

## Background

PR111 (superseding PR105) replaced the shared-solver centre closure
g[0]=g[1] in solvers/radial.py with the analytic centre limit
g[0]=2*(phi[1]-phi[0])/h**2. The PR105 failure was metric-residual
anti-convergence from a parasitic centre mode seeded by the old closure:
eg ran 8.64e-07, 4.00e-07, 1.345e-05 at n = 200, 400, 800. After the fix,
eg at t = 1 ran 2.048e-07, 5.205e-08, 1.302e-08 at n = 200, 400, 800.
Disclosed limit recorded in WP-039: the centre mode is weakened, not
proven eliminated; diagnostic runs showed it reappearing at n = 1200 and
n = 1600, outside the predeclared grids. WP-039 states that a
centre-regularity follow-up is required before finer grids or longer
horizons.

## Question

One question only: is the parasitic centre mode eliminated by the
analytic centre limit at finer resolutions and a longer horizon, or does
the centre closure need replacement? No replacement closure is designed
or implemented in this follow-up; a failure makes that a new PI decision.

## Runs

Diagnostic script: tests/centre_regular_followup.py. It mirrors
tests/extended_radiation_control.py for the global quantities (same
initial profile from coupled_pressure_control.initial, outer = 2, mask
r <= 1.5, same em and eg definitions) and additionally restricts the
metric residual eg to grid indices 0..5 (centre-adjacent cells).

- Reference anchor, t = 1.0: n = 800 (same-environment reproduction of
  the PR111 value eg = 1.302e-08).
- Refinement, t = 1.0: n = 1200, n = 1600.
- Extended horizon, t = 2.0: n = 1200, n = 1600. The horizon t = 2.0
  doubles the longest horizon at which this control has been run
  (t = 1.0 in PR105/PR111 and in Gate 6 extended stability).

## Predeclared criteria

Validity V1 (every run): solver success, all values finite, min rho > 0
and min Rp > 0 at every output time. A validity failure is a FAIL.

C1 (refinement at t = 1.0): eg strictly decreases across n = 800, 1200,
1600 in the same environment; the observed order between n = 1200 and
n = 1600 is at least 1.0 (eg ratio at least 1600/1200); and
eg(n = 1600) <= 1.0e-08.

C2 (centre at t = 1.0): eg_centre(n = 1600) < eg_centre(n = 1200) (no
centre anti-convergence), and eg_centre <= 1e-4 at both grids (the PR105
global eg threshold applied at the centre).

C3 (extended horizon, t = 2.0, both grids): eg <= 1e-4 and em <= 1e-3
(the PR105 thresholds); eg_centre_late (t >= 1.5) <= 10 x
eg_centre_early (t <= 0.5) at both grids (no late centre ignition by an
order of magnitude); and eg_centre(n = 1600) <= eg_centre(n = 1200).

PASS requires V1 and C1 and C2 and C3. Anything else is a FAIL, recorded
in full. No threshold in this specification may be relaxed after
execution; a FAIL leaves the standing gate (below) open.

## Standing gate

Until this follow-up closes with a PASS and merges, no production runs
beyond n = 800 / t = 1.0 are authorized under WP-039. If this follow-up
passes and merges, the gate record in WP-039 closes for grids up to
n = 1600 and horizons up to t = 2.0 only; finer grids or longer horizons
require a further follow-up. If it fails, the gate remains open at
n = 800 / t = 1.0 and a closure-replacement design becomes a PI
decision.

## Results

Recorded in the results commit of this pull request. (Placeholder at
criteria freeze.)
