# 21. E05 conservation and verification budget

**Draft for independent review only. No execution or solver implementation.** The corrected G0 record and G1 static calculation provide no clearance to evolve. This document is not a frozen protocol. Existing WP-039 gates, ownership and evaluation remain in force.

## Balance definitions

Specify the source, equations, gauge, volume measure, normals, units and closures before freezing. Use outward normals to the fluid domain at both faces. For each balance j archive a signed residual

    R_j = ΔQ_j + ∫(F_inner,j + F_outer,j) dt − ∫S_volume,j dt − W_maintenance,j.

Store inner and outer flux, source, pressure work, maintenance, cumulative residual and maximum absolute residual separately at each resolution. Choose either a boundary flux or a source for each exchange and count it once. A zero term requires a derivation. Demand both global balance and local constraint checks to expose cancellation.

| Item | Independent discriminating check |
|---|---|
| 1 · Mass and energy | In spherical comoving controls use a declared Misner–Sharp convention with Λ explicitly included or subtracted consistently. For a perfect fluid dM = −4πR²pᵣ dR. Integrate pressure work independently along each face and include derived heat or surface terms. Retain rest-current balance. For rotating geometry require a separately justified quasi-local or flux balance before use. No universal conserved total is assumed. |
| 2 · Momentum | Project stress conservation on specified frame directions including geometry sources. For an axial Killing field integrate its angular momentum current and both face torques. Archive linear momentum, angular momentum and core exchange separately. Without the symmetry derive the extra source terms. |
| 3 · Pressure work | In a Newtonian limit check internal energy against compression and heating, kinetic energy against pressure and gravity, and gravitational energy with a consistent boundary convention. Internal pressure transfers cancel in the sum. External work and flux must equal the change of the sum. |
| 4 · Constraints | Track Hamiltonian and all momentum constraints in normalized volume L2 and pointwise maximum norms including center and interface. Store density minima, shell ordering or mapping determinant, lapse and radial metric regularity. |
| 5 · Refinement | Proposed grids 100, 200 and 400 per fixed interval, Courant numbers 1/4 and 1/8, two independently varied outer radii and two causal boundary treatments. Freeze a common horizon within the cleared WP-039 range. Show incident and return characteristics reach the diagnostic region in time. Compare each closure to its own predicted response. |
| 6 · Controls | Pair each rotation law with a zero-spin run at identical resolution, mass profile, expansion and closure. Account for the changed rotational energy. Reverse spin as a consistency check. Retain each failure before changing any rule. |
| 7 · Separation | Respect the unresolved WP-039 center mode. No use of grids above 800 or times above 1.0 in its units pending clearance. The proposed smaller grids confer no permission. Require a physical mapping of length and time before invoking that comparison. |

## Error model and stops

Normalize each residual by a positive reference scale fixed from initial or manufactured data, including a nonzero scale for a zero-net-momentum control. For a smooth second-order method propose an upper tolerance

    T_j = C_space,j (h/L)² + C_time,j (Δt/T)² + C_round,j ε_machine N_ops.

Determine coefficients from independent manufactured solutions or analytical derivative bounds before production. Freeze them, the conservative operation count, norms, floors and physical acceptance limits in the published manifest. Separate spatial and temporal truncation by holding the other contribution negligible. Require at least threefold error reduction per halving in the resolved second-order range for each budget including angular momentum. Document a justified roundoff regime in advance. If nonsmooth flows are permitted, issue a separate protocol. Missing coefficients, unreachable boundaries or incomparable closures prevent execution.

Stop and archive on nonfinite state, invalid lapse or metric, negative material density, loss of shell ordering in a single-stream scheme, constraint or budget excess, missed causal contact or failed refinement. Preserve the exact code, protocol hash, inputs, versions, unfiltered outputs, signed diagnostics, failures and any rerun as distinct artifacts. Consistency checks include algebraic identities, zero-input cases and symmetry. They cannot discharge a discriminating gate.

## Release prerequisites

Resolve G1 source, physical endpoint, radiation and stability obligations for the selected configuration. Document the disposition of both earlier reviews and obtain independent assessment of this budget. Publish a dated, complete protocol with external acknowledgment before code exists. Confirm scope with WP-039 and the research principal before executing. E06–E08 and all observational testing remain gated.
