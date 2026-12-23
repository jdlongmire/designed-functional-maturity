# E01–E04 and G0 · First results

23 December 2026 · CPython 3.12.16, standard library · [Protocol frozen at cd5559e](https://github.com/jdlongmire/designed-functional-maturity/commit/cd5559e217be7f4d15befa7175a8ac0db81bea02) · [Source](../simulations/isolated.py) · [Tests](../simulations/test_isolated.py) · [Full record](isolated.json)

All predeclared numerical gates passed. G0 fails to separate normal clocks under unit lapse on common slices. The 117 rows below include grids, controls and numerical repeats. They are neither independent observations nor 117 cosmological solutions. The 601 G0 samples check algebraic identities and carry no convergence weight.

| Experiment | Rows | Result at finest resolution |
|---|---:|---|
| E01 | 60 | Maximum absolute Jacobian error 0.05119. Differential profiles with absolute spin 8 fold at both sampled times. All retain central material. |
| E02 | 9 | At G = 1 the scale reaches 1.07980 at t = 1 with speed −0.31968. Maximum energy error 1.48 × 10⁻⁶ or smaller. |
| E03 | 24 | Worst relative pressure-gradient error 0.00233 and final field error 0.00476, rounded upward. |
| E04 | 24 | Worst relative gradient error 0.00226 and final field error 0.00467, rounded upward. Peak load about 711 in waveform units. |
| G0 | separate | Clock deviation at most 1.12 × 10⁻¹⁶. Normal clocks agree exactly for this unit lapse. |

## How to read the runs

**E01.** The free map has cylindrical radius S² = s²[a² + (tΩ)²] and height Z = az, with a = 1 + 0.5t. The volume ratio J = a d(S²)/d(s²) is positive at the center. Once the minimum goes negative, multiple initial radii can map to the same final radius. A single inverse Jacobian then gives invalid density. Do not interpret a fold as a toroidal void. The rigid limit recovers the earlier control.

**E02.** Newtonian spherical gravity gives r(t,q) = a(t)q and a″ = −G/a² before shell crossing. Specific surface energy is a′²/2 − G/a. Velocity Verlet evolves this self-consistent uniform family. G = 0 coasts to 1.5. G = 0.25 retains positive speed 0.32605. G = 1 reverses direction while its scale remains positive. At each recorded step ∂r/∂q = a > 0 by the minimum-scale check. Ordering follows identically in this family and was not logged separately. This excludes a claim of inevitable continued expansion from the chosen initial speed alone.

**E03–E04.** The spherical potential gives pressure perturbation −φ_t and radial velocity φ_r. The exact reflected pulse has ψ = 0 at the regular center or ψ_x = 2ψ at R = 1/2. At the wall F + Q = 2B′ and F′ − Q′ = 4B′. Consequently the wall peak is 6400/9 in the chosen normalization. A stationary wall absorbs no mechanical work because its velocity vanishes. Its support is supplied externally. Amplitudes are normalized linear responses, scalable by an arbitrarily small factor. No nonlinear stability, terrestrial safety threshold or gravitational coupling follows.

**G0.** The [source audit](../17-core-geometry.md) was added after the run. Its first auxiliary test used an incorrectly transcribed decimal (−0.84674072265625). Exact substitution gives −3465/4096. The corrected test checks the sign and a second calculation using differences of the mass function. No frozen criterion or production output changed. Fifteen local tests passed after correction. Both reviews reproduced the original record. See the [disposition and replay archive](../19-review-disposition.md).
