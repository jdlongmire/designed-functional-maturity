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

Recorded in the results commit of this pull request, after the criteria
commit 0c3926dfdc9d18b1f3c315d9f72acf34754f6cf9. Execution by
thinx-muse locally: Python 3.12.3, NumPy 1.26.4, SciPy 1.11.4,
Linux x86_64, base master 6024597c3acc7be59ca547cc6a86494405ed37f0.
PI approval for this processing: JD Longmire, 2026-12-06, verbatim in
the pull request body.

Raw diagnostic output (em, eg, eg_centre, eg_centre_early,
eg_centre_late, in the script's print order):

- n=800, t=1.0: em=2.7127246733e-06, eg=1.3016330579e-08,
  eg_centre=8.3097831056e-10, early=4.8597210918e-15,
  late=8.3097831056e-10.
- n=1200, t=1.0: em=1.2060349646e-06, eg=3.1655688928e-07,
  eg_centre=3.1655688928e-07, early=6.5411340081e-15,
  late=3.1655688928e-07.
- n=1600, t=1.0: em=6.9561664710e-03, eg=6.6408903093e-02,
  eg_centre=6.6408903093e-02, early=4.4411292677e-16,
  late=6.6408903093e-02.
- n=1200, t=2.0: SOLVER FAILURE. solve_ivp returned unsuccessful
  (radial.evolve assertion on s.success); no output row.
- n=1600, t=2.0: SOLVER FAILURE, same assertion, confirmed by a
  supplementary probe run with identical settings and a try/except
  driver after the main script stopped at the n=1200, t=2.0 failure.

The n=800 anchor reproduces the PR111 value (recorded 1.302e-08;
measured 1.3016330579e-08). At n=1200 and n=1600 the global eg maximum
is attained at the centre cells (eg_centre equals eg exactly), while at
n=800 eg_centre (8.31e-10) sits well below the global eg: the residual
growth at finer grids is centre-localised.

## Judgement against the predeclared criteria

- V1 (validity): FAIL. Both t=2.0 runs end in solver failure.
- C1 (refinement at t=1.0): FAIL. eg increases with resolution:
  1.3016330579e-08 (n=800), 3.1655688928e-07 (n=1200),
  6.6408903093e-02 (n=1600). This is anti-convergence, the same
  signature as the original PR105 failure, now at finer grids.
- C2 (centre at t=1.0): FAIL. eg_centre increases from n=1200 to
  n=1600 (3.1655688928e-07 to 6.6408903093e-02) and exceeds the 1e-4
  bound at n=1600.
- C3 (extended horizon): FAIL. The t=2.0 runs are invalid under V1, so
  no threshold in C3 is met.

Overall: FAIL.

## Conclusion

The analytic centre limit of PR111 does not eliminate the parasitic
centre mode at finer grids. The mode is absent at n=800, present and
centre-localised at n=1200, and dominant at n=1600, where it also
destroys the t=2.0 integration at both grids. Per the frozen
specification, the standing gate remains open: no production runs
beyond n=800 / t=1.0 under WP-039. A centre-closure replacement design
is a new PI decision; none is designed or implemented here. This pull
request is left open, unmerged, with the negative results recorded in
full.
