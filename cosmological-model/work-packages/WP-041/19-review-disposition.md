# 19. Independent review disposition

23 December 2026 · Reviewed [merge 6ebb7764](https://github.com/jdlongmire/designed-functional-maturity/commit/6ebb7764092fefc29448ddb5eb4ec564ff422e67) · Status remains proposed.

Muse and thinx-003 delivered separate technical assessments through the private project mailbox. This public record summarizes dispositions without copying private correspondence or scripts. Both assessed the original package. The new G1 derivation and E05 draft await their own evaluation.

| Area | Disposition | Consequence |
|---|---|---|
| Reproduction | Pass | Both reported byte matches on CPython 3.12.3 and 3.13.5 respectively and 15 passing tests. |
| Protocol | Conditional pass | Published ancestry establishes commit order only. Independent advance attestation was absent. |
| Geometry | Derivations passed | Unit lapse makes the central normal clock maximal on common slices. Tangential null energy fails in the smooth G0 shell. [Correction and scope](17-core-geometry.md). |
| Matching and convergence | Conditional | Interior joins and isolated checks do not establish a physical interface or coupled stability. |
| Scientific progression | Conditional | Analytical G1 and protocol drafting only. No observational test, E05 execution, publication or change to the DFM baseline. |

## Corrections and traceability

- **C1.** The [original freeze](https://github.com/jdlongmire/designed-functional-maturity/commit/cd5559e217be7f4d15befa7175a8ac0db81bea02) remains unchanged. Before writing future solver code, publish the complete dated protocol, obtain independent acknowledgment of the exact revision and archive it with the run. Revise before executing any changed criterion.
- **C2.** E02 ordering follows from r(t,q₂) − r(t,q₁) = a(t)(q₂ − q₁). The positive discrete minimum suffices at sampled times. No separate ordering series was stored. Nonhomologous tests must store it explicitly.
- **C3.** The original failed files and contemporaneous logs were absent from Git. Reconstructed [equality](results/audit/control.patch) and [decimal](results/audit/isolated.patch) patches against the reviewed merge reproduced both failures in an isolated copy. [Replay output](results/audit/replay.txt) is later evidence. To repeat, copy that merge's WP-041 to scratch, apply each patch with patch -p0 from the copy and run unittest discovery separately for test_control.py and test_isolated.py. Expect one failure each. Never overwrite the original record. The revised auxiliary test also asserts the exact fraction.
- **C4.** The 72 grid rows repeat 24 input tuples on three grids, including 24 trivial initial rows. The 601 G0 samples are pointwise identities. Both check consistency. Among 117 isolated rows, E01's 60 check a derivative and folds, E02's nine check trajectories and energy, and E03/E04's 24 each test pulse reflection and gradients. Only the latter dynamical controls measure evolution convergence. Unreached outer closures test isolation only. Of 15 original tests one was the post-freeze stress audit.
- **C5.** The legacy 0.03 gradient tolerance was loose relative to the observed error. Preserve it. The [draft budget](21-conservation-draft.md) separates consistency from discrimination and specifies how future precision must be justified.

The historical evidence packet contained **29** WP-041 files and one WP-039 comparison. Its original header undercounted WP-041 by one. This correction applies to the reviewed snapshot only. The private original is preserved. No WP-041 check counts as a WP-039 or EP01 pass.

## Independent analytical checks carried forward

For differential spin the Jacobian factor g(u) = (1−u)/(1+u)³ has derivative 2(u−2)/(1+u)⁴. The minimum is −1/27 at u = 2. A fold occurs for |w| > √27(1+t/2)/t. Equality is the onset of degeneracy. At |w| = 8 first degeneracy occurs at t ≈ 0.962. Speeds |w| ≤ √27/2 avoid a finite-time fold. A caustic ring leaves central material in place.

For dust at G = 1 the specific energy −7/8 gives turnaround scale 8/7. The reviewers found second-order trajectory errors and confirmed the wall load 6400/9 using independent methods. Retain the filled-ellipsoid, zero-central-torque and G0 negative results. [Extended comparison ledger](16-remodeling.md) and [prediction gate map](08-predictions.md) address the remaining methodological issues. Neither model ranking nor empirical thresholds are established.
