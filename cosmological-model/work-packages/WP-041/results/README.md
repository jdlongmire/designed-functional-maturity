# Free-streaming and orbit controls

23 December 2026 · Python 3.12.16 · [Run instructions](../11-simulation-program.md) · [All 72 rows](sweep.csv)

Uniform filled sphere, 912, 7,208 and 57,856 particles. Each resolution uses H in {0,1}, Ω in {−2,0,1,2}, t in {0,1,3}. The 72 rows are deterministic parameter combinations, with repeated controls.

| H | Ω | t | Polar/equatorial ratio | Interior density relative to start |
|---|---|---|---|---|
| 1 | 0 | 1 | 1 | 1/8 |
| 1 | 2 | 1 | 0.707107 | 1/16 |
| 1 | 2 | 3 | 0.554700 | 1/208 |

Particle moments agree with the exact ratio at the stored precision. Density comes from the analytical Jacobian. No torus forms. The orbital control also excludes purely radial production of angular momentum from zero under a central force.

The first test run failed an exact floating-point equality at 1.0000000000000002 versus 1. The test now compares to ten decimal places. All six tests passed after that test-only change. Repeat generation matched byte for byte. Both reviews reproduced these controls. See the [audit](../19-review-disposition.md).

No gravity, fluid interaction, core, horizon, relativistic propagation or astronomical fit enters the sphere calculation. A stronger claim needs additional dynamics.

The 72 rows cover 24 input tuples on three symmetric grids. Twenty-four rows have t = 0. This checks symmetry and arithmetic without a convergence claim.
