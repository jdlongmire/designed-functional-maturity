# 22. G1 with two moving boundaries

23 December 2026 · Analytical family F control · Conditional derivation awaiting independent review

**Question.** Can an outward moving gravitating layer and a comoving cosmological receiver generate a large exterior clock interval for a single day at the center? For the expanding unbound dust branch defined below, two central pulses separated by 86,400 seconds arrive at the comoving boundary less than **230,400 seconds (64 hours)** apart. The result concerns these paired events. Neither the age of the exterior nor the elapsed time between unspecified commissioning surfaces is bounded by this calculation.

## What changes from the static calculation?

[Section 20](20-static-shell.md) holds both the matter layer and receiver at fixed radii. Here both move. The source also changes from a finite layer supported by tangential stresses to a pressureless surface. The two bounds cannot be compared as a controlled test of motion alone. This combines the earlier [exterior junction](../../10-verification-validation/historical-screens/junction-control.md) and [shell dynamics](../../10-verification-validation/historical-screens/shell-dynamics-control.md) with a different prescription for pairing events. No coupling simulation, data fit or replacement of the maintained-boundary baseline is involved.

## S1–S2. Fix the source and the junctions

Use G = c = 1, signature (−,+,+,+) and zero cosmological constant. Require the following regions in order of increasing areal radius.

1. A Minkowski cavity with a test clock at the regular center. Its time is t. The lapse and radial coefficient are unity and the shift vanishes.
2. An infinitesimally thin, transparent dust shell at R with proper time s, rest mass μ > 0 and surface density σ = μ/(4πR²). Pressure and matter exchange vanish. The surface obeys the null, weak and dominant energy conditions.
3. A Schwarzschild vacuum gap of mass M > 0, time T and F(r) = 1 − 2M/r. The radial line element is −F dT² + dr²/F.
4. A spatially flat expanding FLRW dust region beginning at a comoving boundary B = a(τ)χ_b. The receiver rides on that boundary, with τ the exterior dust proper time. Positive-density dust satisfies all three stated energy conditions.

Restrict every link to an interval where the two surfaces are ordered, timelike and outside 2M, with no collisions or horizon crossings. Only the segment of the solution needed for the signals is assumed. A globally extended past, white-hole horizon, stable Earth and eventual release have not been derived. Test pulses carry negligible stress.

Choose both normals toward increasing r and jumps as outer minus inner. With K the projected derivative of the normal, 8πSᵃ_b = −([Kᵃ_b] − δᵃ_b[K]). Put v = dR/ds > 0, β₋ = √(1+v²), β₊ = √(F(R)+v²). Normalization gives dt/ds = β₋ and dT/ds = β₊/F(R). The angular curvature on each side is β/R. Consequently

    β₋ − β₊ = μ/R = d
    β₋ + β₊ = 2M/μ = 2e
    β₋ = e + d/2,   β₊ = e − d/2,   v² = (e + d/2)² − 1.

The sum follows from the difference of squares. Surface conservation fixes μ and differentiation gives dv/ds = −μβ₋/(2R²), consistent with the pressureless junction. Select e ≥ 1, the marginally bound and unbound expanding branches. The zero of F is outside our coordinate domain. In particular 0 < d < 1/(2e) ≤ 1/2. The positive β signs exclude a reversed-normal or wormhole branch.

At B use a Darmois junction with no additional layer. Mass compensation M = 4πρ B³/3 is constant by dust conservation. The flat Friedmann equation and normalization imply

    w = dB/dτ = √(2M/B),    0 < w < 1,    dT/dτ = 1/F(B).

Both angular curvatures equal 1/B since √(F(B)+w²) = 1. Both time components vanish for the geodesic boundary. Neither interface exchanges material with the vacuum gap. This exact time-dependent construction has no adjustable relative clock normalization.

## S3–S4. Outgoing pulses and the bound

Emit successive pulses at r = 0. Each crosses the inner surface at s and reaches the outer surface at τ. Use outgoing labels u = t − r in the cavity and U = T − r* in the gap, with dr*/dr = 1/F. At the origin u equals emission proper time. Only derivatives enter, so arbitrary origins of t and T cancel.

    At R:  du/ds = β₋ − v = 1/(β₋ + v)
           dU/ds = (β₊ − v)/F(R) = 1/(β₊ + v)
    At B:  dU/dτ = (1 − w)/F(B) = 1/(1 + w).

U is constant along each outgoing ray in the gap. The same ray connects two distinct crossing events. Evaluate v and d at the shell crossing, w at reception. By the chain rule,

    Q_out = dτ_receive/du_emit = (1+w)(β₋+v)/(β₊+v)
          = (1+w)[1 + d/(e − d/2 + v)].

The second term in brackets is bounded without choosing a trajectory by hand. Since e ≥ 1,

    v² ≥ d + d²/4 ≥ 9d²/4      for d ≤ 1/2,
    e − d/2 + v ≥ e + d ≥ 3d.

Hence 1 < Q_out < 8/3. Integration over any complete uninterrupted train with central emission interval D₀ gives D₀ < D_receive < (8/3)D₀. This is an upper bound. No optimized maximum over globally admissible histories is claimed.

**Local example.** For μ = M with R = 6M at the inner crossing, v = 5/12, β₋ = 13/12 and β₊ = 11/12. Take B = 8M at reception, so w = 1/2. These radii can be assigned along one outgoing ray by choosing each trajectory's integration constant at the same U. Both timelike surfaces vary smoothly and retain their ordering in a neighborhood of that ray. The instantaneous interval ratio is 27/16. This supplies a local example, with no assumption of that constant ratio over a day.

**Implication for P19.** If a version identifies its two external milestones with these boundary receptions and independently requires at least 64 hours between them for a 24-hour central interval, reject that version. If the milestones are different, derive their mapping separately. The baseline sets no fixed external duration. The test says nothing about additional propagation through FLRW to a more distant receiver, or an unspecified Designer-mediated transition.

## S5–S6. Reverse signals and radar time

For an incoming train use V = T + r* and the central arrival label t + r. At B, dV/dτ = 1/(1−w). At the subsequent inner crossing, dV/ds = 1/(β₊−v) and d(t+r)/ds = 1/(β₋−v). Thus

    Q_in = dτ_boundary_emission/dt_center_reception
         = (1−w)(β₋−v)/(β₊−v).

This is also the central received frequency divided by the boundary emitted frequency for a narrow-band incoming train. It can differ from Q_out. No incoming bound follows merely by reversing the outgoing inequality. For a narrow thermal beam, temperature scales by Q_in along the ray under collisionless transport. Converting to heat load needs the incident angular and spectral distribution, time dependence, absorption, shielding and duration. No thermal clearance follows. Material flux vanishes in this idealization. Real radiation and its backreaction require a separate stress ledger.

An independent pairing uses ideal instantaneous echoes at B. For an echo event at τ let t₋ and t₊ be central emission and return times. Define radar time t_rad = (t₋ + t₊)/2. Differentiate along the sequence of echo events:

    dτ/dt_rad = 2/(1/Q_out + 1/Q_in) < 2 Q_out < 16/3.

The shell samples on the two legs generally differ. Only w is evaluated at the common reflection. Both Jacobians are positive outside 2M. The loose radar ceiling is 128 hours per 24 hours of central radar time, provided both legs exist. The central emission and return may extend beyond any specified deployment window. This is a consistency check on pairing sensitivity, not a second age estimate.

Outside 2M, outward rays overtake timelike boundaries if the domain lasts through reception. Inward rays require the gap and cavity to persist through return. Freeze a domain of dependence and check both intersections before using any finite clock pair. Massive messengers require timelike propagation. No claim about SN 1987A, the microwave background or orbital stability follows.

## Audit limits and next decision

The small-mass limit at fixed radii and e = 1 gives Q_out → 1 as d,w → 0. The apparent Schwarzschild time divergence as R approaches 2M cancels from the outgoing observable. That cancellation does not prove the physical mechanism can pass through a horizon. In the excluded slow, bound case e < 1 the proof fails at v² ≥ d + d²/4. Pressure, nonzero Λ, energy exchange, rotation or a different receiver also require new calculations. Charge each as a distinct selection in the [ledger](16-remodeling.md).

The [algebra tests](simulations/test_g1_expanding.py) check identities and signs on exact inputs. They are neither worldline integration nor independent confirmation. Independent review should derive both junctions with a consistent normal, recompute the two directional clock maps, and challenge the scope of the integral bound. Verify any proposed release by matching its actual hypersurfaces and checking stability before attributing physical significance. The [E05 draft](21-conservation-draft.md) remains gated.

## Sources and provenance

- Nakamura, K., Oshiro, Y. and Tomimatsu, A. (1995), [Quantum Formation of Black Hole and Wormhole in Gravitational Collapse of a Dust Shell](https://arxiv.org/abs/gr-qc/9506032), section II. Classical thin dust shell conventions only. The calculation here chooses an expanding branch and uses no quantum-collapse claim.
- Giulini, D. (2013), [Does cosmological expansion affect local physics?](https://arxiv.org/abs/1306.0374), discussion of Einstein–Straus vacuoles. Review source for context. The mass compensation and boundary equations are derived above and in the prior DFM junction screen.

The compounded timing inequalities are conditional calculations within WP-041. No literature priority or independent validation is claimed.
