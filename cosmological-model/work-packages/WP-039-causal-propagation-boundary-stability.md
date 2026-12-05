# WP-039: Causal propagation and boundary stability

**Status:** Proposed

## Objective
Establish a verified pressure-bearing radial evolution control before attempting physical deployment or commissioning.

## Gates
1. Reproduce the six committed controls and compare numerical outputs to recorded results; record environment and exact commit. Independent reproduction remains mandatory.
2. Freeze a radiation-fluid perturbation benchmark with local sound speed c/sqrt(3), regular center and specified outer closure. Compare measured characteristic propagation with the metric-dependent characteristic integral; do not infer causality from coordinate speed alone.
3. Run at least three resolutions, vary outer domain and closure independently, monitor mass and metric constraints, density positivity and shell crossing. Predeclare tolerances before interpreting results.
4. Record failures, convergence and limitations. No empirical or commissioning claim follows from this control.

## Dependencies
[Radial energy control](../04-computational-implementation/controls/radial-energy-control.md), [maintained boundary baseline](../02-model-architecture/maintained-boundary-baseline.md), [research status](../STATUS.md).

No anomaly-specific fitting. Shared solver extraction must preserve regression outputs. Muse independent review required before advancing.
