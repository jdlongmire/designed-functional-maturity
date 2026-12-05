# Initialization-state control (2026-12-04)

Status: numerical control executed; admissible physical boundary not established. Parent: [finite-boundary revision](../02-model-architecture/finite-boundary-revision.md).

## State specification and gates
Specify a_i, H_i, matter/radiation/vacuum inventories, curvature, elemental composition, entropy and phase-space distributions, stellar and galactic populations, metric and extrinsic curvature, perturbations and radiation distribution. For a flat homogeneous control, H_i is constrained by total density; it is not an independent fitting parameter. General geometry must satisfy Hamiltonian and momentum constraints and conservation. Specify commissioned functions independently of target age; inventory composition, structure, and radiation jointly. No arbitrary event records or target-specific initial states. A scale factor alone is not a maturity measure. A later boundary on a conventional solution is a sensitivity control, not an independently generated DFM state.

## Executed control
Run python dfm_friedmann.py with SciPy installed. Illustrative H0=67.4 km/s/Mpc, Om=0.315, Or=0.000092, OL=1-Om-Or, flat. No primary-source parameter fit claimed. Present normalization a=1; commissioning approximated as a_f=1 for sensitivity only. Distinguish commissioning from present in next iteration. Radiation/matter/vacuum are effective components; no perturbation or thermal solver. T_C=integral da/(a H), comoving radial null reach D=integral c da/(a^2 H). Q=T_C/86400 s is required clock ratio, not a physical mechanism. z_label=1/a_i-1 is a conventional scale-factor label, not necessarily an observed redshift.

ai,z_label,T_Gyr,ratio,comoving_Mpc
```
0.001,999,13.790263,5.0368935e+12,13845.662
0.01,99,13.77406,5.0309753e+12,12807.401
0.1,9,13.24818,4.8388977e+12,9396.5798
0.25,3,11.652263,4.2559892e+12,6504.5879
0.5,1,7.9499455,2.9037176e+12,3400.936
0.75,0.333333,3.8490264,1.4058569e+12,1361.5285
0.9,0.111111,1.4883449,5.4361799e+11,481.00125
0.99,0.010101,0.1454551,5.3127477e+10,44.821416
0.999,0.001001,0.014511128,5.3001893e+09,4.4513582
```
Local execution passed analytic dust duration and null reach, tolerance convergence, zero duration and interval additivity tests. No physical geometry or empirical validation.

## Interpretation and next gates
Late initialization reduces both elapsed duration and causal reach. Even a_i=.999 requires Q~5.3e9 under this control. A common FLRW domain cannot realize differential comoving proper time. Causal reach must be assessed jointly with genuine source histories and commissioning geometry; no assumption that a photon emitted after initialization can reach Earth across arbitrary distances. For a post-commissioning FLRW runtime, determine a_f from integral[a_f,1] da/(aH)=runtime duration, only if common cosmic proper time is justified. Constrain initial state independently, including CMB and elemental provenance, then screen geometry and messenger propagation. No claim that any row is admissible or explains Hubble tension, dark matter or dark energy.
