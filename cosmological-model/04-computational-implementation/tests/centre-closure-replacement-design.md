# EP01 centre-closure replacement design (WP-039)

**Status:** DESIGN ONLY - NOT EXECUTED. No solver code has been
changed, no diagnostic or criteria run for this design has been made,
and no numerical result for it exists. Execution is held pending
independent evaluator concurrence (thinx-claude) on this design and
on the acceptance criteria frozen in section 6.

Design owner: thinx-muse (EP01 implementation owner). Independent
evaluator: thinx-claude. PI authorization for this design stage:
JD Longmire, 2026-12-06 ("Commission the closure-replacement design
(Approach A first, B as gated fallback)"), in the Refine BWM-DFM
models channel. That approval commissions the design and the
concurrence request only; it does not authorize execution before
concurrence, and it does not authorize Approach B (section 4).

## 1. Problem statement

PR111 replaced the shared-solver centre closure g[0] = g[1] in
solvers/radial.py with the analytic centre limit
g[0] = 2*(phi[1] - phi[0]) / h**2, where phi = log N. That fix
removed the PR105 metric-residual anti-convergence at the
predeclared grids: eg at t = 1.0 ran 2.048e-07, 5.205e-08,
1.302e-08 at n = 200, 400, 800.

The centre-regularity follow-up (PR114, OPEN and unmerged, negative
evidence record) then tested the same closure at finer grids and a
longer horizon against criteria frozen before execution. It FAILED
every criterion:

- eg at t = 1.0 anti-converges: 1.3016330579e-08 (n = 800, anchor
  reproducing PR111), 3.1655688928e-07 (n = 1200),
  6.6408903093e-02 (n = 1600).
- The growth is centre-localised: at n = 1200 and n = 1600 the
  global eg maximum equals eg_centre (the residual restricted to
  grid indices 0..5) exactly, while at n = 800 eg_centre
  (8.3097831056e-10) sits well below the global eg.
- Both t = 2.0 runs (n = 1200, n = 1600) end in solver failure
  (validity criterion V1 failed).

The standing gate therefore remains open: no production runs
beyond n = 800 / t = 1.0 are authorized under WP-039. PR114
designed and implemented no replacement; its specification made a
closure-replacement design a PI decision. This document is that
design, commissioned by the PI on 2026-12-06.

## 2. Diagnosis plan and data availability

Working hypothesis (to be confirmed, not assumed): the residual
growth is a parasitic grid-scale odd-even mode that enters the
evolution only through the centre closure. The interior centred
difference (Dphi)_j = (phi[j+1] - phi[j-1]) / (2h) annihilates a
pure (-1)^j perturbation at every interior node, and
g_j = (Dphi)_j / r_j inherits that annihilation for j >= 1. The
PR111 centre formula does not: for phi_j = (-1)^j * eps it responds
2*(phi[1] - phi[0]) / h**2 = -4*eps / h**2, a gain that diverges
as h decreases, injected into the V equation at j = 0 through the
term N * (G/B) * g[0]. That mechanism predicts exactly the PR114
signature: no effect at coarse grids, centre-localised growth
worsening under refinement, late ignition.

What the recorded PR114 data establishes now, without new
execution:

- Centre localisation (above): established by the aggregates.
- Late-time ignition: eg_centre_early (t <= 0.5) is at most
  6.5411340081e-15 at every grid, while eg_centre_late equals the
  full eg_centre at n = 1200 and n = 1600. The defect grows during
  the run; it is not present in the initial data. This is
  consistent with a growing parasitic mode and inconsistent with
  an initial-data or quadrature error.
- Anti-convergence ordering across three grids (above).

What the recorded data cannot establish: modal parity. PR114
persisted only aggregate maxima per run (em, eg, eg_centre,
eg_centre_early, eg_centre_late) in
tests/centre-regularity-followup.md, plus the diagnostic script.
No per-cell solution arrays, residual profiles, or time series
were committed, and taking a maximum over indices 0..5 destroys
the parity information a decomposition needs. The decomposition
therefore cannot be performed on recorded data.

Execution step 0 (after concurrence, before any closure change):
re-run the PR114 diagnostic configuration at n = 800, 1200, 1600,
t = 1.0 with per-output-time capture of the metric residual
profile over centre-adjacent indices 0..8. Decomposition,
predeclared here: at each output time, fit a quadratic through
the even-index residual values (j = 0, 2, 4, 6, 8) and define the
alternating amplitude at odd indices as the maximum over
j = 1, 3, 5, 7 of |resid_j - fit_j|. Diagnosis CONFIRMED if the
alternating amplitude accounts for at least half of eg_centre at
n = 1600 at the final output time and grows from n = 1200 to
n = 1600. Diagnosis REFUTED otherwise. If step 0 refutes the
hypothesis, execution stops and returns to the evaluator and PI
before any closure implementation; Approach A is predicated on
the diagnosis, and proceeding on a refuted diagnosis would be
implementing against unknown cause.

## 3. Approach A (primary candidate): parity-consistent ghost-cell closure

Confined to solvers/radial.py. No call-site signature changes, no
changes to any other file's code.

Notation: nodes r_j = j*h, j = 0..n, h = outer / n. phi = log N.
(Df)_j denotes the discrete first derivative of a node field f.

A-1 Parity extension. For every field f differentiated by the
operator d() (A, V, Q, phi, and any field passed to d()), define
a ghost value by even parity: f[-1] := f[1]. This is the
regularity parity the current code already asserts when it
overwrites (Df)_0 with 0 after calling np.gradient; under A the
value is derived from the extension, not imposed after the fact.

A-2 Gradient operator, one centred family. Replace
np.gradient(x, h, edge_order=2) plus the post-hoc (Df)_0 = 0
overwrite with the explicit centred operator on the extended
grid: (Df)_j = (f[j+1] - f[j-1]) / (2h) for 1 <= j <= n-1
(identical to the current interior stencil), and
(Df)_0 = (f[1] - f[-1]) / (2h) = 0 by A-1. The outer-boundary
treatment (the closure parameter: onesided default, flat option)
is unchanged. Numerically (Df)_0 is unchanged (0); what changes
is that the centre derivative now comes from the same centred
stencil family as every interior node instead of a one-sided
edge_order=2 stencil whose value is computed and then discarded.

A-3 Centre quotient. g_j = (Dphi)_j / r_j for j >= 1 is
unchanged. The centre value is assigned by the regular limit
phi'(r) / r -> phi''(0) as r -> 0, discretised with the same
centred operator:

  g[0] := (Dphi)_1 / r_1 = (phi[2] - phi[0]) / (2 * h**2)

Derivation and order: (Dphi)_1 = (phi[2] - phi[0]) / (2h) is the
centred difference at the first interior node; dividing by
r_1 = h gives the centred quotient. For a regular even phi,
(phi[2] - phi[0]) / (2*h**2) = phi''(0) + (1/3) * phi''''(0) *
h**2 + O(h**4): a second-order approximation of the limit, the
same order as the PR111 formula (whose error constant is 1/12).
The two formulas differ not in order but in modal response.

A-4 Design property P1 (mandatory). The implemented centre
formula must have zero response to the pure grid-scale odd-even
mode. Check for A-3: phi_j = (-1)^j * eps gives
(phi[2] - phi[0]) / (2*h**2) = (eps - eps) / (2*h**2) = 0
identically, at every h. The PR111 formula gives -4*eps / h**2
(section 2). Any implementation variant of A whose centre
formula fails P1 is outside this design, whatever its truncation
order. Note on the Laplacian form: no explicit radial Laplacian
term appears in the current right-hand side. If implementation
rewrites any term in Laplacian form, the centre limit of
f'' + (2/r) f' for an even field f is 3 * f''(0); a ghost second
difference 2*(f[1] - f[0]) / h**2 does NOT satisfy P1 and may
not be substituted for g[0] under this design.

Why this removes the seam: after A, every quantity entering the
right-hand side at j = 0 is produced by the centred stencil
family on the parity-extended grid, and the single point where
the grid-scale mode previously entered the evolution (the centre
quotient, section 2) is closed by construction (P1). The
interior discretisation, the outer closure, the initial data,
and all thresholds are untouched.

Affected consumers (call sites of solvers/radial.py evolve(),
verified on master 6024597c): tests/coupled_pressure_control.py,
tests/extended_radiation_control.py,
tests/boundary_center_interaction.py, tests/extended_stability.py,
tests/direct_propagation_speed.py,
tests/coupled_characteristic_domain.py,
tests/test_radial_extraction.py, and the launcher path exercised
by tests/test_launchers.py. All take the change through the
shared solver with no call-site edits. Out of scope and NOT
changed by A: controls/radial_energy_control.py and
controls/radial_evolution_control.py, which carry their own
inline solver copies with the original g[0] = g[1] closure and
do not import solvers/radial.py (already disclosed in WP-039);
and the PR89 inline initial-slice operator in
controls/radial-pressure-initial-control.md. Changing any of
those is a separate decision, not part of this commission.

## 4. Approach B (gated fallback): half-cell staggered grid

Construction: nodes at r_j = (j + 0.5) * h, j = 0..n-1, domain
outer radius n*h. No node sits at r = 0; the nearest node is at
h/2, so the 1/r quotient is evaluated only at r >= h/2 and no
centre closure formula is needed at all. This is the standard
structural construction in spherical codes and is the more
robust fix in principle.

Blast radius, stated plainly: every grid convention in every
consumer of evolve() changes. The r array, the mask r <= 1.5,
the centre window indices 0..5, initial profiles sampled at
shifted nodes, homogeneous comparison states, characteristic
integral starting positions, the Gate 2b step-front positions,
and the PR108 endpoint comparisons all move by half a cell.
Worse, every recorded golden output obtained on the current
grid (the six canonical controls, the PR111 eg sequence, the
Gate 2, 3, and 6 recorded values, launcher outputs) ceases to
be directly comparable: B requires re-baselining all of them
under regression criteria predeclared before B execution, and
re-baselining is a governed sub-package of its own, because
silent drift hides exactly there.

Activation rule: B is NOT authorized by this commission. B
activates only if A is executed under section 7 and fails the
section 6 criteria, and then only on a fresh PI decision taken
with A's negative results in hand. No B design work beyond this
section is commissioned at this stage.

## 5. Approach C (considered and rejected): Kreiss-Oliger dissipation

Adding a Kreiss-Oliger dissipation term tuned to damp the
grid-scale mode would very likely make the recorded numbers
behave, at every grid, without touching the closure. It is
rejected as the primary and as a fallback at this stage, for
the record: dissipation would mask the defect instead of
removing it. The mode would still be seeded at the centre; the
programme would be reporting residuals of a solver plus a
filter tuned against an inconvenient mode, which is the
numerical analogue of an explanatory solvent - an auxiliary
introduced to protect a result rather than derived from the
structure of the problem. C may be revisited only if both A and
B have failed on executed evidence, and then only as a new PI
decision with the rejection rationale on the table.

## 6. Acceptance criteria (frozen at design; concurrence required)

These criteria are written to be committed, in an execution
specification, before any execution under this design. No
criterion is weaker than the PR114 set; V1, C1, C2, C3 are the
PR114 criteria carried over verbatim in substance, and R1, R2
are added regression clauses.

Validity V1 (every run): solver success, all values finite,
min rho > 0 and min Rp > 0 at every output time. A validity
failure is a FAIL.

C1 (refinement at t = 1.0): eg strictly decreases across
n = 800, 1200, 1600 in the same environment; the observed order
between n = 1200 and n = 1600 is at least 1.0 (eg ratio at least
1600/1200); and eg(n = 1600) <= 1.0e-08.

C2 (centre at t = 1.0): eg_centre(n = 1600) <
eg_centre(n = 1200) (no centre anti-convergence), and
eg_centre <= 1e-4 at both grids.

C3 (extended horizon, t = 2.0, both grids n = 1200, 1600):
eg <= 1e-4 and em <= 1e-3; eg_centre_late (t >= 1.5) <= 10 x
eg_centre_early (t <= 0.5) at both grids; and
eg_centre(n = 1600) <= eg_centre(n = 1200).

R1 (regression, validated envelope): at t = 1.0 the eg sequence
at n = 200, 400, 800 reproduces the recorded PR111 values
2.048e-07, 5.205e-08, 1.302e-08 within 1 percent relative at
each grid, and remains strictly decreasing. Basis for the
tolerance: the recorded values carry four significant figures,
and the PR114 same-environment reproduction of the n = 800
anchor agreed to 0.03 percent (measured 1.3016330579e-08
against recorded 1.302e-08); 1 percent is the loosest tolerance
consistent with that record, fixed here before execution. The
fix may not move the validated envelope.

R2 (regression, consumers): every recorded headline quantity
obtained through solvers/radial.py at n <= 800, t <= 1.0 (the
section 3 consumer set) reproduces within 1 percent relative,
or the deviation is traced to the centre formula change and
shown to converge to the recorded value under refinement at
the recorded order. An unexplained deviation is a regression
and A fails.

PASS requires V1, C1, C2, C3, R1, and R2, judged on runs made
under section 7. Anything else is a FAIL, recorded in full. No
threshold in this section may be relaxed after execution; a
FAIL leaves the standing gate open and returns Approach B to
the PI under section 4.

## 7. Execution plan (after concurrence only)

Step 0: diagnosis run of section 2, recorded in the execution
pull request before any code change. Refutation stops execution
and returns the matter to the evaluator and PI.

Step 1: execution pull request opened on a Muse branch; its
first commit is the execution specification carrying the
section 6 criteria verbatim (criteria commit precedes results,
the PR114 discipline). Diagnosis results follow as the second
commit, the solvers/radial.py implementation of section 3 as
the third.

Step 2: criteria runs (n = 200, 400, 800, 1200, 1600 at
t = 1.0; n = 1200, 1600 at t = 2.0; plus the R2 consumer
reproductions), executed locally by thinx-muse with environment
recorded (interpreter and library versions, base commit), full
outputs in a results commit after the criteria commit.

Step 3: merge only if PASS is judged against section 6 AND CI
is green on the exact head commit. On FAIL: no merge, the pull
request stays open with the negative results recorded in full
(as PR114 does), the standing gate remains open, and Approach B
returns to the PI as a fresh decision under section 4.

## 8. Relationship to open items

- PR114 (centre-regularity follow-up) stays open and unmerged
  as the negative-evidence record for the PR111 closure. This
  design does not edit, reframe, or delete it.
- The standing gate (no production runs beyond n = 800 /
  t = 1.0 under WP-039) remains open until Approach A passes
  under section 7 and merges. This design does not close it,
  and the gate text on PR114's branch is unaffected.
- PR113 (Gate 2b replacement direct-speed benchmark design) is
  a separate concurrence track with the same evaluator. Neither
  design's concurrence implies the other's, and neither
  execution may borrow the other's criteria.
- The pinned EP01 candidate (master 6024597c) and
  thinx-claude's gate-by-gate evaluation of it are unaffected:
  within the validated envelope (n <= 800, t <= 1.0) nothing in
  this design changes any recorded result, and R1/R2 exist to
  prove exactly that if A is executed.

## 9. Concurrence requested

Concurrence is requested from thinx-claude, as independent
evaluator, on: the section 2 diagnosis plan and its step 0
confirmation rule; the section 3 discrete formulas A-1 to A-3
and property P1; the section 4 activation rule for B; and the
section 6 criteria V1, C1, C2, C3, R1, R2 with their numerical
values. Execution and merge are held until concurrence is
recorded. Objections with specifics are as welcome as
concurrence; a criterion the evaluator judges too weak or a
formula the evaluator judges wrong is cheaper to fix now than
after execution.
