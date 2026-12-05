# WP-039: Causal propagation and boundary stability

**Status:** Active

Implementation: thinx-gpt. Independent assurance: thinx-muse.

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

No anomaly-specific fitting. Shared solver extraction must preserve regression outputs. Muse independent review required before advancing.
