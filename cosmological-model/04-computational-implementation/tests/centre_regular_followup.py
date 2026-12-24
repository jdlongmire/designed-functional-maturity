"""WP-039 centre-regularity follow-up diagnostic (EP01).

Question: is the parasitic centre mode found in PR105/PR111 eliminated by
the analytic centre limit g[0]=2*(phi[1]-phi[0])/h**2 in solvers/radial.py
at finer grids (n=1200, n=1600) and extended horizon (t=2.0), or does the
centre closure need replacement?

Diagnostics mirror tests/extended_radiation_control.py exactly for the
global quantities (same profile, outer=2, mask r<=1.5, same em/eg
definitions) so results are comparable with the PR111 sequence
eg = 2.048e-07 / 5.205e-08 / 1.302e-08 at n = 200 / 400 / 800, t = 1.
Centre quantities restrict the metric residual to grid indices 0..5.
This script prints numbers only; pass/fail is judged against the
predeclared criteria in centre-regularity-followup.md.
"""
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "solvers"))
from coupled_pressure_control import initial
from radial import evolve


def diagnose(n, end):
    r, s, fields, d = evolve(n, end=end, outer=2., initial=initial)
    em = eg = 0.
    eg_centre = eg_centre_early = eg_centre_late = 0.
    for t, y in zip(s.t, s.y.T):
        A, V, Q, B, rho, Rp, N, G = fields(y)
        assert np.all(np.isfinite(y)) and min(rho) > 0 and min(Rp) > 0
        resid = np.abs(G**2 - 1 - r*r*V*V + 2*r*r*Q/A)
        mask = r <= 1.5
        em = max(em, np.max(np.abs(((3*Q + r*d(Q)) / (4*np.pi*A*A*Rp) / rho - 1)[mask])))
        eg = max(eg, np.max(resid[mask]))
        ec = np.max(resid[:6])
        eg_centre = max(eg_centre, ec)
        if t <= 0.5:
            eg_centre_early = max(eg_centre_early, ec)
        if t >= 0.75 * end:
            eg_centre_late = max(eg_centre_late, ec)
    print(f"n={n} end={end} em={em:.10e} eg={eg:.10e} "
          f"eg_centre={eg_centre:.10e} eg_centre_early={eg_centre_early:.10e} "
          f"eg_centre_late={eg_centre_late:.10e}", flush=True)
    return em, eg, eg_centre, eg_centre_early, eg_centre_late


if __name__ == "__main__":
    for n in (800, 1200, 1600):
        diagnose(n, 1.0)
    for n in (1200, 1600):
        diagnose(n, 2.0)
