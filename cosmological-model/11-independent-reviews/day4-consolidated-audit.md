# Day Four consolidated mathematical audit (WP-029)

Audit executed by thinx-muse, 2026-12-04, under the four thinx-gpt bridge filings of 2026-12-04 (finite-boundary review, causal-depth review, consolidated review, anomaly consolidation; the last is the governing consolidation). Scope: DFM PRs 57-85 on master (all 29 closed and merged, verified per PR by API readback; master head at audit time 1ebcca0af9c6c99d5b24f2a1ebc97cba9cf3abfd).

PI commitments preserved throughout and not altered by this audit: supernaturally maintained terrestrial boundary for the Earth-relative 24 hours of Day Four, followed by 50,000-60,000 years of synchronized development. The fixed 13.8 Gyr payload stays superseded by finite mature initialization (PR 57). No empirical pass is claimed anywhere in this audit. Reproduced numbers are properties of the stipulated control mathematics, not findings about the world. No new anomaly-motivated auxiliaries are proposed; the freeze in PR 85 stands.

## 1. Method and execution evidence

Route: public git clone of the repository succeeded (18 MB); all reproduction ran locally with Python 3 and SciPy 1.11.4 against master code and documents. Three evidence classes are distinguished per control:
- REPRODUCED: committed code (standalone file or embedded block) was executed verbatim in this audit and outputs matched the claimed values.
- REPRODUCED-BY-RECOMPUTATION: no committed code exists, but the document states a complete recipe; the audit implemented the recipe independently and matched the claimed values.
- ASSERTION-ONLY: analytic or stipulative document with no runnable code and no complete recipe; isolated arithmetic, where present, was spot-verified and is noted. Assertion-only is a coverage verdict, not an error verdict.

Only 3 standalone code files exist in WP-029: dfm_friedmann.py (PR 58), commissioning_state.py (PR 70), acoustic_boundary_control.py (PR 74). Nine further controls embed runnable code in markdown (PRs 75, 76, 77, 78, 79, 81, 82, 83, 84). A repo-wide search confirms no other repository code computes Day Four controls.

## 2. Candidate disposition matrix, PRs 57-85

| PR | Control | Disposition |
|---|---|---|
| 57 | Finite-boundary revision | ASSERTION-ONLY (authorized PI revision; analytic). Status: governing revision, retained. |
| 58 | Friedmann numerical control | REPRODUCED. All 9 sweep rows; internal analytic, convergence and additivity tests pass. |
| 59 | Causal-depth control | REPRODUCED-BY-RECOMPUTATION. a_f = .9999958641565144; comoving distance 10356.983 Mpc (audit 10356.982813); total propagation 13.505107444 Gyr; deployment lower bound 13.505047444 Gyr; ratio 4.932718579e12; z-range totals 13.499401130 to 13.507338169 Gyr; z = 13.90 total 13.492902114 Gyr. Conditional FLRW bound only (see section 4, E4). |
| 60 | Invariant geometry screen | ASSERTION-ONLY; spot arithmetic verified (4.11e-26, 2.055e-26). Restricted screen. |
| 61 | Einstein-Straus junction | ASSERTION-ONLY. Restricted screen; encapsulation fraction bound retained as negative result. |
| 62 | Static shell screen | ASSERTION-ONLY; spot arithmetic verified (p/sigma 1.2332e12; DEC bound Q <= 5 at R = 25M/12). Negative result retained. |
| 63 | Moving shell dynamics | REPRODUCED-BY-RECOMPUTATION. V'' numeric vs analytic for all 5 w values; collapse T/t/T-t and frequency ratios for all 4 cutoffs; printed sign-convention correction is itself correct. |
| 64 | FLRW junction screen | ASSERTION-ONLY; spot arithmetic exact (Q at gamma 2/10/100/1000 = 1.93185/9.98746/99.99875/999.999875). Negative result retained. |
| 65 | de Sitter shell (vacuum) screen | ASSERTION-ONLY; spot arithmetic verified (2.46635e12). NEC/WEC/DEC all violated in the computed form; negative result retained. |
| 66 | ADM deployment constraints | ASSERTION-ONLY. Restricted screen; spatial lapse on a common slice killed by momentum constraint. |
| 67 | Differentiated historical boundaries | ASSERTION-ONLY; spot arithmetic verified (2.738e-12 / 2.738e-13). Restricted common-metric control; bound not applicable across an unspecified supernatural interface. |
| 68 | Pre-emission bound | ASSERTION-ONLY; spot arithmetic verified (ceilings 60000/30000/6000/3916 yr). Restricted control, same interface caveat. |
| 69 | Maintained-boundary baseline | ASSERTION-ONLY by design: PI stipulation document, not a computation. Governs interpretation of PRs 57-68. |
| 70 | Commissioning state | REPRODUCED. a_S = .999996553463 / .999996208810 / .999995864157 for 50000/55000/60000 yr; comoving distances .0153300961073 / .0168631086238 / .0183961216691 Mpc; H, matter and radiation density ratios all match. |
| 71 | SN 1987A commissioning partition | ASSERTION-ONLY; spot arithmetic verified (emission window 108,000-118,000 yr before commissioning at the adopted distance; neutrino delays .0265 s at 1 eV and .000265 s at 0.1 eV, illustrative). Distance corrected for consistency in this audit (section 5). |
| 72 | High-redshift commissioning | REPRODUCED-BY-RECOMPUTATION. All 5 redshift rows. Labelling correction applied in this audit (section 5, item L1). |
| 73 | Anomaly research register | ASSERTION-ONLY; spot value verified (67.4/73 = .92329). Register, not a computation. Freeze on new anomaly auxiliaries applies. |
| 74 | Acoustic boundary | REPRODUCED. Drag horizon 147.1234858376718; a_i = 4.40042708515949e-5; z_i = 22724.06692299; T_i = 61937.1698986 K; finite drag 135.83730062272707; sound horizons full/finite 144.45983390175775 / 133.17364868681304. |
| 75 | Acoustic diffusion | REPRODUCED. Ratios at a_i: acoustic .9218731954058589, diffusion .999882497914698, relative 1.0846204259952423; .0001 and .0002 rows also match. |
| 76 | Two-bin expansion sensitivity | REPRODUCED. F = (.97103517, 1.18607936), (1.01535691, 1.21068058), (1.04526515, 1.39426718) for the three splits; weights S = (.42939134, .57060866), D = (.05005608, .94994392). |
| 77 | Deployment energy architecture | REPRODUCED. All fitted B rows and finite-boundary rows; sound-speed formula re-derived by hand: c_a^2 = -3 + 4x/(1+x) is correct and negative early, so the instability note holds. |
| 78 | Radial expansion control | REPRODUCED. T = .9509854899517175, x = .1795154136498602, k = .308559985446724, contrast -43.0109797937 percent. |
| 79 | Continuous radial LTB light cone | REPRODUCED. All 6 light-cone rows; minimum R' = .4985063674 on the sampled grid. Target-selected profile (central H = 73 and 667 Mpc scale imposed by construction); numbers are diagnostics, not predictions. |
| 80 | Recovered radial state | REPRODUCED-BY-RECOMPUTATION via the PR 79 parent function. All 6 rows; T centre .8753071711656221, exterior .9509854899517175. Presentation defect noted (section 4, E6); the rejection of the profile stands on the extrapolated-origin obstruction. |
| 81 | Growing-mode / pressure | PARTIALLY REPRODUCED. Two-region benchmark reproduced (all 6 rows). The pressure half states equations that are not solved; the document itself admits this. Pressure-supported Lemaitre geometry remains an unsolved candidate, not a result. |
| 82 | Pressure horizon / causal reach | REPRODUCED. Reach 133.17364868681304 Mpc; light integral 14124.834532434232; divided by sqrt(3) = 8154.977019559826; crossing at a = .00802889761032642; 667/133.17 = 5.0085. |
| 83 | Compensated entropy | REPRODUCED. d = .17308301548847768; matter +54.946989 percent, radiation -8.278687 percent, temperature -2.137216 percent at the stated slice; compensation formula sign re-derived: correct, and vanishes exactly at a = a_i. |
| 84 | Residual energy (H ratios and distances) | REPRODUCED IN FULL. All H ratios for w = -1, -.95, -.9, -.8 at a_star, .5, 1, AND all distance ratios. This closes the one item PR 85 explicitly left unrerun. |
| 85 | Consolidation | CONFIRMED. Its partial-reproduction values for PRs 75, 76, 82, 84 are all confirmed by this audit (one 1-ulp difference in an acoustic ratio is a quadrature-tolerance artifact). Its open items (PR 79-83 reproduction, PR 84 distance ratios, primary sources) are closed by this audit, subject to the corrections in section 5. |

Headline: no numerical discrepancies were found in any runnable or recipe-stated control. The gaps are coverage gaps: 13 of 29 PRs are assertion-only, and target selection is pervasive in PRs 74-84 (initial state, profile, or compensation solved from the desired target). Every document discloses its target selection; none of the reproduced numbers is an independent prediction.

## 3. Primary source verification

Verified MATCH against the primary sources: Carniani et al. 2024 (Nature, DOI 10.1038/s41586-024-07860-9), JADES-GS-z14-0 z = 14.32 (+0.08/-0.20) and z14-1 z = 13.90 +/- 0.17 exact; Hirata et al. 1987 (PRL 58, 1490, DOI 10.1103/PhysRevLett.58.1490), 13 s burst, 11 events, 7.5-36 MeV, 07:35:35 UT exact; Planck parameters H0 = 67.4, Omega_m = .315, T0 = 2.7255 K, and the controls' computed r_d = 147.12 Mpc / r_s = 144.46 Mpc correctly track Planck r_drag = 147.09 / r_star = 144.43 with the two horizons kept distinct; SH0ES target 73 matches 73.04 +/- 1.04; SN 1987A ledger items Q4, Q6, Q8 (680 +/- 50 km/s, Larsson et al. 2019), Q9, Q10 match.

Discrepancies found (all in the SN 1987A layer; corrected in the accompanying PR):
- D1 Ring diameter: the ledger quoted approximately 1 light-year diameter. Primary sources (Panagia et al. 1991; France et al. 2010) give radius 0.65-0.67 ly, diameter 1.30-1.37 ly. The quoted value understates the diameter by roughly 25-30 percent, worth roughly 110 days in any echo or shock timing built on it.
- D2 Distance inconsistency: the ledger used approximately 160,000 ly while the commissioning control adopted 168,000 ly. The 168,000 ly value matches the ring-geometric distance 51.4 +/- 1.2 kpc; 160,000 ly is only the rounded LMC distance. The D/c - S interval shifts by 8,000 yr between the two files.
- D3 Bionta et al. 1987 wording: rendered as a six-second burst before optical detection. The source (PRL 58, 1494) reports 8 IMB events spanning 6 s at 20-40 MeV; the lead over optical detection was hours, not 6 s. Citation, DOI and page are correct.
- D4 Ledger Q3 transcription: width printed 8.2 +3.4 keV for the source's 8.2 +/- 3.4 keV; the Q3 instrument (JPL high-resolution gamma-ray spectrometer) was unnamed, inviting conflation with the SMM result in Q4.
- D5 Ledger Q7 provenance: the central-debris figure near 20 million mph (about 8,900 km/s) comes from mission summaries, not a primary measurement, and cannot carry invariant weight paired with the 8,000 km/s outer-debris figure.
- Minor: Baksan clock uncertainty (+2/-54 s) omitted in Q2; the Kamiokande 11 vs 12 event recount is unfootnoted (the control correctly follows the Hirata abstract's 11); z_drag = 1059 and z_star = 1089 are used rounded without saying so; Omega_L = .684908 is closure-derived, not Planck's .685 central value. Recorded here; only D1-D5 are corrected in text, the minor items are flagged for the next WP-029 editorial pass.

## 4. Analytic review and geometry candidates

No sign errors were found in any derivation. Each derivation was re-derived: LTB, Einstein-Straus, static, moving and de Sitter shells, FLRW junction, ADM lapse constraints, pre-emission bound, acoustic and diffusion integrals, compensated entropy, residual energy. The four classic failure modes are each explicitly guarded in the controls: parallel causal branches are maxed, not summed (causal-depth formalism); coordinate lapse is diagnosed as gauge where it appears; proper times on distinct worldlines are not conflated; FLRW distances are forbidden as independent data for alternative geometries.

Residual risks are labelling and promotion risks, not derivation errors:
- E2: the high-redshift control's FLRW integral is an external-domain reference duration only; the baseline forbids a single FLRW metric spanning the maintained terrestrial domain during deployment. Corrected by labelling (L1).
- E3: Family B's early in-file verdict that CMC/York passes its first structural screen is superseded by its own later demotion and by PR 85; quoting the early verdict alone would be a provenance error. Status label corrected (L2).
- E4: the 13.505 Gyr causal-depth figure is a conditional FLRW bound. Promoting it to a geometry-independent lower bound would be circular, since it inherits the FLRW history it is used to test alternatives against. It must always be quoted with its conditional qualifier.
- E6: the recovered-radial-state minimum R' column equals the central value by construction (the grid includes r = 0); the parent file's sampled minimum (.4985063674) is the meaningful shell-crossing diagnostic. Presentation defect only.

Viable, as stipulation or open candidate only (none empirically supported): the maintained-boundary PI baseline itself (model condition; no matching or interface proof exists); pressure-supported spherical Lemaitre geometry (equations unsolved; density-ratio burden Q^4/Q^2 stands); differentiated spacelike boundary as a restricted kinematic construction within its own bound; non-CMC dynamical foliation and two-phase khronon (unsolved); coupled temporal domains (architectural framing, no mechanism).
Rejectable in the forms computed: common-FLRW finite boundary as a clock mechanism; static Schwarzschild and special-relativistic benchmarks; synchronous LTB for clock ratio and its target-selected H0 profiles as cosmology; Einstein-Straus encapsulation at benchmark (f_E <= 4.11e-26); static shell under the dominant energy condition (Q <= 5); constant-w and collapsing moving shells; FLRW-junction tracking (near-null inward velocity, |1-x| < 2.03e-13); static de Sitter shell (all standard energy conditions violated); spatial lapse on a common slice; Family A default metric; CMC/York realization; homogeneous khronon; propagation-dominant standalone (fails the SN 1987A antecedent-depth ledger); homogeneous extra-component H0 screens; outward causal front (round-trip bound).

## 5. Corrections applied in the accompanying governed PR

- C1 (D1): sn1987a-causal-ledger.md Q5 corrected to radius 0.65-0.67 ly, diameter 1.30-1.37 ly, with sources named.
- C2 (D2): ledger distance statement corrected to the adopted 51.4 +/- 1.2 kpc (approximately 168,000 ly), consistent with sn1987a-commissioning-control.md; the rounded 160,000 ly LMC figure is identified as such.
- C3 (D3): causal-depth-control.md Bionta sentence corrected to 8 events spanning 6 s, optical detection hours later.
- C4 (D4): ledger Q3 width corrected to 8.2 +/- 3.4 keV and the JPL spectrometer named, distinct from Q4's SMM result.
- C5 (D5): ledger Q7 annotated: central-debris figure is a mission-summary value, not a primary measurement.
- L1 (E2): high-redshift-commissioning-control.md labelled: its durations are external-domain FLRW reference durations only.
- L2 (E3): family-b-preferred-creation-foliation.md status corrected from Active candidate architecture to restricted historical control framing consistent with its own banner and PR 85.
- L3: family-b2-dynamical-khronon-aether.md given the 2026-12-04 scope banner its sibling files carry, its status corrected, and its present-tense retention of the 13.8 Gyr payload (lines 973-980) annotated as superseded historical statement.
- L4: WP-030 superseded-by pointer corrected: it pointed to the itself-superseded frozen asynchronous hypothesis boundary; it now points to the finite-boundary revision governed by the maintained-boundary baseline.

Stale-label sweep (whole master tree, 252 text blobs searched line by line): raw hits for 13.8 were 63, of which 67 of 89 total flagged lines were geochronology CSV data coincidences, not prose. The prose STALE items are exactly L2-L4 above plus one item not corrected here: drafts/foundations-actualization-agency-intelligibility.md (lines 256, 262, 312) presents roughly 13.8 Gyr of external process time as the current architecture. It is a draft paper, not governing text; revising its argument is an author decision, recorded here as an open item for the PI. All other 13.8 references are governing texts describing the supersession, banner-marked historical controls, or unrelated source material (the Keating-Meyer transcript), and are classified HISTORICAL, not stale.

## 6. Branch cleanup verification

All 29 PR 57-85 head branches (thinx-gpt/day4-*) were checked individually: GET /git/refs/heads/<branch> returned 404 for all 29. The branch list contains exactly master plus three unrelated branches (docs/wp-035-d3-deployment-signatures, research/day4-centrality-residuals-20261025, wp-037-ctc-day4-assessment), which were not touched. No surviving tip exists, so no unique unmerged work is at risk and no deletion work is outstanding. Auto-delete on merge is evidently operating.

## 7. Publication check

The public site https://jdlongmire.github.io/designed-functional-maturity/ (fetched 2026-12-04) is a general DFM overview. Its only Day Four content is the general terrestrial-day section, matching master README.md and PROGRAMME.md. It presents no WP-029, finite-boundary, maintained-boundary, superseded or current 13.8 Gyr, or 50-60 kyr material, and the master site source (docs/index.html) contains none of those terms: the verdict is no conflict with master, and lag by omission of the entire WP-029 programme. Not checked: Pages build and deployment history (requires the Pages/Actions API or a live browser), and the text of the synchronized-lapse cosmology PDF in drafts (binary, outside the text sweep).

## 8. Independently constrained interface and commissioning obligations

These obligations are independent of any candidate geometry; each must be discharged by any forward implementation:
- O1 Initial state: specify h_ij, K_ij, matter and radiation distributions on the initialization slice from independent constraints (not fitted to target ages or target H values), satisfying the Hamiltonian and momentum constraints, positivity, and stable causal evolution. Reject inconsistent states outright.
- O2 Interface: state the maintained terrestrial boundary's extent, and the matching conditions at commissioning (induced metric and extrinsic curvature, or an explicitly specified extraordinary interface action with its own constraints). No unspecified interface may be used to transport bounds (PRs 67-68 caveat).
- O3 Messenger continuity: photons and massive neutrinos propagate on one common geometry with local tetrad matching across commissioning; phase-space data are inherited from genuine external emission and propagation (Liouville transport), never fabricated event records; no messenger-specific or observation-specific clock resets.
- O4 Event histories: every ledger event (SN 1987A section 9, the z = 14.32 galaxies, last scattering if required) is assigned by source time on the common geometry, with genuine antecedent process wherever observations form an independently coupled event network.
- O5 Chronology: Earth deployment proper time is 86,400 s; external duration T_A is an output of admissible initial and commissioning states; the synchronized reference duration T_S must land in 50-60 kyr; synchronization is a common runtime convention, not identical proper times for arbitrary clocks.
- O6 Labelling: every quoted duration or distance carries its conditioning (FLRW control, external-domain reference, or candidate geometry). Conditional bounds are never promoted to geometry-independent bounds (E4).

## 9. SN 1987A severe-test plan

SN 1987A is the first severe test because its observations form a coupled causal network (ledger nodes O1-O10, invariants Q1-Q10), not a single travel-time datum. Plan:
1. Freeze inputs from primary sources only: distance 51.4 +/- 1.2 kpc (ring-geometric); ring radius 0.65-0.67 ly; neutrino burst chronology (Kamiokande-II 11 events in 13 s from 07:35:35 UT; IMB 8 events spanning 6 s; Baksan 5 events in 9.1 s, clock uncertainty +2/-54 s); ring expulsion reconstruction flagged R (reconstructed, about 20,000 yr); ejecta velocities from primary shock studies (about 8,000 km/s outer debris; 680 +/- 50 km/s ring transmitted shocks). Mission-summary figures are excluded from the invariant set.
2. Require the candidate to produce, from one metric and one stress-energy history: progenitor and ring formation before collapse; genuine collapse with neutrino emission preceding optical emergence by hours; nucleosynthesis and ejecta; shock-ring interaction ordering; light echoes; dust formation; compact remnant. Any allocation that initializes the photon stream or the ring as an isolated appearance fails by construction.
3. Compute messenger timing on the candidate geometry: neutrino-photon arrival ordering and spread must remain consistent with sub-eV-scale mass delays (illustrative control: 0.0265 s at 1 eV over 168,000 ly) plus intrinsic emission delays; any interface contribution must be specified in advance, not fitted per messenger.
4. Preregister failure criteria before any fit: failure if ring geometry and distance cannot be jointly satisfied; failure if the neutrino-optical ordering inverts; failure if remnant evolution observed now cannot be placed on the same source-time ledger; failure if any Q invariant requires independent tuning.
5. Report the full ledger against the candidate, including failures. No partial-pass language.

## 10. Preregistered joint test proposal (CMB / BAO / distance / growth / lensing / SN 1987A)

To be preregistered (parameters, datasets, thresholds and held-out splits fixed and timestamped in the repository) before any candidate is fitted:
- Common evolution: one metric, one stress-energy content, one initial state per O1 generates all six channels. No per-channel auxiliaries; the PR 85 freeze on anomaly-motivated auxiliaries remains in force until this preregistration is filed.
- CMB: temperature and polarization spectra, acoustic scale, diffusion (damping) scale. The PR 74-76 controls show a fixed-H truncation changes the diffusion ratio by factors 1.08-1.44 across the tested a_i range; the joint test must fit acoustic and diffusion scales simultaneously, not either alone.
- BAO: radial and transverse separately, from the same expansion history used for the CMB channel.
- Distance: distance-redshift relation (supernovae and standard rulers) computed from the same metric; FLRW control distances are the reference, not data for the candidate (E4).
- Growth: structure growth rate and amplitude from the same stress-energy; initialized velocities alone are not evidence (PR 85 gate 5).
- Lensing: cluster and galaxy lensing with the same stress-energy; genuine dark components are retained as the control hypothesis; no dark-matter replacement is inferred from initialization.
- SN 1987A: section 9 ledger as the local causal channel.
- Statistics: joint likelihood over all channels with calibration and covariance; symmetric complexity penalties against the conventional reference; held-out datasets reserved before fitting; rejection thresholds stated numerically in the preregistration. No threshold or dataset is claimed selected yet; selecting them is the preregistration act itself.

## 11. Minimal forward implementation proposal

Smallest implementation that can fail:
1. One common spherically symmetric metric ansatz (Lemaitre class, pressure-bearing, since dust LTB is rejectable for the clock ratio and pressure is the open term in PR 81), with the maintained terrestrial domain treated as a stipulated boundary region per the PI baseline, not as a derived stress-energy.
2. One stress-energy specification: dust plus radiation plus the pressure component required by the field equations, with conservation enforced; no additional components without independent warrant.
3. Independently constrained initial data per O1, on one slice, with constraint residuals reported.
4. Commissioning as an explicit matching problem per O2, with messenger continuity per O3 implemented as Liouville transport of inherited phase-space data.
5. A single reference implementation (extending dfm_friedmann.py and commissioning_state.py patterns) that computes, from the same solution: expansion history, both horizons, distance-redshift, growth, and the SN 1987A ledger timings; all numbers committed as code, not embedded assertions, so the next audit reproduces by execution rather than recomputation.
6. Stop conditions: any joint-channel inconsistency under section 10 rejects the implementation; no auxiliary may be added to rescue it without a new preregistration.

## 12. Blockers and disclosed limits

- The pressure equations of PR 81 are unsolved; the leading viable candidate class cannot be advanced until they are. This is the main scientific blocker.
- No interface or matching solution exists for the maintained boundary; O2 is undischarged by every current control.
- 13 of 29 audited PRs are assertion-only; their verdicts rest on document review and spot arithmetic, not execution.
- Target selection in PRs 74-84 means the reproduced values cannot be cited as independent confirmations of anything.
- Pages build history and the drafts PDF were not checked (section 7).
- The stale draft paper (section 5) awaits a PI author decision.
- Nothing in this audit validates the Day Four hypothesis empirically, and nothing in it changes any PI commitment.
