# 20. G1 analytical screen for a finite-thickness static shell

**Conditional result for review · 23 December 2026.** How much more time can an exterior clock record than a central clock? For the radial-pressure-free shell below, the ratio is at most **√3 b/a**, where a and b are the inner and outer areal radii. With b = 2a this allows at most about 3.46 exterior days per terrestrial day. This example illustrates a bound. No radius ratio or exterior duration has been inferred.

## S1. Source class and regularity

Use c = G = 1. Declare a constant Λ ≥ 0 on both sides, a regular empty center, and a static anisotropic layer supported on 0 < a ≤ r ≤ b with nonnegative continuously differentiable density vanishing at both edges, radial pressure pᵣ = 0 and zero heat flux. Require the material null, weak and dominant energy conditions and 2pₜ ≤ ρ. Allow tangential tension inside those bounds. Require Λb² < 1 and a connected static region with increasing areal radius. Exclude surface sheets, rotation, time dependence, gravitational backreaction of clocks and radiative loads and any fitted lapse. This equilibrium source prescription supplies no dynamical equation of state or stability claim.

In the static orthogonal frame set v = 0. With F = 1 − 2m/r − Λr²/3, write

    ds² = −exp(2ν) dT² + dr²/F + r² dΩ²
    m′ = 4πr²ρ,   m(0) = 0,   A = 1/√F,   N = exp(ν)
    rν′ = (m/r − Λr²/3)/F
    pₜ = ρ rν′/2.

The time and radial Einstein equations give the first two radial relations. Radial stress conservation gives the last. The static momentum constraint vanishes. Hence a density and Λ fix the lapse up to one common time normalization. Hold m = 0 inside and m = M outside. The inner lapse is proportional to √(1 − Λr²/3), so A(0) = 1, N′(0) = 0 and the center is regular. A flat vacuum core is the Λ = 0 case.

## S2. Interfaces

Both faces are timelike. Take a common outward unit normal toward increasing r on either side, jump equal to exterior minus interior and K defined by projection of ∇n. Match N and F continuously. K^τ_τ = √F ν′ and K^θ_θ = K^φ_φ = √F/r agree because m and pᵣ are continuous. Thus 8πSᵃ_b = −([Kᵃ_b] − δᵃ_b[K]) = 0. Static material fluxes and pressure work vanish. A release into a different evolving exterior still needs its own induced data, constraints, energy flux and stress matching under P19.

## S3. Derivation of the cap

Set u = m/r and z = Λr²/3. Wherever matter is present, 2pₜ ≤ ρ requires rν′ ≤ 1. Since F > 0 this gives **3u ≤ 1**. The bound extends across vacuum gaps since m is constant there. It also holds in the exterior. Inside b, F ≥ 1/3 − z > 0. Moreover rν′ ≥ −1 follows from 1 − u − 2z ≥ 0. Thus |pₜ| ≤ ρ/2 and the material energy conditions hold. The nonnegative cosmological term separately saturates the null condition.

Andréasson and Böhmer (2009, Theorem 1, eq. 2.14) give, for regular static sources with nonnegative density and radial pressure and pᵣ + 2pₜ ≤ ρ, at λ = Λr² ≤ 1,

    u ≤ (2 − 3λ + 2√(1+3λ))/9.

This decreases from 4/9 to 1/3 on [0,1]. The stronger local cap here uses pᵣ = 0 and conservation explicitly. A surface compactness bound alone does not fix a central lapse.

Normalize N = √F outside. At the core edge N(a)/N(0) = √(1 − Λa²/3) ≤ 1. Through the layer integrate d ln N/d ln r ≤ 1 to obtain N(b)/N(a) ≤ b/a. For any static exterior receiver radius rₑ ≥ b before the horizon,

    F(rₑ) ≤ 1,   and
    (u−z)/(1−2u−z) ≤ u/(1−2u),

since the right side minus the left is z(1−3u)/[(1−2u)F] ≥ 0. Integrating with u = M/r gives

    N(rₑ)/N(b) ≤ √[(1−2M/rₑ)/(1−2M/b)] ≤ √3.
    Δτₑ/Δτ₀ ≤ √(1−Λa²/3) (b/a) √3 ≤ √3 b/a.

**Tighter subclass.** If 2M < a, monotonicity of u/(1−2u) allows replacing m(r) by M throughout a ≤ r ≤ rₑ. One integration then gives Δτₑ/Δτ₀ ≤ 1/√(1−2M/a). Use the smaller applicable upper bound.

**Sign check.** At Λ = 0 any nonzero allowed shell gives a positive exterior lapse advantage. For example take m = M(10s³ − 15s⁴ + 6s⁵), s clamped from (r−a)/(b−a) into [0,1], M = a/6. Then u ≤ 1/6 and the tighter bound is √(3/2). This is a constructive static example of the required sign only. For positive Λ the sign requires a separate check.

## S4. Clock pairing and exclusion

Use a central observer sending the first and last radial timing pulses 86,400 s apart to the same receiver held at fixed areal radius. Pair emission events to reception events. In the static interval the travel delay ∫dr/(N√F) is identical for the two pulses and cancels. Equivalently bound the interval by outgoing null hypersurfaces. The solution must remain static through both receptions. These are operational comparison events, with no claim that the actual deployment and commissioning surfaces coincide with them.

For independently specified exterior duration D_ext require D_ext/86,400 s ≤ √3 b/a under that pairing. A larger required ratio excludes this configuration. Conversely b/a ≥ D_ext/(√3 × 86,400 s) is necessary and insufficient. The superseded 13.8 Gyr sensitivity case alone would require b/a ≥ 2.91 × 10¹² approximately (365.25 days per year). No fixed duration governs DFM. No finite universal ratio follows here if b/a is unbounded. A static clock in Schwarzschild–de Sitter is not an expanding cosmic fluid clock. Relating them and establishing the later 50–60 kyr reference interval remain open.

## S5–S6. Radiation, causality and outstanding tests

For conserved photon Killing energy, received frequency at the center divided by emitted frequency at rₑ equals Q = N(rₑ)/N(0). In static thermal equilibrium T₀ = Q Tₑ and blackbody energy density scales as Q⁴. Isotropic equilibrium gives zero net flux. For a fully illuminated absorbing plane with an isotropic incident hemisphere, one-sided irradiance is σ_SB (Q Tₑ)⁴ and exposure is that value times 86,400 s if steady. Real transient loads require angular coverage, transmission, opacity, duration and backreaction. No protected temperature or flux ceiling has been supplied. No shielding action is assumed. This is an unresolved F3/F5 cost.

Inside the shell and core F stays positive. For Λ > 0 terminate the receiver domain before the outer root F = 0. Reject any claimed static signal link crossing that horizon without a separate dynamical history. For Λ = 0 the formal Schwarzschild radius lies inside the replaced region. No white-hole horizon is inferred. Trace actual photon and massive-particle emission and arrival histories independently before invoking F4.

No evolution or fitting was run. Stability, nonradial modes, release, nonzero radial pressure and a maintained terrestrial environment remain unresolved. The [WP-039](../WP-039-causal-propagation-boundary-stability.md) center and independent-evaluation gates remain separate. The broader thick-shell problem is open outside these assumptions.

Primary comparison: Andréasson, H. and Böhmer, C.G. (2009), [Bounds on M/R for static objects with a positive cosmological constant](https://arxiv.org/pdf/0904.2497), pp. 4–5. High confidence in the cited theorem. The lapse bound above is a new calculation in this package, pending independent review. No novelty claim.
