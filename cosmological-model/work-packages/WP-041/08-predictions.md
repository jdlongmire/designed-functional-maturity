# 8. Candidate prediction register, version 0.3

Exploratory agenda. No empirical thresholds have been frozen. Existing anomalies motivated these questions. No sky data have been tested or reserved. No empirical prediction is registered as confirmed.

| ID | Dependency | Proposed discriminant | What would count against it |
|---|---|---|---|
| P1 | M5,M10 | Fit a spin axis in one sample and predict an axis in a separate tracer | Alignment falls outside the specified angular prediction interval |
| P2 | M6,M7,M10 | An equatorial density ridge at a predicted distance with an interior deficit and paired polar minima | A filled oblate control matches the data equally well or the required deficit is excluded |
| P3 | M5,M10 | Infer spin independently and predict acceleration from its evolution | Spin bounds exclude the rate required in that metric |
| P4 | M3,M8,M10 | Predict the amplitude and redshift dependence of the expansion quadrupole along the P1 axis | Held-out distance residuals exclude that curve |
| P5 | M1,M3 | Predict ordered disk fraction at fixed mass and redshift from a structure generator | Completeness-corrected fractions exclude the predicted excess |
| P6 | M7,M10 | Predict weak lensing from residual curvature with parameters fixed by other tracers | Shear or structure growth disagrees outside propagated errors |
| P7 | M8,M9 | Reconstruct the orbit and predict a withheld orbital property | Independent evolution misses that property or loses stability |
| P8 | M1–M10 | Measure the jointly viable fraction across independent parameter measures | Broad viability contradicts specified narrowness |

## Extension · 23 December 2026

P9–P16 are research questions with conditional tests. The [protocols](14-discriminating-tests.md) specify the extra assumptions. The identifiers preserve the discussion sequence. They do not count independent evidence.

| ID | Claim and dependency | Proposed discriminant | What would count against it |
|---|---|---|---|
| P9 | Architectural interdependence, M1 and P8 | Coupled tolerances under a declared parameter measure | A separable model reproduces the allowed region to the frozen tolerance |
| P10 | Functional robustness, M8–M10 | Retention of joint functions after specified disturbances | Survival below the minimum or unacceptable recovery time |
| P11 | Generative parsimony, M1–M10 | Shorter total description at competitive held-out accuracy | No required advantage after all inputs and interventions are charged |
| P12 | Primordial tensor spectrum, M1,M4,M5,M8 | Predict amplitude and shape including transition sources | Reconstructed tensor signal excludes the chosen envelope |
| P13 | Primordial organization, M1,M10 and P5 | Fixed primordial correlation template and propagated structure | Powered joint data exclude the specified template |
| P14 | Orientation and chirality, M5,M10 and P1 | Predict handedness independently of axis alignment | Signed asymmetry excluded or reversed after bias controls |
| P15 | Constant invariance, explicit fixed-coupling law | Differential spectra and clock comparisons at matched scales | Reproducible drift inconsistent with the law |
| P16 | Cross-domain coherence, M1 and shared generator | Predict a withheld quantity in a second physical domain | Independent fit required or predictive interval missed |

P5 overlaps proposed WP-040 on a separate branch. Use one evidence ledger. P7 starts as reconstruction. P8 tests sensitivity. Neither earns independent observational credit from an input.

P9 uses the same viable set as P8. P13 and P5 share structure data. P14 depends on the P1 axis when that axis is used. P16 may reuse P4 and P6 as a joint test. Keep overlapping likelihoods in one ledger.

## P17–P20 · Remodeling tests, 23 December 2026

| ID | Mechanisms | Required output | Adverse outcome |
|---|---|---|---|
| P17 | M1,M3,M4,M6,M8 | Acoustic coherence. Joint temperature and polarization spectra, peak spacings, relative heights, phases and damping | No common thermal history fits the joint likelihood within frozen limits |
| P18 | M2,M5,M6,M10 | Isotropy preservation. Redshift and temperature maps with observer displacement, velocity and rotation varied | Required geometry exceeds allowed multipoles or violates the spectrum after foreground control |
| P19 | M2,M3,M6,M8,M9 | Transition continuity. Matched data, causal histories, energy and angular momentum ledger and well-posed release | Required discontinuity lacks a declared source or produces inconsistent clocks or signals |
| P20 | M5–M10 | Residual survival. Scale-dependent transfer from early circulation to late signatures across tracers | Survival or attenuation falls outside the predicted band in a powered holdout |

P17–P19 test reconstruction or feasibility. P20 can become prospective after a transfer calculation and a dated precommitment. P17 and P18 reuse CMB data. P20 must account for shared P1, P2, P12–P14 and P16 evidence. [Remodeling and evidence ledger](16-remodeling.md) · [Metric and test design](17-core-geometry.md)

## Failure gates, with P19 first

The [F1–F9 rules](09-falsifiability.md) apply jointly. These are routing rules only. No observational score or power calculation exists.

| Candidate | Required gates |
|---|---|
| **P19 (first)** | F1–F7 and F9. First show admissible matching and independently paired clocks. A ratio above the [static-shell cap](20-static-shell.md) excludes that class. |
| **P1, P2, P14** | F1, F5, F8, F9 |
| **P3, P4, P6, P16** | F1, F2, F4, F8, F9 |
| **P5, P12, P13, P17, P18** | F1, F4, F8, F9 |
| **P7** | F3, F5, F6, F7, F9 |
| **P8–P11** | F9 and all gates inherited from each included objective |
| **P15** | F4, F8, F9 |
| **P20** | F1, F4, F5, F6, F8, F9 |

## First prospective comparison

Fit one unsigned axis n to development data and freeze it. For unit sightlines s, score the weighted mean of (3(n·s)² − 1)/2 in fixed distance bins. An equatorial excess yields a negative score for uniform coverage. Use matched survey masks and redshift selection in simulated catalogs. Compare with both clustered ΛCDM mock catalogs and filled ellipsoids. Require a separate interior-density test for P2.

Before unblinding record the catalog versions, disjoint fields, masking, nuisance priors, numerical effect size, power, multiplicity correction and rejection threshold in a dated commit. Account for scans over axes and radii. Shared tracers and cosmic variance require joint covariance. Without a lower signal bound a null result is inconclusive.
