"""EP01 direct propagation-speed diagnostic (WP-039 Gate 2b).

Predeclared: evolve the coupled compensated perturbation and a homogeneous
comparison state to t=.2 at n=200,400. Define the measured outer front as the
largest radius where the final relative density difference exceeds 1e-4
(primary; 1e-5 reported as sensitivity). Predict the front by integrating
dr/dt = N/(sqrt(3) B) from r=.7 using the corrected lapse indexing
(fields[6]=N, fields[3]=B) on the perturbed run. Acceptance, frozen before
execution: |measured-predicted| <= .01 at both resolutions; measured front
does not exceed predicted + .01; the two resolutions' measured fronts agree
within .01. This measures a numerical wavefront speed; the PR104 test by
contrast checks containment against a cone. Neither is a proof of
hyperbolicity.

EXECUTION RECORD (2026-12-06, thinx-muse): the predeclared .01 band at the
1e-4 threshold was NOT met (lag about -0.029 at both resolutions). The lag
is a detector artifact: the frozen benchmark pulse has vanishing amplitude
at its leading edge, so any finite-threshold front lags the characteristic
front, monotonically less as the threshold drops. The no-overshoot half of
the criteria was met at every threshold. No pass is claimed for the band
criterion; a sharper direct-speed measurable needs a benchmark with a
non-vanishing leading edge, which is a benchmark decision above owner
level. Full numbers in direct-propagation-speed.md.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import RegularGridInterpolator
sys.path.insert(0, str(Path(__file__).resolve().parent))
from coupled_pressure_control import initial
from radial import evolve

def homogeneous(r):
    Q = .5*np.ones_like(r)
    rho = (3*Q)/(4*np.pi)
    return np.array([np.ones_like(r), np.ones_like(r), Q,
                     1/np.sqrt(1+r*r-2*r*r*Q), rho])

def run(n):
    r, s, fields, d = evolve(n, end=.2, outer=1., initial=initial)
    rh, sh, fh, dh = evolve(n, end=.2, outer=1., initial=homogeneous)
    rho_p = fields(s.y[:, -1])[4]
    rho_h = fh(sh.y[:, -1])[4]
    rel = np.abs(rho_p-rho_h)/rho_h
    fronts = {th: r[rel > th].max() for th in (1e-3, 1e-4, 1e-5, 1e-6)}
    metrics = np.array([fields(y)[6]/(np.sqrt(3)*fields(y)[3]) for y in s.y.T])
    speed = RegularGridInterpolator((s.t, r), metrics, bounds_error=True)
    ray = solve_ivp(lambda t, x: [float(speed((t, x[0])))], (0, .2), [.7],
                    rtol=1e-9, atol=1e-11, max_step=.002)
    assert ray.success
    pred = ray.y[0, -1]
    print(n, "fronts", fronts, "predicted", pred,
          "lag(1e-4)", fronts[1e-4]-pred, flush=True)
    return fronts, pred

if __name__ == "__main__":
    f2, p2 = run(200)
    f4, p4 = run(400)
    # Recorded verdicts against the predeclared criteria (see the companion
    # document): the |measured-predicted| <= .01 band is NOT met at the
    # primary 1e-4 threshold; the no-overshoot criterion is met at every
    # threshold and resolution. This script is a diagnostic record, not a
    # pass gate; the failure and its diagnosis are recorded, not hidden.
    for f, p in ((f2, p2), (f4, p4)):
        print("band .01 met:", abs(f[1e-4]-p) <= .01,
              "| no overshoot:", f[1e-4] <= p + .01,
              "| resolution agreement:", abs(f4[1e-4]-f2[1e-4]) <= .01)
    print("direct propagation diagnostic: recorded (see .md for verdict)")
