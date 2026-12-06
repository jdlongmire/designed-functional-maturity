# EP01 extended-duration stability control (WP-039 Gate 6)

Predeclared design (frozen before execution): coupled compensated perturbation evolved to t=1.0, five times the PR104 horizon, at n=200,400. Stop/report conditions: solver success at both resolutions; density strictly positive and Rp strictly positive (no shell crossing) at every output time; mass constraint residual em and Hamiltonian residual eg (coupled_pressure_control formulas, mask r<=.8) below the new-test engineering bounds em < 1e-2 and eg < 1e-3 over the whole run. These bounds are stop conditions for this horizon, not relaxations of any earlier test's thresholds.

## Execution record (2026-12-06, thinx-muse, Python 3 with SciPy): criteria met

n=200: min rho 0.013191504220606663, min Rp 1.0, em 1.0845116954039113e-05, eg 4.00334366573718e-07.
n=400: min rho 0.013191697356644792, min Rp 1.0, em 2.7127308628305258e-06, eg 1.3454926324047399e-05.

All conditions met at both resolutions over t=1.0 for this benchmark. Note the separate PR105 extended radiation control failure at n=800 is a different control (different initial data and horizon handling) and is dispositioned separately; this record does not bear on it. No empirical or commissioning claim follows.
