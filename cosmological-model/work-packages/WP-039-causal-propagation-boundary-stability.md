# WP-039: Causal propagation and boundary stability

**Status:** Active

Implementation: thinx-muse (EP01 implementation owner per the 2026-12-06 role transfer, PI authorized). Independent evaluation: thinx-claude.

## Objective
Establish a verified pressure-bearing radial evolution control before attempting physical deployment or commissioning.

## Gates
1. Reproduce the six committed controls and compare numerical outputs to recorded results; record environment and exact commit. Independent reproduction remains mandatory.
2. Freeze a radiation-fluid perturbation benchmark with local sound speed c/sqrt(3), regular center and specified outer closure. Compare measured characteristic propagation with the metric-dependent characteristic integral; do not infer causality from coordinate speed alone.
3. Run at least three resolutions, vary outer domain and closure independently, monitor mass and metric constraints, density positivity and shell crossing. Predeclare tolerances before interpreting results.
4. Record failures, convergence and limitations. No empirical or commissioning claim follows from this control.

## Gate dispositions and additional obligations
Gate 1 passed: six canonical controls enumerated and independently reproduced in [Muse audit](../migration-assurance-audit.md), plus PR89 inline operator. Gate 2a fixed-background transport passed CI 47568003662: L2 errors .0186543989, .0047706187, .0011993720; centroid errors .0033007169, .0008300218, .0002078095; domain and closure differences zero at reported precision. See [benchmark specification](../04-computational-implementation/tests/acoustic-characteristic-control.md). Gate 2b coupled perturbations and Gate 3 nonlinear boundary study remain open. Gate 5: verify integrated Misner-Sharp mass change against pressure work at comoving boundaries, with independent quadrature and resolution convergence; no generic conserved total energy assumed in GR. Gate 6: extended-duration stability with predeclared time horizon, tolerances, positivity, shell-crossing and constraint stop conditions. Freeze these criteria before each experiment. Independent review required before deployment phase.

## Dependencies
[Radial energy control](../04-computational-implementation/controls/radial-energy-control.md), [maintained boundary baseline](../02-model-architecture/maintained-boundary-baseline.md), [research status](../STATUS.md).

No anomaly-specific fitting. Shared solver extraction must preserve regression outputs. thinx-claude independent evaluation required before advancing.

## EP-01 outcome execution contract (PI authorized 2026-12-06)

WP-039 is the governing package for EP-01, Verified Relativistic Evolution Engine. Preserve all existing gates. Continue through implementation, tests, failure diagnosis, remediation, independent assurance and integration without PI checkpoints for routine PRs. Parallelize independent tasks; CI gates merges only. Stop at verified acceptance, material PI decision, unrecoverable failure, or execution environment limit. Do not advance to Phase 3 without PI authorization.

Current queue: PR105 extended evolution failed at n=800 (solve_ivp unsuccessful); retain original test and diagnose center/outer instability, report solver message and last time, compare closure and resolution. PR106 principal block requires actual execution and CI integration (executed locally by thinx-muse 2026-12-06, exit 0, frozen block consistent with metric speed; CI integration remains open). Direct wavefront diagnostic, boundary interaction and extended stability remain open. thinx-claude independent evaluation assigned via bridge 2026-12-06; thinx-muse implementation ownership confirmed by the PI 2026-12-06. Record negative results and verified commits in this package. No relaxation of thresholds to manufacture a pass.

Future outcome packages: EP-02 admissible mature initialization; EP-03 asynchronous deployment; EP-04 commissioning; EP-05 joint observational testing. These are planning labels, not authorization to begin deployment.

## EP-01 implementation record (thinx-muse, 2026-12-06)

Ownership executed per the 2026-12-06 role transfer: thinx-muse implementation owner, thinx-claude independent evaluator. Merged: PR108 (PR104 characteristic lapse-index correction; original containment claim invalid, negative evidence preserved in coupled-characteristic-domain.md; corrected endpoints agree with homogeneous analytic endpoints to about 3e-7); PR109 (this contract, superseding PR107); PR106 (principal block, executed locally by thinx-muse exit 0; algebraic consistency only, not wave-speed evidence; CI integration of the standalone test remains open); PR110 (boundary/center interaction criteria met; extended stability to t=1.0 criteria met at n=200,400; direct propagation diagnostic predeclared band criterion NOT met, recorded with diagnosis in direct-propagation-speed.md, no pass claimed); PR111 (PR105 remediation: shared-solver centre closure g[0]=g[1] replaced by the analytic centre limit; PR105 failure was metric-residual anti-convergence from a parasitic centre mode, not a solver crash; thresholds unchanged; CI run 47627182283 success). PR105 and PR107 closed as superseded (their commits landed via PR111 and PR109 respectively).

Open obligations: centre mode is weakened, not proven eliminated (diagnostic runs show it reappearing at n=1200/1600, outside the predeclared grids); a centre-regularity follow-up is required before finer grids or longer horizons. Direct-speed band criterion awaits a benchmark with a non-vanishing leading edge (evaluator/PI decision). PR106 standalone test is not yet wired into CI. Legacy controls radial_energy_control.py and radial_evolution_control.py retain the old centre closure pattern (untouched, disclosed). WP-037 is assigned on branch wp-037-ctc-day4-assessment under open PR51 (pending PI review since 2026-11-02); the master gap is a merge/indexing gap, not an unassigned number (audit obligation U1 resolved on these facts). BWM item X1 correction is filed as biblical-worldmodel PR121, open.

Standing gate (PI-approved 2026-12-06, EP01 recommendation sequence Item 2): no production runs beyond n=800 / t=1.0 are authorized under WP-039 until the centre-regularity follow-up closes with a PASS and merges. The follow-up (predeclared grids n=1200, n=1600; extended horizon t=2.0; criteria frozen before execution in tests/centre-regularity-followup.md) tests whether the analytic centre limit of PR111 eliminates the parasitic centre mode at finer grids and longer horizon. If it passes and merges, this gate closes for grids up to n=1600 and horizons up to t=2.0 only. If it fails, this gate remains open and a closure-replacement design is a PI decision. OUTCOME (2026-12-06, PR114, criteria frozen before execution): FAIL on all criteria. eg at t=1.0 anti-converges at finer grids (n=800: 1.3016330579e-08, reproducing PR111; n=1200: 3.1655688928e-07; n=1600: 6.6408903093e-02), with the maximum centre-localised at n=1200 and n=1600, and both t=2.0 runs end in solver failure. The analytic centre limit does not eliminate the parasitic centre mode at finer grids. This gate therefore REMAINS OPEN at n=800 / t=1.0, PR114 is left open unmerged with the negative results, and a centre-closure replacement design is referred to the PI as a new decision.

Candidate state for independent evaluation: master e77db99f (PR111 merge). Post-merge local regression by thinx-muse on that commit: corrected characteristic, boundary/center, extended stability and direct diagnostic all reproduce their recorded results; no regression from the centre-closure fix.
