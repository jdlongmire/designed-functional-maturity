"""EP01 extended-duration stability control (WP-039 Gate 6).

Predeclared: coupled compensated perturbation evolved to t=1.0 (five times
the PR104 horizon) at n=200,400. Stop/report conditions, frozen before
execution: solver success at both resolutions; density strictly positive
and Rp strictly positive (no shell crossing) at every output time; mass
constraint residual em and Hamiltonian residual eg (formulas as in
coupled_pressure_control, mask r<=.8) remain below the engineering bounds
em < 1e-2 and eg < 1e-3 over the whole run. These bounds are new-test
engineering stop conditions for this horizon, not relaxations of any
earlier test's thresholds; actual maxima are printed regardless. No
empirical or commissioning claim follows.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from coupled_pressure_control import initial
from radial import evolve

def run(n):
    r, s, fields, d = evolve(n, end=1., outer=1., initial=initial)
    mask = r <= .8
    em = eg = 0.
    minrho = np.inf
    minrp = np.inf
    for y in s.y.T:
        A, V, Q, B, rho, Rp, N, G = fields(y)
        minrho = min(minrho, rho.min())
        minrp = min(minrp, Rp.min())
        em = max(em, np.max(np.abs(((3*Q+r*d(Q))/(4*np.pi*A*A*Rp)/rho-1)[mask])))
        eg = max(eg, np.max(np.abs((G**2-1-r*r*V*V+2*r*r*Q/A)[mask])))
    print(n, "min rho", minrho, "min Rp", minrp, "em", em, "eg", eg,
          flush=True)
    return minrho, minrp, em, eg

if __name__ == "__main__":
    for n in (200, 400):
        minrho, minrp, em, eg = run(n)
        assert minrho > 0 and minrp > 0
        assert em < 1e-2 and eg < 1e-3
    print("extended stability: criteria met")
