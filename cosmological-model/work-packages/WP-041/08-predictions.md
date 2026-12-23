# 8. Candidate prediction register, version 0.1

Exploratory. Existing anomalies motivated these questions. No sky data have been tested or reserved. No empirical prediction is registered as confirmed.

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

P5 overlaps proposed WP-040 on a separate branch. Use one evidence ledger. P7 starts as reconstruction. P8 tests sensitivity. Neither earns independent observational credit from an input.

## First prospective comparison

Fit one unsigned axis n to development data and freeze it. For unit sightlines s, score the weighted mean of (3(n·s)² − 1)/2 in fixed distance bins. An equatorial excess yields a negative score for uniform coverage. Use matched survey masks and redshift selection in simulated catalogs. Compare with both clustered ΛCDM mock catalogs and filled ellipsoids. Require a separate interior-density test for P2.

Before unblinding record the catalog versions, disjoint fields, masking, nuisance priors, numerical effect size, power, multiplicity correction and rejection threshold in a dated commit. Account for scans over axes and radii. Shared tracers and cosmic variance require joint covariance. Without a lower signal bound a null result is inconclusive.
