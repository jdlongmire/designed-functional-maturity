# 17. A regular core inside an expanding exterior

**G0 · Restricted analytical result.** A smooth kinematic interpolation exists. This example fails two physical requirements for an ordinary supported clock-separating mechanism. No global white-hole solution is claimed.

## Construction and elapsed time

Use dimensionless units c = G = 1, signature (−,+,+,+), areal radius r and a constant H = 1/4. Earth is idealized as a central test worldline. The metric omits Earth's own gravity, rotation and matter. Set

    ds² = −dt² + (dr − v dt)² + r² dΩ²
    v = Hr f(r)
    u = clamp(r − 1, 0, 1)
    f = 10u³ − 15u⁴ + 6u⁵.

The core through r = 1 is flat. The exterior from r = 2 is a flat-slicing de Sitter patch, seen by substituting r = exp(Ht)χ. The interpolant has two continuous derivatives at the boundaries. The radial metric block has determinant −1. No coordinate singularity occurs at v = 1.

Radial null speeds are v ± 1. With the stated normalization the spherical null expansions are 2(v ± 1)/r. At r = 4 the ingoing expansion vanishes. For r > 4 both are positive. This local anti-trapping criterion cannot identify a white-hole event horizon or a past singularity. An ordinary inward signal starting beyond r = 4 cannot approach the core while this stationary field persists. A finite transition would need new ray tracing.

The unit normals have dr/dt = v. Substitution gives dτ = dt throughout. The center and exterior normal observers therefore record exactly equal elapsed proper times between common t slices. Pure expansion under this prescription cannot supply the required differential. This result depends on the physical choice of endpoints and observers. An arbitrary coordinate relabeling cannot change their elapsed times.

## Source test added after the frozen run

This follow-up is an analytical audit outside the predeclared numerical gates. In the transition v < 1. Set F = 1 − v² and dT = dt + v dr/F. The line element becomes diagonal with radial coefficients −F and 1/F. Writing m = rv²/2 gives F = 1 − 2m/r. For the effective stress tensor from the Einstein equation, direct differentiation gives

    8πρ = (1 − F − rF′)/r² = 2m′/r²
    8πp_r = −8πρ
    8πp_t = F″/2 + F′/r = −m″/r
    8π(ρ + p_t) = −(r/2)(8πρ)′.

**Correction, 23 December 2026.** The [original account](https://github.com/jdlongmire/designed-functional-maturity/blob/6ebb7764092fefc29448ddb5eb4ec564ff422e67/cosmological-model/work-packages/WP-041/17-core-geometry.md) omitted the overshoot. The quintic profile gives 8πρ = H²(3f² + 2rff′). It rises from zero to about 0.366671 at r ≈ 1.703411 and falls to the exterior 3/16. The radial null sum vanishes identically. The tangential null sum is negative on the rising portion, zero at the interior maximum and positive during the decline. A tangential null vector there measures negative null energy. At r = 3/2, f = 1/2, f′ = 15/8 and f″ = 0, giving **8π(ρ + p_t) = −3465/4096**. The revised post-run test verifies the exact fraction, checks the sign and compares the analytic expression to independent centered differences of m. Separating a constant cosmological term leaves the null sum unchanged.

This rejects ordinary null-energy-respecting support in this static one-function family with a density rise in the static region. It imposes no general prohibition on maintained boundaries or geometries with independent lapse and stresses. Invoking maintenance alone supplies no computed exterior source or signal history.

### Scope of rejection after independent review

For any future timelike curve between the common G0 slices,

    (dτ/dt)² = 1 − (dr/dt − v)² − r² |dΩ/dt|² ≤ 1.

The angular norm is on the unit sphere. The central clock attains equality. Any exterior observer moving relative to the normal flow loses elapsed time for that portion of the path. This extends the normal-clock result to all such observers under unit lapse. It says nothing about differently paired physical endpoints or a dynamically derived nonuniform lapse.

For every smooth static one-function transition with the stated zero-density center, positive exterior density and transition inside the static patch, the mean value theorem forces positive density slope somewhere. Hence the tangential null energy condition fails somewhere. Its most negative **8π**-weighted value for the quintic is approximately −0.846076 near r = 1.502506. The exact midpoint value is distinct. These extrema come from differentiating the displayed density and null sum in 1 < r < 2.

In the restricted continuous-F thin limit, a positive step in density contributes −r[ρ]δ/2 to the tangential sum in this radial coordinate. A direct jump from a flat core to pure de Sitter at nonzero radius changes F itself. Such a junction requires separate induced-metric and surface-stress calculations. The distributional argument cannot dispose of arbitrary Israel shells.

The surface r = 4 is the de Sitter Hubble radius and the stationary exterior's cosmological horizon if continued indefinitely. Anti-trapping alone is common to expanding FLRW geometries. F4 requires explicit propagation after any finite release, including the [SN 1987A history](04-temporal-differentiation.md).

## Next mathematical gate
See the [restricted G1 source calculation](20-static-shell.md).

For G1 consider ds² = −N²dt² + A²(dr − v dt)² + r²dΩ². Require positive N,A and regular center. Normal clocks obey dτ = N dt and radial light follows dr/dt = v ± N/A. Pair deployment and release using physically declared surfaces. Derive lapse, radial scale and shift with sources, constraints and boundary fluxes. Test energy conditions, pressure work and perturbation stability. No target clock ratio may be inserted and counted as a prediction. WP-039's open center mode and independent evaluation remain separate gates.

## P17–P20 measurement plan

- **P17.** In an FLRW exterior control evolve the photon-baryon fluid from a specified scale factor a_i. Evaluate the accrued comoving sound distance ∫ c_s da/(a²H) through decoupling, with c_s = c/√[3(1 + 3ρ_b/(4ρ_γ))] in tight coupling. Account separately for any initial acoustic phase. Predict the angular sound scale using comoving angular distance, then solve for the full temperature and E-mode transfer functions. A uniform plasma alone supplies no peak pattern. A fitted sound angle cannot certify phases, diffusion damping or peak ratios.
- **P18.** Trace each null wave vector k across the proposed interface. Evaluate 1+z = (−u·k)_emit/(−u·k)_receive. In collisionless achromatic transport, T_receive = T_emit/(1+z). Separate monopole shift, kinematic dipole, higher multipoles and spectral distortions. Perturb the observer offset and axis. Use a common mask and foreground model.
- **P19.** At release match induced geometry and extrinsic curvature or specify the surface source with sign conventions. Check conservation, redshift and timelike messenger histories across a common boundary prescription. Test terrestrial tides and relative orbital data after release.
- **P20.** Predict a scale- and mode-dependent transfer matrix from a specified early perturbation basis to late tracer amplitudes. Freeze signs, suppression bands, observable lower bounds and covariance before testing unseen polarization or spin data. Charge any fitted damping law. A null signal outside measured sensitivity cannot discriminate.

These plans require new calculations. The acoustic pulse in E03–E04 has no recombination physics. See [primary sources](12-literature-review.md).
