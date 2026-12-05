"""Compatibility launcher for relocated cosmological control."""
from pathlib import Path
import runpy
import sys
_target = Path(__file__).resolve().parents[2] / "cosmological-model/04-computational-implementation/controls/acoustic_boundary_control.py"
sys.path.insert(0, str(_target.parent))
try:
    globals().update({k: v for k, v in runpy.run_path(str(_target), run_name=__name__).items() if not k.startswith("__")})
finally:
    sys.path.pop(0)
