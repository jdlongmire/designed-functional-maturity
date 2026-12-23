# 15. Frozen first controls for E01–E04 and the core metric

23 December 2026 · v1 · Freeze before execution. Dimensionless diagnostic experiments only. Use Python standard library, double precision. Each mechanism has a separate control. No combination, observational parameters or claims of cosmic viability. Keep failures and reissue thresholds under a new version if needed.

## E01 · Differential rotation

Free stream the filled unit ball with initial radial speed 0.5r and angular velocity Ω(s) = w/(1 + 4s²) about z, s the cylindrical radius. Compare rigid rotation Ω=w and no rotation. Sample w = 0, ±2, ±8 at t = 1,2 and 100,200,400 equal intervals in s. Compare analytic cylindrical Jacobian with a centered difference of squared final cylindrical radius on interior points. Require maximum absolute error below 0.1 at finest resolution and at least threefold reduction per doubling for nonzero differential profiles. Require sign invariance under spin reversal. Record nonpositive Jacobians as folds invalidating a single-stream density. A positive central Jacobian retains central material. No fold alone establishes a cavity.

## E02 · Self-gravity

Use a uniform pressureless spherical cloud with initial radius and mass 1, initial H = 0.5. Before crossing, enclosed mass at label q is q³. Compare G = 0, 0.25, 1 through t = 1, at 50,100,200 equal time steps using velocity Verlet. Track minimum scale, final speed, energy and ordering. Require positive scale, coasting error below 1e−12 for G = 0, maximum specific energy error below 1e−4 at 200 steps, and improvement by a factor above 3 at each refinement for G > 0. Negative speed denotes turnaround. No pressure, rotation or cosmological background.

## E03 and E04 · Pressure and maintained inner boundary

Use linear spherical acoustics of unit density and sound speed. Let ψ = rφ, with velocity potential φ, x = r − R. Solve ψ_tt = ψ_xx. E03 uses R = 0 with regular center ψ = 0. E04 uses R = 0.5 with a fixed rigid wall ψ_x = ψ/R. This enforces zero normal velocity. The wall supplies support. Measure its pressure load, without claiming stability of wall material.

Let B(y) = [max(0,1−((y−1)/0.3)²)]⁸, F = B′ + 2B. Exact solution ψ = F(t+x) + Q(t−x), Q = −F at a regular center or B′ − 2B at the wall. Launch the identical incoming pulse at t = 0. Evolve to t = 1.5. Check both pressure gradients before reflection and reflected fields after it. Use centered second differences and leapfrog with a centered Robin ghost cell. Use 80,160,320 intervals per unit distance, Courant numbers 0.5 and 0.25, lengths 3 and 4, fixed-zero and zero-derivative outer conditions. Neither boundary is causally reached by the exact wave.

At t = 0.25 require relative L2 error below 0.03 at finest spacing for ∂r(−φ_t) sampled at 0.3 ≤ x ≤ 1.2. At t = 1.5 require relative L2 error in ψ below 0.01 at finest spacing and improvement by more than 3 per doubling. Matched final relative errors across outer choices must agree within 1e−8. E04 peak absolute wall pressure must be positive and agree within 2% of the exact waveform peak on the finest sampled time grid. Any unresolved boundary sensitivity blocks extension. No transfer of these thresholds to WP-039.

## Geometry G0

Use unit lapse, flat radial slices, outward shift flow v = H r f(r) in units c = 1. Use a quintic smoothstep from 0 to 1 over 1 < r < 2. Set H = 0.25 and sample 0 ≤ r ≤ 6. Verify center regularity, endpoint continuity through second derivative, exterior Hubble flow, null directions at r = 4, and equal proper time along normal observers to 1e−12. Reject this ansatz as a source of clock separation if both normal clocks accumulate equal intervals between common slices. Preserve the result even if other tests pass.

## Decision

Record each numerical test independently of the physical claim. No choice of code tolerance establishes a physical bound. E05 requires independent review of these diagnostics and new conservation tests. E06–E08 require separately frozen protocols.
