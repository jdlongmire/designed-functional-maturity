"""Regression against recorded PR90/91 results; report every control output."""
import pathlib
import subprocess
import sys
import numpy as np
import scipy

controls = pathlib.Path(__file__).resolve().parents[1] / "controls"
expected = {
    "radial_energy_control.py": [
        [64,2.399958065613106e-08,1.2602389243276946e-08,.09867329567966956,1],
        [128,6.1118288208206195e-09,3.205361254199346e-09,.09867329644716172,1],
        [256,1.5419614474154741e-09,8.082703950584857e-10,.09867329659431236,1]],
    "radial_evolution_control.py": [
        [64,1.2602395349503581e-08,1.0452011970798287,.0986732956749999,.9503973080926396,1.0484245994383004],
        [128,3.205317122834117e-09,1.0452014431661492,.09867329644599422,.9503972655455869,1.0484245983436142],
        [256,8.082736702164084e-10,1.045201530060796,.0986732965940195,.950397254910336,1.0484245980681342]]
}
print(sys.version, "numpy", np.__version__, "scipy", scipy.__version__, flush=True)
for script in sorted(controls.glob("*.py")):
    output = subprocess.check_output([sys.executable, str(script)], text=True, timeout=120)
    print(script.name, output, flush=True)
    if script.name in expected:
        rows = np.array([[float(v) for v in line.replace(",", " ").split()] for line in output.strip().splitlines()])
        np.testing.assert_allclose(rows, expected[script.name], rtol=1e-5, atol=1e-12)
print("Recorded radial regressions passed; other controls executed, not all documented values compared.")
