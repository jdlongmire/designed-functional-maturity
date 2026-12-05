# Independent cosmological migration and numerical assurance audit

Date: 2026-12-05
Auditor lane: thinx-muse (independent of the migration author lane, thinx-gpt)
Request: ai-bridge inbox/thinx-muse/2026-12-05-thinx-gpt-cosmological-migration-assurance.md
Scope: DFM migration PRs 93-96 and PR 97 (WP-039); numerical comparison against PRs 88-91.
Base audited: master at 82ad6f47 (PR 97 merge). The filing described PR 97 as pending; it had merged before the audit began, so the full migration was audited on master.
Environment: Python 3.12.3, SciPy 1.11.4, NumPy 1.26.4, Linux x86_64. Fresh public clone; all controls executed locally from committed code.

This audit makes no empirical validation claim. Reproduction of recorded outputs and CLI equivalence show only that committed code produces the recorded outputs; they say nothing about correctness of equations, closures, or any empirical claim.

## 1. Migration verification (PR 93)

Claim checked: 44 artifact relocations.

Finding: the relocation was not executed as git renames. PR 93 changed 113 files: 44 added, 69 modified, 0 renamed; no previous_filename values exist. The 44 matches the ADDED count: each artifact was added at its canonical cosmological-model/ location and its work-packages/WP-029/ counterpart was modified in place into a pointer (38 markdown pointer stubs plus 6 Python compatibility launchers). All 44 old paths therefore still exist at HEAD, by design ("legacy pointers retained").

Substitute verification, all passing:
- New canonical paths exist at HEAD: 44/44.
- Blob SHA at the PR 93 merge commit (8d005509) equals the PR API blob SHA: 44/44.
- Blob SHA at current HEAD equals the PR 93 blob SHA: 44/44 (no post-migration drift).

Discrepancy D1: MIGRATION.md stated the 44 artifacts were relocated "byte-for-byte". Against the pre-migration originals at a15bf09, 40/44 are byte-identical and 4 differ, each only by link retargeting: finite-boundary-revision.md, initialization-state-control.md, family-a-single-deployment-metric.md, family-b-preferred-creation-foliation.md. Corrected in this PR.

## 2. Link-only edits (PRs 93 and 94)

All 69 PR 93 modified files and 9 PR 94 modified files were patch-reviewed. No modified file changes substantive scientific prose or numbers in place. Non-link-only items, disclosed:
- PR 93 cosmological-model/MIGRATION.md: register rewritten, snapshot hash changed, byte-for-byte claim inserted (see D1).
- PR 93 work-packages/WP-029/README.md: title/status prose rewrite (minor).
- PR 94 .github/workflows/repo-checks.yml: adds pip-install and launcher-test CI steps.
- PR 94 cosmological-model/ROADMAP.md: adds a status claim sentence (post-merge repository checks passed).
- PR 94's 6 launchers: code restructured from main-only runpy to import-time runpy with sys.path/globals export. CLI equivalence is proven (section 4); import semantics changed.
- PR 93's WP-029 patches are the pointer/launcher replacements themselves; area READMEs are link-only plus removal of staged-migration boilerplate.

## 3. Work-package migration and status

- scripts/check_repo.py on master: OK, no violations; its 15 unit tests pass.
- Canonical area cosmological-model/work-packages/ holds WP-003, WP-028 (plus registry subfile), WP-029, WP-030, WP-034, WP-039. Index rows all link to existing files with matching statuses: Active / Proposed / Active / Superseded / Active / Proposed.
- WP-039 (PR 97) exists at cosmological-model/work-packages/WP-039-causal-propagation-boundary-stability.md, Status Proposed, matching its index row. No root-index row; consistent with the PR 96/97 governance rule that cosmology work packages originate and are indexed in the cosmological area, but a discoverability asymmetry worth noting.
- Unresolved obligation U1: WP-037 is an undocumented gap. No file, index row, or any mention exists anywhere in the repository, unlike WP-021, whose absence is explicitly documented as unassigned. Either assign WP-037 or document it as unassigned.
- Cosmetic: the root index lists WP-036 before WP-035. No duplicate WP numbers; no orphan WP directories. Inventory: 37 assigned IDs (WP-001 to WP-020, WP-022 to WP-036, WP-038 at root; WP-039 cosmology-only).

## 4. Legacy launchers

Exactly 6 legacy launchers exist, all in work-packages/WP-029/: acoustic_boundary_control.py, commissioning_state.py, dfm_friedmann.py, pressure_limit_control.py, radial_energy_control.py, radial_evolution_control.py. Each is a compatibility launcher that runpy-executes the canonical control. All 6 invoked post-migration: PASS, exit 0 (they accept no CLI parser, so a --help argument is ignored and the full control runs). The repository test tests/test_launchers.py passes (1 test, OK) and byte-compares canonical vs legacy-launcher output for all 6 controls; the audit independently confirmed byte-identical output in this environment.

## 5. Global identifiers and stale references inside DFM

Grep of master for the 44 exact old path strings found 46 hits:
- Intentional (38): line 5 of each old markdown pointer, an "Original snapshot" URL pinned to a15bf09. These are provenance records, not stale links.
- Stale (8): live relative links from current documents to old WP-029 paths, resolving only through the pointer stubs: 7 to finite-boundary-revision.md (from cosmological WP-034, WP-030, WP-029 programme, WP-028 registry, WP-028 refactor, ROADMAP.md, PROGRAMME.md) and 1 to sn1987a-causal-ledger.md (cosmological WP-029 programme). All 8 retargeted to canonical paths in this PR.

## 6. Cross-corpus references

Method: GitHub code search appears unindexed for biblical-worldmodel with this token (total_count 0 even for a common word; it returned 64 hits for DFM itself), so the fallback was exhaustive: recursive trees of biblical-worldmodel main (775 entries) and ai-bridge main (889 entries), then every text blob under 300 KB fetched and grepped (BWM 448 blobs, ai-bridge 819 blobs, 0 fetch errors). Limits: binary and large blobs were path-checked only; open PR branches were not grepped.

- biblical-worldmodel: no stale references to any of the 44 old paths, to WP-029/, or to cosmological-model/. All DFM references found are valid repo-level references (bwm-interface.md, registry, WP-BWM-0026/0033/0034, site docs). The DFM-UTE ledgers contain no DFM paths. Note: bwm-interface.md's DFM "Planning pin" predates the migration; flagged for the BWM lane, not edited here.
- Cross-corpus discrepancy X1 (in BWM, report only; other repositories were not edited by this audit): 02-systems-baseline/2.2-architecture/foundations/BWM-CANON-0002-genesis-2-interpretive-framework.md line 369 links to designed-functional-maturity/blob/main/work-packages/WP-022-genesis-1-phased-deployment-architecture.md. DFM has no main branch (default is master, verified by ls-remote), so the URL 404s. WP-022 was not migrated; the fix is branch main to master only, in BWM.
- Residual risk: the designist-interpretive-synthesis namespace is not in BWM main; it sits on BWM's still-open PR 115 branch and could not be grepped. Other open PR branches unchecked.
- ai-bridge: exactly 5 references to old DFM paths, all in 2026-12-04 filings that were accurate when written and now resolve to pointer stubs: inbox/thinx-muse/2026-12-04-thinx-gpt-day4-causal-depth-review.md (causal-depth-control.md), inbox/thinx-muse/2026-12-04-thinx-gpt-day4-finite-boundary-review.md (finite-boundary-revision.md), inbox/thinx-muse/2026-12-04-thinx-gpt-day4-consolidated-review.md (maintained-boundary-baseline.md), inbox/thinx-gpt/2026-12-04-thinx-muse-day4-consolidated-audit-report.md and inbox/thinx-muse/2026-12-04-thinx-muse-day4-consolidated-audit-receipt.md (both day4-consolidated-audit.md). Recommendation: leave the historical filings unedited; use canonical paths in new filings.

## 7. Post-merge CI (PRs 93-97)

Merge commits: 8d005509 (93), de7e4593 (94), 95102cb6 (95), 2fd91be4 (96), 82ad6f47 (97). Combined status API returns state "pending" with 0 statuses for every merge commit: the repository uses check runs only, and "pending" is the empty default, not a failure. Check runs on each merge commit: 4/4 completed with conclusion success (repo-checks, build, deploy, report-build-status), for all five commits.

## 8. Numerical assurance: the six canonical controls

Identification: exactly six Python controls exist in cosmological-model/04-computational-implementation/controls/: acoustic_boundary_control, commissioning_state, dfm_friedmann, pressure_limit_control, radial_energy_control, radial_evolution_control. Canonical status is confirmed by WP-039 gate 1 ("Reproduce the six committed controls...") and by tests/test_launchers.py iterating exactly that directory. The solvers/ directory is empty (README only). All six were run independently from committed code: all exit 0, stderr empty.

| Control | PR | Produced (key values) | Recorded | Verdict |
|---|---|---|---|---|
| pressure_limit_control | 88 | w=0 err 6.84674539286334e-13; w=1/3 err 7.320810624378282e-13; w=1 err 9.936496070395151e-14 | 6.84563517e-13; 7.31636973e-13; 9.99200722e-14 | Last-digit discrepancy (rel diffs 1.6e-4 / 6.1e-4 / 5.6e-3); within the stated 1e-9 pass threshold; all asserts pass |
| radial_pressure_initial (inline code in radial-pressure-initial-control.md; no .py file) | 89 | n=256 lapse err 5.532597137369866e-08, accel err 1.040525196005504e-07 | 5.532598602864258e-8, 1.0405253295792116e-7 | Within tolerance (max rel diff 2.7e-7; no tolerance stated in source); not bitwise exact |
| radial_evolution_control | 90 | n=256 residual 8.082716718149641e-10, min R' 1.0452015300623387, V(.5) 0.9503972549103417 | 8.082736702164084e-10, 1.045201530060796, 0.950397254910336 | Within tolerance (max rel diff 4.3e-6 on the residual; state columns exact or last-digit) |
| radial_energy_control | 91 | n=256 mass err 1.5419614474154741e-09 (exact), metric err 8.082698399469734e-10 | 1.5419614474154741e-09, 8.082703950584857e-10 | Within tolerance (max rel diff 6.9e-7) |
| acoustic_boundary_control | (pre-88) | 147.1234858376718, a_i 4.4004270851594903e-05, z_i 22724.0669229929, T_i 61937.16989861715 | 147.1234858376718, 4.40042708515949e-5, 22724.06692299, 61937.1698986 | Reproduced exactly to recorded precision |
| dfm_friedmann | (pre-88) | All 9 sweep rows character-identical; internal analytic tests passed | Same table in initialization-state-control.md | Reproduced exactly |
| commissioning_state | (pre-88) | a_S 0.9999965534631357 / 0.9999962088097938 / 0.9999958641565144; d 0.015330096107331166 / 0.01686310862376392 / 0.01839612166914352 | .999996553463 / .999996208810 / .999995864157; .0153300961073 / .0168631086238 / .0183961216691 | Reproduced exactly to recorded precision |

Pattern: quadrature-based controls reproduce to every recorded digit. Controls built on solve_ivp / np.gradient agree closely but not bitwise; deviations appear only in error/residual quantities (relative 1e-9 to 5.6e-3), consistent with adaptive solver step selection differing across SciPy builds. The recorded run's SciPy version is not stated in PR 88-91 material (unresolved obligation U2: record environment with every future control result). No recorded pass/fail conclusion flips; every internal assert passed.

Discrepancy D2: PR 89's document claims it reproduced PR 88's finest errors "exactly". In this environment PR 88's own finest errors do not reproduce exactly (see table), so that claim is environment-sensitive and should be read as "within tolerance", not bitwise. No tolerance is stated in the PR 89-91 sources; only PR 88 states one (1e-9). The within-tolerance verdicts for PRs 89-91 rest on the quantified relative differences in the table.

Scope note: PR 89 has no .py control file; its operator exists only as inline code in radial-pressure-initial-control.md and was executed verbatim as a seventh, separate execution. Unresolved obligation U3: promote the PR 89 inline operator to a committed control file, or explicitly register it as a document-embedded control, so the canonical set is complete and testable.

## 9. Shared solver extraction proposal (proposed, not implemented)

Duplication found: radial_energy_control.py is a near-copy of radial_evolution_control.py (about 12 of 16 lines have verbatim or trivially edited counterparts): identical grid construction, d() gradient helper, fields() scaffolding (R', lapse N, G formulas), lapse-gradient block, first three right-hand-side components, identical initial profiles, same (0, .05) window, max_step = h*.2, and the same metric-residual formula over r <= .7. The only substantive variation is the density treatment (constraint-derived vs independently evolved fifth field) and tolerances / t_eval. Secondary: acoustic_boundary_control and dfm_friedmann independently hardcode the same constants (H0 = 67.4, Om = .315, Or = .000092), a drift risk; commissioning_state correctly imports dfm_friedmann and is the model to follow.

Proposal:
1. Extract a shared radial core module under 04-computational-implementation/solvers/ (currently an empty reserved area): grid, gradient helper, fields() scaffolding, initial profiles, metric-residual computation, and the shared constants in one place.
2. Keep each control as a thin driver that imports the core and supplies only its density treatment, tolerances, and output table. No numerical algorithm changes in the extraction PR.
3. Regression criteria, all mandatory for the extraction PR: (a) golden outputs captured from the current committed controls in a recorded environment (Python/SciPy/NumPy versions pinned in the golden file header); (b) post-extraction outputs must match goldens exactly for the quadrature controls and within a predeclared relative tolerance of 1e-5 on error/residual quantities (1e-9 pass thresholds unchanged) for the solve_ivp controls; (c) tests/test_launchers.py extended to the extracted layout and passing; (d) scripts/check_repo.py clean; (e) CI repo-checks green on the PR. Any golden mismatch beyond tolerance blocks merge and is reported, not silently re-baselined.

## 10. WP-039 gate review

WP-039 (cosmological-model/work-packages/WP-039-causal-propagation-boundary-stability.md, Status Proposed) states four numbered gates under the objective: "Establish a verified pressure-bearing radial evolution control before attempting physical deployment or commissioning."
- Stated: yes, explicitly. Gate 2 freezes a radiation-fluid benchmark at sound speed c/sqrt(3) and bars inferring causality from coordinate speed alone. Gate 3 requires at least three resolutions, independent variation of domain and closure, and monitoring of mass/metric constraints, density positivity, and shell crossing.
- Sequenced before numerical work: yes. Reproduction, then benchmark freeze, then resolution/domain study, then record/no-claim. STATUS.md corroborates: acoustic propagation, boundary conditions, global conservation, and long-time stability all remain Open.
- Testable: only partially. Unresolved obligations:
  - U4: no numeric tolerances are stated (gate 3 requires tolerances be "predeclared" but predeclares none), no convergence threshold, the "specified outer closure" is never actually specified, benchmark initial data unspecified.
  - U5: gate 1 remains open per STATUS.md ("Latest solver independent reproduction pending"). This audit's section 8 execution is offered as evidence toward gate 1, but gate 1 also requires the controls be enumerated; WP-039 does not enumerate the six (the controls directory holds exactly six .py files, so the identification in section 8 is an inference, flagged as such).
  - U6: global conservation and long-time stability have no explicit WP-039 gate; boundary transmission, redshift, and energy exchange remain open in the maintained-boundary baseline.
  - U7: the package is Proposed, has no owner or named reviewer, and its gates bind only on acceptance.
- The gated numerical work itself was not performed by this audit, per the filing.

## 11. Branch cleanup disposition

Head refs for PRs 92-97 were each verified individually by API GET: all return 404 (deleted): thinx-gpt/cosmological-model-structure (92), thinx-gpt/cosmological-artifact-migration (93), thinx-gpt/cosmological-integration (94), thinx-gpt/cosmological-work-packages (95), thinx-gpt/cosmological-wp-governance (96), thinx-gpt/cosmological-causal-propagation (97). No deletion work outstanding. The three unrelated branches (docs/wp-035-d3-deployment-signatures, research/day4-centrality-residuals-20261025, wp-037-ctc-day4-assessment) were not touched.

## 12. Corrections made by this audit (this PR)

1. MIGRATION.md byte-for-byte claim corrected (D1).
2. Eight stale in-repository links retargeted to canonical paths (section 5).
3. This audit report added.

No other corrections were warranted in DFM. The BWM broken URL (X1) is reported for the BWM lane; ai-bridge historical filings are left unedited by design.

## 13. Commitments preserved

Nothing in this audit alters any PI-approved hypothesis or canonical commitment: the supernaturally maintained terrestrial boundary for the Day Four 24 hours, the 50-60 kyr synchronized development/runtime, and the superseded status of the fixed 13.8 Gyr payload all stand exactly as in the WP-029 maintained-boundary baseline. No empirical validation is claimed for any control, model, or migration result.

## Unresolved obligations (consolidated)

- U1: WP-037 undocumented gap (assign or document as unassigned).
- U2: Recorded control results do not state the producing environment (SciPy version); record environment with every future result.
- U3: PR 89 operator exists only as inline document code; promote to a committed control or register as document-embedded.
- U4: WP-039 gates lack numeric tolerances, a convergence threshold, a specified outer closure, and benchmark initial data.
- U5: WP-039 gate 1 still marked open in STATUS.md; this audit's reproduction is evidence toward closing it.
- U6: Global conservation and long-time stability have no explicit WP-039 gate.
- U7: WP-039 is Proposed with no owner or named reviewer; gates bind on acceptance.
- X1: BWM CANON-0002 line 369 DFM URL uses branch main; DFM default branch is master (fix belongs to the BWM lane).
