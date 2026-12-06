"""EP01 boundary/center interaction test (WP-039 Gate 3).

Predeclared: coupled perturbation, t=.2. Baseline n=400, outer=1, onesided
closure. Variants: outer=1.5 at n=600 (same spacing) and closure=flat at
n=400. Acceptance, frozen before execution: final-state interior difference
(r<=.8, all five fields) < 1e-5 for each variant against baseline (the PR103
precedent criterion); center region inside the corrected inner characteristic
cone minus .025 buffer, and the region beyond the corrected outer cone plus
.025 buffer, each show relative density contrast against the homogeneous
comparison state < 1e-5. This tests that center and outer boundary do not
contaminate the interior at this horizon; it is not a physical outer
matching condition.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import RegularGridInterpolator
sys.path.insert(0, str(Path(__file__).resolve().parent))
from coupled_pressure_control import initial
from radial import evolve
from direct_propagation_speed import homogeneous

def final_fields(n, outer, closure):
    r, s, fields, d = evolve(n, end=.2, outer=outer, initial=initial,
                             closure=closure)
    return r, s, fields

if __name__ == "__main__":
    r, s, fields = final_fields(400, 1., "onesided")
    base = s.y[:, -1].reshape(5, -1)
    mask = r <= .8
    for n, outer, closure in ((600, 1.5, "onesided"), (400, 1., "flat")):
        rv, sv, fv = final_fields(n, outer, closure)
        var = sv.y[:, -1].reshape(5, -1)
        diff = np.max(np.abs(base[:, mask]-var[:, :len(r)][:, mask]))
        print("variant", outer, closure, "interior diff", diff, flush=True)
        assert diff < 1e-5
    # Cone edges from the corrected characteristic speed on the baseline run.
    metrics = np.array([fields(y)[6]/(np.sqrt(3)*fields(y)[3]) for y in s.y.T])
    speed = RegularGridInterpolator((s.t, r), metrics, bounds_error=True)
    edges = []
    for sign, start in ((-1, .3), (1, .7)):
        ray = solve_ivp(lambda t, x: [sign*float(speed((t, x[0])))], (0, .2),
                        [start], rtol=1e-9, atol=1e-11, max_step=.002)
        assert ray.success
        edges.append(ray.y[0, -1])
    rh, sh, fh, dh = evolve(400, end=.2, outer=1., initial=homogeneous)
    rho = fields(s.y[:, -1])[4]
    rho_h = fh(sh.y[:, -1])[4]
    rel = np.abs(rho-rho_h)/rho_h
    center = r < edges[0]-.025
    outerreg = r > edges[1]+.025
    print("edges", edges, "center contrast", rel[center].max(),
          "outer contrast", rel[outerreg].max(), flush=True)
    assert rel[center].max() < 1e-5
    assert rel[outerreg].max() < 1e-5
    print("boundary/center interaction: criteria met")
